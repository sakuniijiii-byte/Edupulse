#!/usr/bin/env python3
"""Guard first-page Gravitation II source, nine ordered crops and optional served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';BANK='physics-gravitation-allen-pdf-gravitation-ex2z00.json'
NUMBERS=list(range(1,11))+[12,13];KEYS=[3,1,1,1,2,1,2,4,4,3,4,2]
CODES=['GR0109','GR0110','GR0111','GR0112','GR0113','GR0115','GR0116','GR0117','GR0118','GR0120','GR0123','GR0124']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:assert response.status==200 and response.read()==raw,path
def main(origin):
 idx=json.loads((DATA/'practice-bank-index.json').read_text());audit=json.loads((DATA/'pdf-gravitation-ex2-early-source-review.json').read_text());manifest=json.loads((DATA/'pdf-gravitation-ex2-early-chapter-manifest.json').read_text());prior=json.loads((DATA/'pdf-gravitation-ex2-late-chapter-manifest.json').read_text())
 src=ROOT/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']==manifest['source_sha256']==prior['source_sha256']
 assert idx['chapterCounts']['Physics|Gravitation']>=37 and manifest['chapter_counts']['Physics|Gravitation']==37
 assert manifest['bank_files']==[BANK] and BANK in idx['files'] and set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert manifest['new_questions']==manifest['printed_key_cells']==12 and manifest['new_ordered_choices']==48
 assert manifest['held_source_questions']=={'ex1':{'numbers':list(range(1,101)),'count':100},'ex2':{'numbers':[11,25],'count':2}}
 assert audit['held_source_questions']=={'ex1':list(range(1,101)),'ex2':[11,25]}
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==CODES
 assert audit['q11_hold_reason'].startswith('Printed key (4)') and audit['local_published'] and manifest['local_preview_passed']
 assert audit['browser_rendered_per_viewport']==12 and not audit['all_scientific_answers_independently_verified']
 assert not audit['production_verified'] and not manifest['production_verified']
 raw=(DATA/BANK).read_bytes();bank=json.loads(raw)
 if origin:served(origin,'data/'+BANK,raw)
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex2',audit['source_pdf'])
 assert len(bank['questions'])==len(audit['questions'])==12 and len(audit['figures'])==9
 assert set(manifest['figure_files'])=={f['ref'] for f in audit['figures']} and manifest['figure_assignments']==9
 for f in audit['figures']:
  assert f['pdf_page']==(14 if f['printed_number'] in (2,8) else 15)
  assert f['slot']==('stem' if f['printed_number']==13 else 'option') and f['visually_compared_with_print'] and f['excludes_neighbouring_questions']
  raw=(ROOT/'images'/f['ref']).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']==manifest['figure_files'][f['ref']]
  if origin:served(origin,'images/'+f['ref'],raw)
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,bank['questions'],audit['questions']):
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex2-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==(14 if n<=8 else 15)
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==(['pdf-figures/physics-gravitation-ex2-q013.png'] if n==13 else [])
  assert q['optionImages']==r['ordered_option_figures']
  assert [len(x) for x in q['optionImages']]==([1,1,1,1] if n in (2,8) else [0,0,0,0])
  assert (all(not x for x in q['o']) if n in (2,8) else all(q['o']))
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 print('PASS Gravitation II Q1–10/Q12–13, 48 ordered choices, nine complete plots; Q11/Q25 held'+ ('; bank and crops byte-matched at '+origin if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
