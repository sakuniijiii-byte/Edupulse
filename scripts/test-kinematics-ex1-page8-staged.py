#!/usr/bin/env python3
"""Guard the unpublished Kinematics I p.8 split-chapter overlay."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page8-preview';D=R/'data'
PDF='EXERCISE - KINEMATICS (1).pdf';PDF_SHA='889adb94f512b1f90725e849b2292e95be7505c5a18a5afcf04a255a2f753b93'
APPROVED='6b273983648c285df93d06efc1b9987f183a586c1736a1d7044791c221f09412'
NUMBERS=list(range(71,82));KEYS=[2,1,3,2,3,3,2,2,1,2,1]
CODES=[f'KN{n:04}' for n in range(67,78)]
CHAPTERS={'Motion in a Plane':[71,76],'Motion in a Straight Line':[72,73,74,75,77,78,79,80,81]}
FILES={'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z03.json',
       'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z06.json'}
HELD={'ex1':[21,38,40,41]+list(range(82,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 a=json.loads((OUT/'source-audit.json').read_text());b=json.loads((OUT/'browser-audit.json').read_text())
 idx=json.loads((OUT/'data/practice-bank-index.json').read_text());old=json.loads((D/'practice-bank-index.json').read_text())
 assert sha((R/'source-pdfs'/PDF).read_bytes())==a['source_sha256']==PDF_SHA
 assert a['status']=='UNPUBLISHED KINEMATICS I PDF P.8 Q71–81 PREVIEW' and not a['production_verified']
 assert a['pdf_pages_question']==[8] and a['pdf_page_printed_key']==22
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 assert a['chapter_assignments']==CHAPTERS and a['held_source_questions']==HELD
 assert a['figures']==[] and a['bank_files']==FILES and a['all_scientific_answers_independently_verified']
 assert sorted(a['scientific_answer_checks'],key=int)==[str(n) for n in NUMBERS]
 assert old['chapterCounts']['Physics|Motion in a Plane']==1471 and old['chapterCounts']['Physics|Motion in a Straight Line']==1134
 assert len(old['files'])==233 and len(idx['files'])==235
 assert [idx['chapterCounts']['Physics|'+ch] for ch in FILES]==[100,66]
 assert [(v['width'],v['height'],v['rendered'],v['decodedFigures']) for v in b['viewports']]==[(1280,900,11,0),(390,844,11,0)]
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
 assert len(qs)==len(rows)==11 and [q['no'] for q in qs]==NUMBERS
 # Compare ordered answers too: Q71's generic stem resembles a published question,
 # but its four statements and keyed answer are entirely different.
 old_content=[]
 for name in old['files']:
  if name.startswith('physics-'):
   old_content.extend(json.loads((D/name).read_text())['questions'])
 assert not {q['id'] for q in qs}&{q['id'] for q in old_content}
 assert all((q['q'],tuple(q['o'])) not in {(x['q'],tuple(x['o'])) for x in old_content} for q in qs)
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,qs,rows):
  assert q['id']==q['qKey']==row['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==8
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert q['c']==row['chapter']==next(ch for ch,ns in CHAPTERS.items() if n in ns)
  assert q['sourcePdf']==PDF and q['source']=='allen-pdf-kinematics' and q['section']=='ex1'
  assert code==row['publisher_code'] and code in q['note'] and f'Q{n} · PDF p.8' in q['note']
  assert sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==len(set(q['o']))==4
  assert [sha(x.encode()) for x in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==[] and q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
 assert qs[2]['o'][0]==r'all equal, being equal to $\sqrt{\dfrac{2}{g}}$ second.'
 assert qs[9]['o']==['mgd',r'$\sqrt{2gd}$',r'$2\sqrt{g/d}$',r'$2\sqrt{mg/d}$']
 print('PASS UNPUBLISHED p.8 overlay: eleven source-locked candidates, 44 ordered choices; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
