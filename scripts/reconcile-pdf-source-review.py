#!/usr/bin/env python3
"""Rebuild documented PDF source-review coverage as distinct question IDs.

Only exercise ranges with explicit printed-page review records and exercise
regressions enter the registry. A passing loader/OCR audit is NOT evidence of
PDF fidelity. Run from any working directory with Python 3.
"""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = (ROOT/'scripts/PDF-EXTRACTION.md').read_text()
DATA = ROOT/'data'
SCRIPTS = ROOT/'scripts'

# source slug: suite prefix, ((first reviewed-page marker, last reviewed-page
# marker, exercise-test glob, minimum exercise-specific tests), ...) for I–III.
# A few small exercises are reviewed as a single cross-exercise source test.
EVIDENCE = {
 'chemistry-alcohols-phenols-and-ethers': ('alcohols', (
  ('Alcohols, Phenols and Ethers Exercise I PDF pp.2–3', 'Alcohols, Phenols and Ethers Exercise I PDF pp.5–6', 'alcohols-i-*.py', 3),
  ('Alcohols, Phenols and Ethers Exercise II PDF p.7', 'Alcohols, Phenols and Ethers Exercise II PDF pp.9–10', 'alcohols-ii-*.py', 3),
  ('complete 16-question Alcohols, Phenols and Ethers Exercise III', 'Alcohols, Phenols and Ethers Exercise III pp.11–13', 'alcohols-iii-source.py', 1))),
 'chemistry-amines': ('amines', (
  ('Amines Exercise I PDF pp.2–5', 'Amines Exercise I PDF pp.2–5', 'amines-i-*.py', 3),
  ('Amines Exercise II PDF pp.6–7', 'Amines Exercise II PDF p.10', 'amines-ii-*.py', 5),
  ('Amines Exercise III PDF p.11', 'Amines Exercise III PDF pp.13–16', 'amines-iii-*.py', 3))),
 'chemistry-atomic-structure': ('atomic', (
  ('Atomic Structure Exercise I **PDF pp.2–11 Q1–132', 'Atomic Structure Exercise I **PDF pp.2–11 Q1–132', 'atomic-i-*.py', 2),
  ('Atomic Structure Exercise II p.14 matched its answer-key grid', 'Atomic Structure II p.13 Q13–23', 'atomic-ii-*.py', 3),
  ('Atomic Structure III pp.15–17 Q1–35', 'All 56 Atomic Structure Exercise III questions', 'atomic-iii-*.py', 5))),
 'chemistry-chemical-bonding': ('bonding', (
  ('Chemical Bonding Exercise I PDF p.2 Q1–14', 'Chemical Bonding Exercise I PDF pp.8–9 Q91–115', 'bonding-i-*.py', 7),
  ('Chemical Bonding Exercise II PDF p.10 Q1–12', 'Chemical Bonding Exercise II PDF p.16 Q64', 'bonding-ii-*.py', 7),
  ('Chemical Bonding Exercise III PDF p.17 Q1–14', 'Chemical Bonding Exercise III PDF p.22 Q66–77', 'bonding-iii-*.py', 6))),
 'chemistry-chemical-equilibrium': ('equilibrium', (
  ('Chemical Equilibrium Exercise I pp.2–8 Q1–65', 'Chemical Equilibrium Exercise I pp.2–8 Q1–65', 'equilibrium-i-*.py', 6),
  ('Chemical Equilibrium Exercise II pp.9–10 Q1–13', 'Chemical Equilibrium Exercise II pp.9–10 Q1–13', 'equilibrium-ii-source.py', 1),
  ('Chemical Equilibrium Exercise III pp.11–17 Q1–56', 'Chemical Equilibrium Exercise III pp.11–17 Q1–56', 'equilibrium-iii-*.py', 6))),
 'chemistry-chemical-kinetics': ('kinetics', (
  ('Chemical Kinetics Exercise I PDF p.2 Q1–9', 'Chemical Kinetics Exercise I PDF p.11 Q102–103', 'kinetics-i-*.py', 10),
  ('Chemical Kinetics Exercise II PDF p.12 Q1–11', 'Chemical Kinetics Exercise II PDF p.15 Q27–30', 'kinetics-ii-*.py', 4),
  ('Chemical Kinetics Exercise III PDF p.16 Q1–7', 'Chemical Kinetics Exercise III PDF p.20 Q34–35', 'kinetics-iii-*.py', 5))),
 'chemistry-classification-and-nomenclature': ('classification', (
  ('Classification & Nomenclature Exercise I PDF p.2', 'Classification & Nomenclature Exercise I PDF p.6', 'classification-i-*.py', 5),
  ('Classification & Nomenclature Exercise II PDF p.7', 'Classification & Nomenclature Exercise II PDF p.9', 'classification-ii-*.py', 3),
  ('Classification & Nomenclature Exercise III PDF p.10', 'Classification & Nomenclature Exercise III PDF p.13', 'classification-iii-*.py', 4))),
 'chemistry-coordination-compounds': ('coordination', (
  ('Coordination Compounds Exercise I **PDF pp.2 and 4 Q1–13/Q29–45', 'Coordination Compounds Exercise I **PDF pp.7–8 Q74–93', 'coordination-i-*.py', 6),
  ('Coordination Compounds Exercise II **PDF pp.9–12 Q1–31', 'Coordination Compounds Exercise II **PDF pp.9–12 Q1–31', 'coordination-ii-*.py', 4),
  ('Coordination Compounds Exercise III **PDF pp.13–18 Q1–64', 'Coordination Compounds Exercise III **PDF pp.13–18 Q1–64', 'coordination-iii-source.py', 1))),
 'chemistry-d-and-f-block': ('df', (
  ('D- and F-Block Exercise I PDF pp.2–4 **Q1–40', 'D- and F-Block Exercise I PDF pp.2–4 **Q1–40', 'df-i-*.py', 1),
  ('D- and F-Block Exercises II–III PDF pp.5–11', 'D- and F-Block Exercises II–III PDF pp.5–11', 'df-ii-*.py', 1),
  ('D- and F-Block Exercises II–III PDF pp.5–11', 'D- and F-Block Exercises II–III PDF pp.5–11', 'df-iii-*.py', 1))),
 'chemistry-haloalkanes-and-haloarenes': ('haloalkanes', (
  ('Haloalkanes & Haloarenes Exercise I PDF p.2', 'Haloalkanes & Haloarenes Exercise I **Q28–32', 'haloalkanes-i-*.py', 5),
  ('Haloalkanes & Haloarenes Exercise II PDF **p.6', 'Haloalkanes & Haloarenes Exercise II **PDF pp.7–8', 'haloalkanes-ii-*.py', 2),
  ('Haloalkanes & Haloarenes Exercise III **PDF p.9', 'Haloalkanes & Haloarenes Exercise III **PDF pp.11–12', 'haloalkanes-iii-*.py', 3))),
 'chemistry-ionic-equilibrium': ('ionic', (
  ('Ionic Equilibrium Exercise I PDF p.2 Q1–15', 'Ionic Equilibrium Exercise I PDF p.11 Q136–140', 'ionic-i-*.py', 10),
  ('Ionic Equilibrium Exercise II PDF p.12 Q1–9', 'Ionic Equilibrium Exercise II PDF p.14 Q22–27', 'ionic-ii-*.py', 3),
  ('Ionic Equilibrium Exercise III PDF p.15 Q1–13', 'Ionic Equilibrium Exercise III PDF p.19 Q52–55', 'ionic-iii-*.py', 5))),
 'chemistry-mole-concept': ('mole', (
  ('Some Basic Concept of Chemistry (Mole Concept) Exercise I PDF p.2 Q1–16', 'Some Basic Concept of Chemistry (Mole Concept) Exercise I PDF p.6 Q60–65', 'mole-i-*.py', 5),
  ('Some Basic Concept of Chemistry (Mole Concept) Exercise II PDF p.7 Q1–12', 'Some Basic Concept of Chemistry (Mole Concept) Exercise II PDF p.9 Q23–24', 'mole-ii-*.py', 3),
  ('Some Basic Concept of Chemistry (Mole Concept) Exercise III PDF p.10 Q1–12', 'Some Basic Concept of Chemistry (Mole Concept) Exercise III PDF p.12 Q25–27', 'mole-iii-*.py', 3))),
 'chemistry-p-block': ('pblock', (
  ('p-Block Exercise I **PDF p.2 Q1–15', 'p-Block Exercise I **PDF pp.5–6 Q46–72', 'pblock-i-*.py', 4),
  ('p-Block Exercise II **PDF pp.7–8 Q1–20', 'p-Block Exercise II **PDF pp.9–10 Q21–33', 'pblock-ii-*.py', 2),
  ('p-Block Exercise III **PDF pp.11–12 Q1–25', 'p-Block Exercise III **PDF pp.11–12 Q1–25', 'pblock-iii-*.py', 1))),
 'chemistry-periodic-table': ('periodic', (
  ('Periodic Table Exercise I **PDF pp.2–3 Q1–25', 'Periodic Table Exercise I **PDF pp.8–10 Q82–110', 'periodic-i-*.py', 9),
  ('Periodic Table Exercise II **PDF pp.11–14 Q1–33', 'Periodic Table Exercise II **PDF pp.11–14 Q1–33', 'periodic-ii-*.py', 4),
  ('Periodic Table Exercise III **PDF pp.15–18 Q1–38', 'Periodic Table Exercise III **PDF pp.15–18 Q1–38', 'periodic-iii-*.py', 1))),
 'chemistry-purification-and-analysis': ('purification', (
  ('Purification Methods and Qualitative/Quantitative Analysis PDF pp.2–5 **all 33 questions', 'Purification Methods and Qualitative/Quantitative Analysis PDF pp.2–5 **all 33 questions', 'purification-source.py', 1),
  ('Purification Methods and Qualitative/Quantitative Analysis PDF pp.2–5 **all 33 questions', 'Purification Methods and Qualitative/Quantitative Analysis PDF pp.2–5 **all 33 questions', 'purification-source.py', 1),
  ('Purification Methods and Qualitative/Quantitative Analysis PDF pp.2–5 **all 33 questions', 'Purification Methods and Qualitative/Quantitative Analysis PDF pp.2–5 **all 33 questions', 'purification-source.py', 1))),
 'chemistry-reaction-mechanism': ('reaction', (
  ('Reaction Mechanism Exercise I **PDF pp.2–3 Q1–24', 'Reaction Mechanism Exercise I **PDF pp.5–7 Q35–58', 'reaction-i-*.py', 3),
  ('Reaction Mechanism Exercise II **PDF pp.8–9 Q1–14', 'Reaction Mechanism Exercise II **PDF pp.10–12 Q15–30', 'reaction-ii-*.py', 2),
  ('Reaction Mechanism Exercise III **PDF pp.13–16 Q1–29', 'Reaction Mechanism Exercise III **PDF pp.13–16 Q1–29', 'reaction-iii-*.py', 1))),
 'chemistry-redox-reactions': ('redox', (
  ('Redox Reactions Exercise I PDF p.2 Q1–18', 'Redox Reactions Exercise I PDF p.7 Q80–89', 'redox-i-*.py', 6),
  ('Redox Reactions Exercise II PDF p.8 Q1–10', 'Redox Reactions Exercise II PDF p.9 Q11–12', 'redox-ii-*.py', 2),
  ('Redox Reactions Exercise III PDF p.10 Q1–11', 'Redox Reactions Exercise III PDF p.12 Q21–23', 'redox-iii-*.py', 3))),
 'chemistry-solutions': ('solutions', (
  ('Solutions Exercise I PDF p.2 Q1–18', 'Solutions Exercise I PDF pp.4–9 Q32–109', 'solutions-i-*.py', 8),
  ('Solutions Exercise II PDF pp.10–12 **Q1–25', 'Solutions Exercise II PDF pp.10–12 **Q1–25', 'solutions-ii.py', 1),
  ('Solutions Exercise III PDF pp.13–19 **Q1–65', 'Solutions Exercise III PDF pp.13–19 **Q1–65', 'solutions-iii-*.py', 2))),
 'physics-basic-mathematics-and-vectors': ('physics', (
  ('Basic Mathematics used in Physics & Vectors Exercise I PDF p.2', 'Basic Mathematics used in Physics & Vectors Exercise I PDF p.8', 'physics-i-*.py', 7),
  ('Basic Mathematics used in Physics & Vectors Exercise II PDF p.9', 'Basic Mathematics used in Physics & Vectors Exercise II PDF p.9', 'physics-ii-*.py', 1),
  ('Basic Mathematics used in Physics & Vectors Exercise III PDF p.10', 'Basic Mathematics used in Physics & Vectors Exercise III PDF p.10', 'physics-iii-*.py', 1))),
}


def build_report():
    manifest = json.loads((DATA/'pdf-site-manifest.json').read_text())
    bank_files = {entry['file']:entry for chapter in manifest['chapters'].values() for entry in chapter}
    sources = {p.stem[:-4]:p for p in DATA.glob('*-ex[123].json')
               if 'document_metadata' in json.loads(p.read_text())}
    assert set(sources) == set(EVIDENCE), (set(sources)-set(EVIDENCE), set(EVIDENCE)-set(sources))
    assert len(bank_files) == len(sources)*3 == 57
    seen, entries, source_count = set(), {}, 0
    doc_lines = DOC.splitlines()
    for source_slug, (_suite, exercises) in sorted(EVIDENCE.items()):
        assert len(exercises) == 3
        for ex, (first, last, test_glob, minimum) in enumerate(exercises,1):
            assert first in DOC and last in DOC, (source_slug,ex,first,last)
            first_line = next(i for i,line in enumerate(doc_lines,1) if first in line)
            last_line = next(i for i,line in enumerate(doc_lines,1) if last in line)
            tests = sorted(SCRIPTS.glob('test-pdf-'+test_glob))
            assert len(tests) >= minimum, (source_slug,ex,test_glob,len(tests),minimum)
            source_file = DATA/f'{source_slug}-ex{ex}.json'
            original = json.loads(source_file.read_text())
            rows = original['questions']
            pdf = original['document_metadata']['source_file']
            assert pdf and len(rows) == original['document_metadata']['total_questions_extracted']
            candidates = [(name, entry) for name,entry in bank_files.items()
                          if entry['source'] == 'allen-pdf-'+source_slug.split('-',1)[1]
                          and entry['ex'] == f'ex{ex}']
            # The public chapter slug may differ from the source slug. Match
            # published qKey instead of guessing which chapter it belongs to.
            if not candidates:
                candidates = [(name,entry) for name,entry in bank_files.items()
                              if (DATA/name).exists() and
                              json.loads((DATA/name).read_text())['questions'][0]['qKey'].startswith(f'{source_slug}-ex{ex}-q')]
            assert len(candidates) == 1, (source_slug,ex,candidates)
            bank_name, manifest_entry = candidates[0]
            bank = json.loads((DATA/bank_name).read_text())['questions']
            assert len(rows) == len(bank) == manifest_entry['count']
            assert [q['question_number'] for q in rows] == list(range(1,len(rows)+1))
            ids=[]
            for n,(q,live) in enumerate(zip(rows,bank),1):
                identity = (pdf,ex,n)
                assert identity not in seen, identity
                seen.add(identity)
                assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
                assert live['qKey'] == live['id'] == f'{source_slug}-ex{ex}-q{n}'
                assert q['page'] == live['sourcePage'] and 'ABCD'[live['a']-1] in q['correct_answer'], (source_slug,ex,n,q['correct_answer'],live['a'],q['page'],live['sourcePage'])
                assert live['acceptedCorrect'] == ['ABCD'.index(c) for c in q['correct_answer'].replace(' ','').split(',')]
                ids.append(live['qKey'])
            entries[f'{source_slug}-ex{ex}'] = {
                'source_pdf':pdf, 'exercise':ex, 'reviewed_range':[1,len(rows)],
                'distinct_reviewed_questions':len(rows), 'first_review_record':first,
                'last_review_record':last, 'review_record_lines':[first_line,last_line], 'regressions':[str(p.relative_to(ROOT)) for p in tests],
                'published_bank':bank_name,
            }
            source_count += len(rows)
    all_inventory_ids = set()
    for source_slug in sources:
        for ex in (1,2,3):
            original = json.loads((DATA/f'{source_slug}-ex{ex}.json').read_text())
            pdf = original['document_metadata']['source_file']
            all_inventory_ids.update((pdf,ex,q['question_number']) for q in original['questions'])
    missing = sorted(all_inventory_ids-seen)
    assert not missing and len(seen) == len(all_inventory_ids) == source_count == manifest['questions'] == 2642
    # At the previous checkpoint Atomic I had only these 68 explicitly pinned
    # distinct question rows. The full 132-row review added the other 64.
    def load(name, variable):
        spec = importlib.util.spec_from_file_location(name,SCRIPTS/f'{name}.py')
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        return set(getattr(module, variable))
    previous = (load('pdf_atomic_source_overrides','ATOMIC_SOURCE_OVERRIDES') |
                load('pdf_atomic_quantum_overrides','ATOMIC_QUANTUM_OVERRIDES') |
                {112,113,117,131} |
                load('pdf_atomic_i_spectra_overrides','ATOMIC_I_SPECTRA') |
                load('pdf_atomic_i_quantum_symbols','ATOMIC_I_QUANTUM_SYMBOLS'))
    assert len(previous) == 68 and previous <= set(range(1,133))
    prior_distinct = len(seen)-(132-len(previous))
    assert prior_distinct == 2578
    assert 'previously counted' in DOC and 'p.3 Q14–28 were previously counted' in DOC
    # A historic running tally does not identify the 24 unsupported counts;
    # do not pretend we can attribute each to a particular earlier increment.
    report = {
        'method':'Union of documented full-exercise printed-page reviews, keyed by (source PDF, exercise, question number); each range is checked against extracted and published bank IDs.',
        'sources':len(EVIDENCE), 'exercise_banks':len(entries),
        'distinct_reviewed_questions':len(seen), 'total_questions':manifest['questions'],
        'unreviewed_questions':len(missing), 'unreviewed_identities':missing,
        'duplicate_review_identities_in_registry':0,
        'reviewed_identity_digest_sha256':hashlib.sha256(json.dumps(sorted(seen),ensure_ascii=False).encode()).hexdigest(),
        'documented_re_review_overlaps_not_additional_ids': {
            'atomic_i_previously_pinned_rows':len(previous),
            'alcohols_iii_entire_exercise':entries['chemistry-alcohols-phenols-and-ethers-ex3']['distinct_reviewed_questions'],
            'coordination_i_previous_page3_q14_28':15,
            'note':'These are documented examples of repeated reviews, not an exhaustive attribution of the 24-entry historical discrepancy.'},
        'historical_tally_reconciliation': {
            'prior_claimed_reviewed':2602, 'prior_distinct_from_documented_exercise_reviews_and_pinned_atomic_i':prior_distinct,
            'unsubstantiated_difference':2602-prior_distinct,
            'previously_pinned_atomic_i':len(previous), 'overlap_of_atomic_i_re_review':len(previous),
            'new_atomic_i_distinct':132-len(previous),
            'note':'The earlier running count is 24 higher than the IDs supported by its recorded full-exercise reviews and the 68 previously pinned Atomic I questions. The exact historical origin of the discrepancy is not established; it must not be treated as 24 identified duplicates. Its 40-remaining claim was not a question-ID ledger.'},
        'verification_boundary':{
            'documented_question_level_source_comparison':True,
            'every_figure_crop_independently_visually_certified':False,
            'every_complex_latex_expression_independently_proofread':False,
            'production_domain_verified_by_this_audit':False},
        'exercise_evidence':entries,
    }
    return report


if __name__ == '__main__':
    result = build_report()
    output = DATA/'pdf-source-review-coverage.json'
    content = json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    if sys.argv[1:] == ['--check']:
        assert output.read_text() == content, f'{output} is stale; rerun with --write'
    elif sys.argv[1:] == ['--write']:
        output.write_text(content)
    else:
        raise SystemExit('Usage: python3 scripts/reconcile-pdf-source-review.py --check|--write')
    print(f"{result['distinct_reviewed_questions']}/{result['total_questions']} distinct source-reviewed questions across {result['exercise_banks']} banks; historical unsupported difference {result['historical_tally_reconciliation']['unsubstantiated_difference']}")
