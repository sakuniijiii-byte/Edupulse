#!/usr/bin/env python3
"""Intake invariants; does not claim source review or publish any bank."""
import hashlib
import json
import pathlib
import unittest
import pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[1]


class IntakeTests(unittest.TestCase):
    def test_sources_keys_and_duplicates(self):
        data = json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())
        self.assertEqual(len(data['sources']), 19)
        self.assertEqual(sum(s['pdf_pages'] for s in data['sources']), 460)
        self.assertEqual(sum(x['candidate_key_cells'] for s in data['sources'] for x in s['sections']), 3000)
        self.assertEqual(data['source_reviewed_questions'], 0)
        self.assertEqual(data['published_questions'], 0)
        for source in data['sources']:
            pdf = ROOT/'source-pdfs'/source['source_pdf']
            self.assertEqual(hashlib.sha256(pdf.read_bytes()).hexdigest(), source['sha256'])
            self.assertEqual(len(source['sections']), 3)
            for section in source['sections']:
                self.assertIsNone(section['text_layer_key_error'],(source['source_pdf'], section['exercise']))
                self.assertEqual(len(section['text_layer_key_candidate']), section['candidate_key_cells'])
                if not section['publisher_code_count_matches_key']:
                    self.assertEqual((source['source_pdf'], section['exercise'], section['publisher_codes'],
                                      section['candidate_key_cells']),
                                     ('Rotational Motion - Exercise (1).pdf','ex2',35,36))
                self.assertFalse(section['print_reviewed'])
                self.assertEqual(section['published'], 0)
        self.assertEqual(sum(not sec['publisher_code_count_matches_key']
                             for src in data['sources'] for sec in src['sections']), 1)
        source = ROOT/'source-pdfs'
        first = (source/'Botany  Zoology  Reproductive Health  Exercises  S.pdf').read_bytes()
        self.assertEqual(hashlib.sha256(first).hexdigest(),
                         json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text())['sources'][0]['source_sha256'])
        bundle = pymupdf.open(source/'EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf')
        standalone = pymupdf.open(source/'Electromagnetic Induction and EM Waves - Exercise (1).pdf')
        for i in range(1,18):
            self.assertEqual(bundle[i+66].get_text(), standalone[i].get_text(), f'EMI page {i+1}')
        for chapter, expected in [('electromagnetic-induction',143),('alternating-current',127)]:
            total = sum(len(json.loads(f.read_text())['questions']) for f in (ROOT/'data').glob(f'physics-{chapter}-allen-ex*.json'))
            self.assertEqual(total, expected)

    def test_irregular_keys_are_not_silently_collapsed(self):
        data = json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())
        irregular = [(s['source_pdf'],sec['exercise'],sec['irregular_key_cells'])
                     for s in data['sources'] for sec in s['sections'] if sec['irregular_key_cells']]
        self.assertEqual(irregular,[('EXERCISE - WAVE MOTION (1).pdf','ex3',{'12':[2,3]}),
                                    ('EXERCISE- MODERN PHYSICS-1 (1).pdf','ex2',{'29':'Bonus'})])


if __name__=='__main__': unittest.main()
