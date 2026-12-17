#!/usr/bin/env python3
"""Source-locked Exercise II Q14–24/Q26–30 and Q25 science hold, optional served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';BANK='physics-gravitation-allen-pdf-gravitation-ex2z01.json'
NUMBERS=list(range(14,25))+list(range(26,31));KEYS=[4,3,1,2,3,2,4,4,2,1,3,3,2,1,4,3]
CODES=['GR0159','GR0160','GR0161','GR0162','GR0163','GR0164','GR0165','GR0166','GR0167','GR0168','GR0169','GR0171','GR0172','GR0173','GR0174','GR0175']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main(origin):
 idx=json.loads((DATA/'practice-bank-index.json').read_text());audit=json.loads((DATA/'pdf-gravitation-ex2-late-source-review.json').read_text());manifest=json.loads((DATA/'pdf-gravitation-ex2-late-chapter-manifest.json').read_text());prior=json.loads((DATA/'pdf-gravitation-ex3-chapter-manifest.json').read_text())
 assert audit['source_sha256']==manifest['source_sha256']==prior['source_sha256']
 src=ROOT/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']
 assert idx['chapterCounts']['Physics|Gravitation']>=25 and manifest['chapter_counts']['Physics|Gravitation']==25
 assert manifest['bank_files']==[BANK] and BANK in idx['files'] and manifest['previously_published_exercises']==prior['bank_files']
 assert manifest['new_questions']==manifest['printed_key_cells']==16 and manifest['new_ordered_choices']==64
 assert manifest['held_source_questions']=={'ex1':{'numbers':list(range(1,101)),'count':100},'ex2':{'numbers':list(range(1,14))+[25],'count':14}}
 assert audit['held_source_questions']=={'ex1':list(range(1,101)),'ex2':list(range(1,14))+[25]}
 assert audit['printed_key_selected_in_question_order']==KEYS and audit['printed_codes_selected_in_question_order']==CODES
 assert audit['q25_hold_reason'].startswith('At t=4T/7') and audit['printed_key_entire_exercise_II'][24]==3
 assert audit['local_published'] and manifest['local_preview_passed'] and audit['browser_rendered_per_viewport']==16
 assert not audit['all_scientific_answers_independently_verified'] and not audit['production_verified'] and not manifest['production_verified']
 assert audit['figures']==[] and manifest['figure_files']=={} and manifest['figure_assignments']==0
 raw=(DATA/BANK).read_bytes();bank=json.loads(raw)
 if origin:
  with urllib.request.urlopen(origin.rstrip('/')+'/data/'+BANK,timeout=20) as response:assert response.status==200 and response.read()==raw
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex2',audit['source_pdf'])
 assert len(bank['questions'])==len(audit['questions'])==16
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,bank['questions'],audit['questions']):
  page=15 if n<=17 else 16 if n<=27 else 17
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex2-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page and q['sourcePdf']==audit['source_pdf']
  assert r['publisher_code']==code and code in q['note'] and q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 print('PASS: Gravitation II Q14–24/Q26–30, keys and 64 choices; Q25/Exercise I held; II Q1–13 held at this batch’s checkpoint'+ ('; bank bytes at '+origin if origin else ''))
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--base-url');main(parser.parse_args().base_url)
