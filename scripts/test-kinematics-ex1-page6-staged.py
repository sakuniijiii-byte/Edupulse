#!/usr/bin/env python3
"""Guard the *unpublished* Kinematics I p.6 overlay, source lock and browser audit."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page6-preview';D=R/'data'
PDF='EXERCISE - KINEMATICS (1).pdf';PDF_SHA='889adb94f512b1f90725e849b2292e95be7505c5a18a5afcf04a255a2f753b93'
APPROVED='24c847a3096c2276fed235502b1032e7c0d4e780fa38cf8bba4c9faa4eb2d7dc'
NUMBERS=list(range(46,59));KEYS=[1,4,2,2,4,2,1,4,4,4,2,2,2]
CODES=[f'KN{n:04}' for n in range(42,53)]+['KN0228','KN0054']
FILE='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z04.json'
HELD={'ex1':[21,38,40,41]+list(range(59,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 a=json.loads((OUT/'source-audit.json').read_text());b=json.loads((OUT/'browser-audit.json').read_text())
 idx=json.loads((OUT/'data/practice-bank-index.json').read_text());old=json.loads((D/'practice-bank-index.json').read_text())
 assert sha((R/'source-pdfs'/PDF).read_bytes())==a['source_sha256']==PDF_SHA
 assert a['status']=='UNPUBLISHED KINEMATICS I Q46–58 PREVIEW' and not a['production_verified']
 assert a['pdf_pages_question']==[6] and a['pdf_page_printed_key']==22
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 assert a['chapter_assignments']=={'Motion in a Straight Line':NUMBERS} and a['held_source_questions']==HELD
 assert a['figures']==[] and a['bank_files']==[FILE] and a['all_scientific_answers_independently_verified']
 assert sorted(a['scientific_answer_checks'],key=int)==[str(n) for n in NUMBERS]
 assert old['chapterCounts']['Physics|Motion in a Plane']==1471 and old['chapterCounts']['Physics|Motion in a Straight Line']==1134
 assert len(old['files'])==231 and len(idx['files'])==232
 assert idx['chapterCounts']['Physics|Motion in a Plane']==1471 and idx['chapterCounts']['Physics|Motion in a Straight Line']==1134
 assert FILE not in old['files'] and not (D/FILE).exists() and FILE in idx['files']
 assert b['status'].startswith('UNPUBLISHED') and b['errors']==[]
 assert [(v['width'],v['height'],v['rendered'],v['decodedFigures']) for v in b['viewports']]==[(1280,900,13,0),(390,844,13,0)]
 bank=json.loads((OUT/'data'/FILE).read_text());qs=bank['questions'];rows=a['questions']
 assert (bank['sourceId'],bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==(
    'allen-pdf-kinematics','Physics','Motion in a Straight Line','ex1',PDF)
 assert [q['no'] for q in qs]==NUMBERS and len(rows)==13
 approved=[{k:q[k] for k in ('no','q','o','a','c','img')} for q in qs]
 assert sha(json.dumps(approved,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==APPROVED
 existing=set()
 for name in old['files']:
  if name.startswith('physics-'):
   existing.update(q['id'] for q in json.loads((D/name).read_text())['questions'])
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,qs,rows):
  assert q['id']==q['qKey']==row['id']==f'physics-kinematics-pdf-ex1-q{n:03}' and q['id'] not in existing
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==6
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert q['c']==row['chapter']=='Motion in a Straight Line'
  assert q['sourcePdf']==PDF and q['source']=='allen-pdf-kinematics' and q['section']=='ex1'
  assert code==row['publisher_code'] and code in q['note'] and f'Q{n} · PDF p.6' in q['note']
  assert sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==len(set(q['o']))==4
  assert [sha(x.encode()) for x in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==[] and q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
 assert qs[11]['o'][1]==r'$h_1=\dfrac{h_2}{3}=\dfrac{h_3}{5}$' and qs[-1]['note'].endswith('KN0054')
 print('PASS UNPUBLISHED p.6 overlay: thirteen source-locked candidates, 52 ordered choices; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
