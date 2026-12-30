#!/usr/bin/env python3
"""Guard against importing the already-published 143-question EMI attachment again.

The new attachment prints Exercises I/II/III as 92/25/26. The existing bank
used Exercise labels I/III/II respectively (92/25/26 in source order). This
checks the printed-grid *candidates* and existing answers at all 143 positions,
not independent verification of the publisher's physics or every figure.
"""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='Electromagnetic Induction and EM Waves - Exercise (1).pdf'
MAPPING={1:1,2:3,3:2}
EXPECTED='b30ac6f600755982ddb80013776238e0b352920267a40d52a8e058808775d08e'

def main():
    source=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
    # The declared hash is fixed by the source inventory, not a guess based on counts.
    assert source['sha256']==EXPECTED
    pdf=ROOT/'source-pdfs'/NAME
    if pdf.exists():
        assert hashlib.sha256(pdf.read_bytes()).hexdigest()==EXPECTED
        bundled=ROOT/'source-pdfs/EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
        if bundled.exists():
            try:
                import pymupdf  # Local source-page check; ignored PDFs/PyMuPDF are absent in CI.
            except ModuleNotFoundError:
                print('NOTE: PyMuPDF absent; bundled-PDF page-text check skipped (bank/key guard still runs)')
            else:
                with pymupdf.open(pdf) as standalone, pymupdf.open(bundled) as bundle:
                    assert (len(standalone),len(bundle))==(18,128)
                    # Bundled PDF pp.68–84 repeat standalone EMI pp.2–18, page for page.
                    for i in range(17):
                        assert ''.join(bundle[67+i].get_text().split())==''.join(standalone[i+1].get_text().split()),i
    counts=[];matched=0
    for source_ex,published_ex in MAPPING.items():
        section=source['sections'][source_ex-1];keys=section['text_layer_key_candidate']
        bank=json.loads((ROOT/f'data/physics-electromagnetic-induction-allen-ex{published_ex}.json').read_text())
        assert (bank['chapter'],bank['subject'],bank['exercise'])==('Electromagnetic Induction','Physics',f'ex{published_ex}')
        questions=bank['questions'];counts.append(len(questions))
        assert len(keys)==len(questions)==section['candidate_key_cells']
        assert [q['no'] for q in questions]==list(range(1,len(keys)+1))
        assert all(q['a']==key for q,key in zip(questions,keys)),(source_ex,published_ex)
        assert all(q['section']==f'ex{published_ex}' and len(q['o'])==4 for q in questions)
        matched+=len(keys)
    assert counts==[92,25,26] and matched==143
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert index['chapterCounts']['Physics|Electromagnetic Induction']==1131
    assert all(f'physics-electromagnetic-induction-allen-ex{ex}.json' in index['files'] for ex in MAPPING.values())
    print('PASS: standalone EMI source 92/25/26 maps to existing ex1/ex3/ex2; 143/143 candidate keys already published; do not duplicate')
if __name__=='__main__':main()
