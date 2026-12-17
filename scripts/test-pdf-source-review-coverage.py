#!/usr/bin/env python3
"""Regression for the distinct-ID, source-review coverage registry."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('reconciliation', ROOT/'scripts/reconcile-pdf-source-review.py')
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
report = audit.build_report()
ledger = json.loads((ROOT/'data/pdf-source-review-coverage.json').read_text())
assert ledger == report, 'coverage ledger is stale: rerun reconcile-pdf-source-review.py --write'
assert report['sources'] == 19 and report['exercise_banks'] == 57
assert report['distinct_reviewed_questions'] == report['total_questions'] == 2642
assert report['unreviewed_questions'] == 0 and report['unreviewed_identities'] == []
assert report['historical_tally_reconciliation']['prior_distinct_from_documented_exercise_reviews_and_pinned_atomic_i'] == 2578
assert report['historical_tally_reconciliation']['unsubstantiated_difference'] == 24
assert report['historical_tally_reconciliation']['overlap_of_atomic_i_re_review'] == 68
assert report['historical_tally_reconciliation']['new_atomic_i_distinct'] == 64
assert sum(e['distinct_reviewed_questions'] for e in report['exercise_evidence'].values()) == 2642
assert len({e['published_bank'] for e in report['exercise_evidence'].values()}) == 57
# Fail closed if the printed-page documentation anchoring an exercise vanishes.
try:
    audit.DOC = audit.DOC.replace('Atomic Structure Exercise I **PDF pp.2–11 Q1–132','')
    try:
        audit.build_report()
    except AssertionError:
        pass
    else:
        raise AssertionError('missing source-review record went undetected')
finally:
    audit.DOC = (ROOT/'scripts/PDF-EXTRACTION.md').read_text()
print('PASS: 2,642 distinct documented source-review identities, 57 aligned banks; historical discrepancy and stale/missing evidence guarded')
