#!/usr/bin/env python3
"""Source-locked Kinematics I p.5 nine-card release and optional served-byte gate."""
import argparse,importlib.util,json,urllib.request
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data'
spec=importlib.util.spec_from_file_location('kinematics_p5_stage',R/'scripts/test-kinematics-ex1-page5-staged.py')
stage=importlib.util.module_from_spec(spec);spec.loader.exec_module(stage)
NUMBERS=stage.NUMBERS;KEYS=stage.KEYS;CODES=stage.CODES;FILES=stage.FILES;CHAPTERS=stage.CHAPTERS
PDF=stage.PDF;PDF_SHA=stage.PDF_SHA;APPROVED=stage.APPROVED
HELD={'ex1':[21,38,40,41]+list(range(46,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))}
def served(origin,path,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=30) as response:
  assert response.status==200 and response.read()==raw,path
def verify(origin=None):
 review='pdf-kinematics-ex1-page5-source-review.json'
 a_path=D/review;a=json.loads(a_path.read_text())
 m=json.loads((D/'pdf-kinematics-ex1-page5-chapter-manifest.json').read_text())
 idx_raw=(D/'practice-bank-index.json').read_bytes();idx=json.loads(idx_raw)
 source=R/'source-pdfs'/PDF
 if source.exists():assert stage.sha(source.read_bytes())==PDF_SHA
 assert a['status']=='LOCALLY PUBLISHED KINEMATICS I P.5 Q34–37/Q39/Q42–45; Q38/Q40/Q41 HELD; PRODUCTION NOT VERIFIED'
 assert a['source_pdf']==m['source_pdf']==PDF and a['source_sha256']==m['source_sha256']==PDF_SHA
 assert a['pdf_pages_question']==[5] and a['pdf_page_printed_key']==22
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 assert a['chapter_assignments']==CHAPTERS and a['held_source_questions']==m['held_source_questions']==HELD
 assert set(a['special_hold'])=={'38','40','41'} and '15 m/s' in a['special_hold']['40']
 assert a['figures']==[] and a['all_scientific_answers_independently_verified']
 assert sorted(a['scientific_answer_checks'],key=int)==[str(n) for n in NUMBERS]
 assert not a['production_verified'] and a['local_published'] and a['browser_rendered_per_viewport']==9
 assert m['bank_files']==list(FILES.values()) and m['chapter_counts']=={'Physics|Motion in a Plane':98,'Physics|Motion in a Straight Line':32}
 assert m['new_questions']==m['printed_key_cells']==9 and m['new_ordered_choices']==36
 assert m['figure_assignments']==0 and m['figure_files']=={} and m['local_preview_passed']
 assert m['source_review_file']=='data/'+review and not m['production_verified']
 assert len(idx['files'])>=231
 assert idx['chapterCounts']['Physics|Motion in a Plane']>=98 and idx['chapterCounts']['Physics|Motion in a Straight Line']>=32
 qs=[]
 for ch,name in FILES.items():
  assert name in idx['files'];raw=(D/name).read_bytes();bank=json.loads(raw)
  assert (bank['sourceId'],bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==(
      'allen-pdf-kinematics','Physics',ch,'ex1',PDF)
  assert [q['no'] for q in bank['questions']]==CHAPTERS[ch]
  qs.extend(bank['questions'])
  if origin:served(origin,'data/'+name,raw)
 qs.sort(key=lambda q:q['no']);rows=a['questions']
 approved=[{k:q[k] for k in ('no','q','o','a','c','img')} for q in qs]
 assert stage.sha(json.dumps(approved,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==APPROVED
 assert [q['no'] for q in qs]==NUMBERS and len(rows)==9
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,qs,rows):
  assert q['id']==q['qKey']==row['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==5
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert q['c']==row['chapter']==next(ch for ch,ns in CHAPTERS.items() if n in ns)
  assert q['sourcePdf']==PDF and q['source']=='allen-pdf-kinematics' and q['section']=='ex1'
  assert row['publisher_code']==code and code in q['note'] and f'Q{n} · PDF p.5' in q['note']
  assert stage.sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==len(set(q['o']))==4
  assert [stage.sha(x.encode()) for x in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==[] and q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
 assert not {21,38,40,41}&{q['no'] for q in qs}
 if origin:
  served(origin,'data/practice-bank-index.json',idx_raw);served(origin,'data/'+review,a_path.read_bytes())
 print('PASS locally published Kinematics p.5 nine cards, 36 choices, Q21/Q38/Q40/Q41 held'+
       ('; served bytes match, not public production verified' if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');verify(p.parse_args().base_url)
