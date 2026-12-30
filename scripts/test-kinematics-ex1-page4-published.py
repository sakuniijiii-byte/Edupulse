#!/usr/bin/env python3
"""Source-locked Kinematics I PDF p.4 Q22–33, Q21 hold and served-byte gate."""
import argparse,hashlib,json,urllib.request
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';OUT=R/'.cache/new-physics-review/kinematics-ex1-page4-preview'
PDF='EXERCISE - KINEMATICS (1).pdf';PDF_SHA='889adb94f512b1f90725e849b2292e95be7505c5a18a5afcf04a255a2f753b93'
APPROVED_SHA='dfde76933eb4591d960f10fcc263e7236856c5480230010351f55fddc595691e'
FILE='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z02.json'
NUMBERS=list(range(22,34));KEYS=[2,3,3,3,2,1,3,4,1,3,3,2];CODES=[f'KN{n:04}' for n in range(19,31)]
HELD={'ex1':[21]+list(range(34,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=30) as response:assert response.status==200 and response.read()==raw,path
def verify(staged=False,origin=None):
 directory=OUT/'data' if staged else D
 a_path=OUT/'source-audit.json' if staged else D/'pdf-kinematics-ex1-page4-source-review.json'
 a=json.loads(a_path.read_text());idx_raw=(directory/'practice-bank-index.json').read_bytes();idx=json.loads(idx_raw)
 assert a['status']==('UNPUBLISHED KINEMATICS I Q22–33 PREVIEW' if staged else 'LOCALLY PUBLISHED KINEMATICS I Q22–33; Q21 HELD; PRODUCTION NOT VERIFIED')
 assert a['source_pdf']==PDF and a['source_sha256']==PDF_SHA
 src=R/'source-pdfs'/PDF
 if src.exists():assert sha(src.read_bytes())==PDF_SHA
 assert a['pdf_pages_question']==[4] and a['pdf_page_printed_key']==22
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 assert a['chapter_assignments']=={'Motion in a Straight Line':NUMBERS} and a['held_source_questions']==HELD
 assert a['figures']==[] and a['all_scientific_answers_independently_verified']
 assert sorted(a['scientific_answer_checks'],key=int)==[str(n) for n in NUMBERS] and not a['production_verified']
 if staged:
  assert idx['chapterCounts']['Physics|Motion in a Plane']==1471 and idx['chapterCounts']['Physics|Motion in a Straight Line']==1134
 else:
  assert idx['chapterCounts']['Physics|Motion in a Plane']>=97 and idx['chapterCounts']['Physics|Motion in a Straight Line']>=24
 assert FILE in idx['files']
 raw=(directory/FILE).read_bytes();bank=json.loads(raw);qs=bank['questions'];rows=a['questions']
 assert (bank['sourceId'],bank['chapter'],bank['subject'],bank['exercise'],bank['sourcePdf'])==(
    'allen-pdf-kinematics','Motion in a Straight Line','Physics','ex1',PDF)
 assert [q['no'] for q in qs]==NUMBERS and len(qs)==len(rows)==12
 approved=[{k:q[k] for k in ('no','q','o','a','c','img')} for q in qs]
 assert sha(json.dumps(approved,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==APPROVED_SHA
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,qs,rows):
  ident=f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['id']==q['qKey']==row['id']==ident
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==4
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert q['c']==row['chapter']=='Motion in a Straight Line'
  assert q['sourcePdf']==PDF and q['source']=='allen-pdf-kinematics' and q['section']=='ex1'
  assert row['publisher_code']==code and code in q['note'] and f'Q{n} · PDF p.4' in q['note']
  assert sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==len(set(q['o']))==4
  assert [sha(x.encode()) for x in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==[] and q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
 assert qs[2]['o'][1]==r'$\dfrac{2\nu(\nu_0+\nu_1)}{\nu_0+\nu_1+\nu_2}$'  # Printed unindexed ν: do not silently fix.
 assert qs[5]['o'][0]=='9m'
 if staged:
  assert not (D/FILE).exists()
  b=json.loads((OUT/'browser-audit.json').read_text())
  assert b['status'].startswith('UNPUBLISHED') and b['errors']==[]
  assert [(v['width'],v['height'],v['rendered'],v['decodedFigures']) for v in b['viewports']]==[(1280,900,12,0),(390,844,12,0)]
  old=json.loads((D/'practice-bank-index.json').read_text())
  assert len(old['files'])==228 and FILE not in old['files']
  assert old['chapterCounts']['Physics|Motion in a Straight Line']==1134
 else:
  m=json.loads((D/'pdf-kinematics-ex1-page4-chapter-manifest.json').read_text())
  assert a['local_published'] and m['source_pdf']==PDF and m['source_sha256']==PDF_SHA
  assert m['bank_files']==[FILE] and m['chapter_counts']=={'Physics|Motion in a Plane':97,'Physics|Motion in a Straight Line':24}
  assert m['new_questions']==m['printed_key_cells']==12 and m['new_ordered_choices']==48
  assert m['figure_assignments']==0 and m['figure_files']=={} and m['held_source_questions']==HELD
  assert m['local_preview_passed'] and m['source_review_file']=='data/'+a_path.name and not m['production_verified']
  assert len(idx['files'])>=229
 if origin:
  served(origin,'data/'+FILE,raw);served(origin,'data/practice-bank-index.json',idx_raw)
  if not staged:served(origin,'data/'+a_path.name,a_path.read_bytes())
 print(f"PASS {'staged' if staged else 'published-local'} Kinematics I Q22–33, 48 ordered choices, no diagrams; Q21 held"+
       ('; served bytes match, not production verified' if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--staged',action='store_true');p.add_argument('--base-url')
 args=p.parse_args();verify(args.staged,args.base_url)
