#!/usr/bin/env python3
"""Check the ignored Kinematics p.5 overlay only; this is NOT a publication gate."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page5-preview';D=R/'data'
PDF='EXERCISE - KINEMATICS (1).pdf';PDF_SHA='889adb94f512b1f90725e849b2292e95be7505c5a18a5afcf04a255a2f753b93'
APPROVED='45ffe38cb049e7923a1ceff62fb816c26792998add1982c0e50f2c4cc54cf1a5'
NUMBERS=[34,35,36,37,39,42,43,44,45];KEYS=[1,4,3,2,2,3,3,2,3]
CODES=['KN0031','KN0032','KN0033','KN0034','KN0036','KN0039','KN0040','KN0041','KN0217']
CHAPTERS={'Motion in a Plane':[45],'Motion in a Straight Line':[34,35,36,37,39,42,43,44]}
FILES={'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z02.json',
       'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z03.json'}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 a=json.loads((OUT/'source-audit.json').read_text());b=json.loads((OUT/'browser-audit.json').read_text())
 idx=json.loads((OUT/'data/practice-bank-index.json').read_text());old=json.loads((D/'practice-bank-index.json').read_text())
 assert sha((R/'source-pdfs'/PDF).read_bytes())==a['source_sha256']==PDF_SHA
 assert a['status'].startswith('UNPUBLISHED') and not a['production_verified']
 assert a['pdf_pages_question']==[5] and a['pdf_page_printed_key']==22
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 assert a['chapter_assignments']==CHAPTERS and a['figures']==[]
 assert a['held_source_questions']=={'ex1':[21,38,40,41]+list(range(46,208)),
                                     'ex2':list(range(1,36)),'ex3':list(range(1,26))}
 assert set(a['special_hold'])=={'38','40','41'}
 assert '15 m/s' in a['special_hold']['40'] and 'key 3' in a['special_hold']['40']
 assert a['all_scientific_answers_independently_verified']
 assert sorted(a['scientific_answer_checks'],key=int)==[str(n) for n in NUMBERS]
 assert old['chapterCounts']['Physics|Motion in a Plane']==1471
 assert old['chapterCounts']['Physics|Motion in a Straight Line']==1134
 assert len(old['files'])==229 and len(idx['files'])==231
 assert [idx['chapterCounts']['Physics|'+ch] for ch in FILES]==[98,32]
 assert [(v['width'],v['height'],v['rendered'],v['decodedFigures']) for v in b['viewports']]==[(1280,900,9,0),(390,844,9,0)]
 assert b['status'].startswith('UNPUBLISHED') and b['errors']==[]
 qs=[]
 for ch,file in FILES.items():
  assert not (D/file).exists() and file in idx['files'] and file not in old['files']
  bank=json.loads((OUT/'data'/file).read_text())
  assert (bank['sourceId'],bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==(
      'allen-pdf-kinematics','Physics',ch,'ex1',PDF)
  assert [q['no'] for q in bank['questions']]==CHAPTERS[ch]
  qs.extend(bank['questions'])
 qs.sort(key=lambda q:q['no']);rows=a['questions']
 approved=[{k:q[k] for k in ('no','q','o','a','c','img')} for q in qs]
 assert sha(json.dumps(approved,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==APPROVED
 assert len(qs)==len(rows)==9 and [q['no'] for q in qs]==NUMBERS
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,qs,rows):
  assert q['id']==q['qKey']==row['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==5
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert q['c']==row['chapter']==next(ch for ch,ns in CHAPTERS.items() if n in ns)
  assert q['sourcePdf']==PDF and q['source']=='allen-pdf-kinematics' and q['section']=='ex1'
  assert code==row['publisher_code'] and code in q['note'] and f'Q{n} · PDF p.5' in q['note']
  assert sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==len(set(q['o']))==4
  assert [sha(x.encode()) for x in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==[] and q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
 assert all(n not in [q['no'] for q in qs] for n in [21,38,40,41])
 print('PASS UNPUBLISHED p.5 overlay: nine source-locked candidates, 36 ordered choices; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
