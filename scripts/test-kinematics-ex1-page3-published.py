#!/usr/bin/env python3
"""Source-approved Kinematics I Q12–20 and Q21 scientific hold; exact served bytes."""
import argparse,hashlib,json,urllib.request
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';OUT=R/'.cache/new-physics-review/kinematics-ex1-page3-preview'
PDF='EXERCISE - KINEMATICS (1).pdf'
PDF_SHA='889adb94f512b1f90725e849b2292e95be7505c5a18a5afcf04a255a2f753b93'
APPROVED_SHA='91ee03cb2f6f33723607b836b89468444e27df029c92c571cec3cd8f35ae5b23'
NUMBERS=list(range(12,21));KEYS=[1,2,2,3,2,2,2,4,3]
CODES=[f'KN{n:04}' for n in range(11,14)]+['KN0222','KN0014','KN0015','KN0206','KN0016','KN0017']
CHAPTERS={'Motion in a Plane':[20],'Motion in a Straight Line':[12,13,14,15,16,17,18,19]}
FILES={'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z01.json',
       'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z01.json'}
HELD={'ex1':list(range(21,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,name,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+name,timeout=30) as response:
  assert response.status==200 and response.read()==raw,name
def verify(staged=False,origin=None):
 directory=OUT/'data' if staged else D
 a_path=OUT/'source-audit.json' if staged else D/'pdf-kinematics-ex1-page3-source-review.json'
 a=json.loads(a_path.read_text());idx_raw=(directory/'practice-bank-index.json').read_bytes();idx=json.loads(idx_raw)
 assert a['source_pdf']==PDF and a['source_sha256']==PDF_SHA
 source=R/'source-pdfs'/PDF
 if source.exists():assert sha(source.read_bytes())==PDF_SHA
 assert a['pdf_pages_question']==[3] and a['pdf_page_printed_key']==22
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 assert a['chapter_assignments']==CHAPTERS and a['held_source_questions']==HELD
 assert a['scientific_hold_pending']==[21] and '0/0' in a['hold_reason']
 assert a['all_scientific_answers_independently_verified'] and sorted(a['scientific_answer_checks'],key=int)==[str(n) for n in NUMBERS]
 assert not a['production_verified'] and a['figures']==[]
 totals=[idx['chapterCounts']['Physics|'+ch] for ch in FILES]
 if staged:assert totals==[97,12]
 else:assert totals[0]>=97 and totals[1]>=12  # Later reviewed pages can add cards.
 assert all(name in idx['files'] for name in FILES.values())
 rows=a['questions'];banks={}
 for ch,name in FILES.items():
  raw=(directory/name).read_bytes();b=json.loads(raw)
  assert (b['sourceId'],b['subject'],b['chapter'],b['exercise'],b['sourcePdf'])==('allen-pdf-kinematics','Physics',ch,'ex1',PDF)
  assert [q['no'] for q in b['questions']]==CHAPTERS[ch]
  banks[ch]=(b,raw)
  if origin:served(origin,'data/'+name,raw)
 qs=sorted([q for b,_ in banks.values() for q in b['questions']],key=lambda q:q['no'])
 approved=[{k:q[k] for k in ('no','q','o','a','c','img')} for q in qs]
 assert sha(json.dumps(approved,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==APPROVED_SHA
 assert [q['no'] for q in qs]==NUMBERS and len(rows)==9 and [r['printed_number'] for r in rows]==NUMBERS
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,qs,rows):
  ident=f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['id']==q['qKey']==row['id']==ident
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==3
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert q['sourcePdf']==PDF and q['source']=='allen-pdf-kinematics' and q['section']=='ex1'
  assert row['publisher_code']==code and code in q['note'] and f'Q{n} · PDF p.3' in q['note']
  assert q['c']==row['chapter']==next(ch for ch,ns in CHAPTERS.items() if n in ns)
  assert sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==len(set(q['o']))==4
  assert [sha(x.encode()) for x in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==[] and q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
 assert not any(q['no']==21 for q in qs)
 if staged:
  assert a['status']=='UNPUBLISHED KINEMATICS I Q12–20 PREVIEW'
  assert all(not (D/name).exists() for name in FILES.values())
  b=json.loads((OUT/'browser-audit.json').read_text())
  assert b['status'].startswith('UNPUBLISHED') and b['errors']==[]
  assert [(v['width'],v['height'],v['rendered'],v['decodedFigures']) for v in b['viewports']]==[(1280,900,9,0),(390,844,9,0)]
  old=json.loads((D/'practice-bank-index.json').read_text())
  assert len(old['files'])==226 and [old['chapterCounts']['Physics|'+ch] for ch in FILES]==[96,4]
  assert all(name not in old['files'] for name in FILES.values())
 else:
  assert a['status'].startswith('LOCALLY PUBLISHED KINEMATICS I Q12–20') and a['local_published']
  m=json.loads((D/'pdf-kinematics-ex1-page3-chapter-manifest.json').read_text())
  assert m['source_pdf']==PDF and m['source_sha256']==PDF_SHA
  assert m['bank_files']==list(FILES.values()) and m['chapter_counts']=={'Physics|Motion in a Plane':97,'Physics|Motion in a Straight Line':12}
  assert m['new_questions']==m['printed_key_cells']==9 and m['new_ordered_choices']==36
  assert m['held_source_questions']==HELD and m['source_review_file']=='data/'+a_path.name
  assert m['local_preview_passed'] and not m['production_verified'] and m['figure_assignments']==0
  assert len(idx['files'])>=228
 if origin:
  served(origin,'data/practice-bank-index.json',idx_raw)
  if not staged:served(origin,'data/'+a_path.name,a_path.read_bytes())
 print(f"PASS {'staged' if staged else 'published-local'} Kinematics I Q12–20, 36 ordered choices, Q21 held"+
       ('; served bytes match, not production verified' if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--staged',action='store_true');p.add_argument('--base-url')
 args=p.parse_args();verify(args.staged,args.base_url)
