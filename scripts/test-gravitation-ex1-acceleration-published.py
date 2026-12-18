#!/usr/bin/env python3
"""Source-locked next Gravitation I batch, printed keys/holds, optional served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';BANK='physics-gravitation-allen-pdf-gravitation-ex1z02.json'
NUMBERS=list(range(26,36));KEYS=[1,1,1,2,1,1,2,2,3,1];CODES=[f'GR{n:04}' for n in NUMBERS]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main(origin):
 idx=json.loads((DATA/'practice-bank-index.json').read_text());audit=json.loads((DATA/'pdf-gravitation-ex1-acceleration-source-review.json').read_text());manifest=json.loads((DATA/'pdf-gravitation-ex1-acceleration-chapter-manifest.json').read_text());prior=json.loads((DATA/'pdf-gravitation-ex1-next-chapter-manifest.json').read_text())
 assert audit['source_sha256']==manifest['source_sha256']==prior['source_sha256']
 src=ROOT/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']
 assert manifest['chapter_counts']['Physics|Gravitation']==69 and idx['chapterCounts']['Physics|Gravitation']>=69 # Historical release, later banks may extend the chapter.
 assert manifest['bank_files']==[BANK] and BANK in idx['files']
 assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert manifest['new_questions']==manifest['printed_key_cells']==10 and manifest['new_ordered_choices']==40
 assert manifest['held_source_questions']=={'ex1':{'numbers':[1,11,12]+list(range(36,101)),'count':68},'ex2':{'numbers':[11,25],'count':2}}
 assert audit['held_source_questions']=={'ex1':[1,11,12]+list(range(36,101)),'ex2':[11,25]}
 assert audit['pdf_pages_question']==[5] and audit['pdf_page_printed_key']==13
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==CODES
 assert audit['local_published'] and manifest['local_preview_passed']
 assert audit['browser_rendered_per_viewport']==10 and not audit['all_scientific_answers_independently_verified']
 assert not audit['production_verified'] and not manifest['production_verified'] and audit['figures']==[] and manifest['figure_files']=={}
 raw=(DATA/BANK).read_bytes();bank=json.loads(raw)
 if origin:
  with urllib.request.urlopen(origin.rstrip('/')+'/data/'+BANK,timeout=20) as response:assert response.status==200 and response.read()==raw
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',audit['source_pdf'])
 assert len(bank['questions'])==len(audit['questions'])==10
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,bank['questions'],audit['questions']):
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==5
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 print('PASS Gravitation I Q26–35, 40 ordered choices and printed keys; Q1/Q11–12/Q36–100 and II Q11/Q25 held'+ ('; bank byte-matched at '+origin if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
