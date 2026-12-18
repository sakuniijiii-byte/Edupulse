#!/usr/bin/env python3
"""Guard a 200-cell UNPUBLISHED queue against accidental promotion or mutation."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];P=R/'review-assets/new-physics-200-batch/queue.json'
spec=importlib.util.spec_from_file_location('physics_200_print_keys',R/'scripts/new-physics-200-print-keys.py')
grid=importlib.util.module_from_spec(spec);spec.loader.exec_module(grid)
EXPECTED='805a640fa76aeb5830e284e4e64fd1f25510a0e74930e75b905fb57035f02fc2'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 q=json.loads(P.read_text());rows=q['rows']
 assert q['status'].startswith('UNPUBLISHED / QUESTION CONTENT UNREVIEWED / NOT A PRACTICE BANK')
 assert q['counts']=={'candidate_questions':200,'source_pdfs':2,'per_pdf':100,
                     'printed_keys_reviewed':200,'source_reviewed':0,'scientifically_verified':0,'published':0}
 assert len(rows)==len({r['review_id'] for r in rows})==200
 assert sum('math_or_units_to_compare' in r['risk_hints_not_exhaustive'] for r in rows)==75
 assert sum('context_reference_to_compare' in r['risk_hints_not_exhaustive'] for r in rows)==22
 assert sha(json.dumps(rows,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==EXPECTED
 assert len(q['sources'])==2 and [(s['pdf'],s['candidate_cells']) for s in q['sources']]==[
    ('EXERCISE- WAVE OPTICS (1).pdf',100),('EXERCISE- THERMAL PHYSICS (1).pdf',100)]
 intake=json.loads((R/'data/pdf-new-physics-intake.json').read_text())
 for source in q['sources']:
  known=next(s for s in intake['sources'] if s['source_pdf']==source['pdf'])
  assert known['sha256']==source['sha256']
  sec=next(x for x in known['sections'] if x['exercise']=='ex1')
  assert source['printed_key_pdf_page']==sec['printed_key_pdf_page']
  part=[r for r in rows if r['source_pdf']==source['pdf']]
  assert len(part)==100 and len({r['printed_number_candidate'] for r in part})==100
  assert len({r['publisher_code_candidate'] for r in part})==100
  for r in part:
   n=r['printed_number_candidate'];assert r['source_sha256']==source['sha256']
   assert r['answer_grid_pdf_page']==source['printed_key_pdf_page']
   assert r['first_pdf_page']<=r['code_pdf_page'] and r['code_pdf_page'] in source['question_pages']
   assert r['exercise']=='ex1' and r['key_text_layer_candidate']==sec['text_layer_key_candidate'][n-1]==grid.PRINTED_KEYS[source['pdf']][n-1]
   assert r['key_text_layer_candidate'] in (1,2,3,4) and r['stem_draft']
   assert r['key_independently_read_from_print'] is True
   assert len(r['ordered_choices_draft'])==len(set(r['ordered_choices_draft']))==4
   assert all(r['ordered_choices_draft'])
   for flag in ('stem_and_choices_compared_to_rendered_source',
                'figures_and_math_reviewed','scientific_answer_verified','topic_assigned','duplicate_reviewed','published'):
    assert r[flag] is False,(n,flag)
 index=R/'data/practice-bank-index.json';live=json.loads(index.read_text())
 assert len(live['files'])>=235
 if len(live['files'])==235:
  assert sha(index.read_bytes())==q['practice_bank_index_sha256_before_and_after']
  assert not any('pdf-wave-optics' in f or 'pdf-thermal-physics' in f for f in live['files'])
  assert live['chapterCounts']['Physics|Wave Optics']==0
  assert live['chapterCounts']['Physics|Thermal Properties of Matter']==0
  assert live['chapterCounts']['Physics|Thermodynamics']==0
 print('PASS 200 visually cross-checked printed-grid cells, 800 unreviewed choice drafts; no live-bank change')
if __name__=='__main__':main()
