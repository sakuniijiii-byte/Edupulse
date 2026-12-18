#!/usr/bin/env python3
"""Guard printed Gravitation I Q36–52, graph slots, held rows and optional served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';BANK='physics-gravitation-allen-pdf-gravitation-ex1z03.json'
NUMBERS=list(range(36,53));KEYS=[4,1,4,3,1,3,1,1,2,4,1,4,4,3,4,1,4]
CODES=['GR0100','GR0105','GR0036','GR0037','GR0038','GR0039','GR0040','GR0042','GR0043','GR0044','GR0045','GR0046','GR0048','GR0101','GR0049','GR0050','GR0051']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:assert response.status==200 and response.read()==raw,path
def main(origin):
 idx=json.loads((DATA/'practice-bank-index.json').read_text())
 audit=json.loads((DATA/'pdf-gravitation-ex1-potential-source-review.json').read_text())
 manifest=json.loads((DATA/'pdf-gravitation-ex1-potential-chapter-manifest.json').read_text())
 prior=json.loads((DATA/'pdf-gravitation-ex1-acceleration-chapter-manifest.json').read_text())
 src=ROOT/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']==manifest['source_sha256']==prior['source_sha256']
 assert manifest['chapter_counts']['Physics|Gravitation']==86 and idx['chapterCounts']['Physics|Gravitation']>=86
 assert manifest['bank_files']==[BANK] and BANK in idx['files']
 assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert manifest['new_questions']==manifest['printed_key_cells']==17 and manifest['new_ordered_choices']==68
 held={'ex1':[1,11,12]+list(range(53,101)),'ex2':[11,25]}
 assert manifest['held_source_questions']=={'ex1':{'numbers':held['ex1'],'count':51},'ex2':{'numbers':[11,25],'count':2}}
 assert audit['held_source_questions']==held and audit['pdf_pages_question']==[6,7] and audit['pdf_page_printed_key']==13
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==CODES
 assert audit['local_published'] and manifest['local_preview_passed'] and audit['browser_rendered_per_viewport']==17
 assert not audit['production_verified'] and not manifest['production_verified'] and not audit['all_scientific_answers_independently_verified']
 raw=(DATA/BANK).read_bytes();bank=json.loads(raw)
 if origin:served(origin,'data/'+BANK,raw)
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',audit['source_pdf'])
 assert len(bank['questions'])==len(audit['questions'])==17 and len(audit['figures'])==5
 figures={f['ref']:f for f in audit['figures']};assert len(figures)==5
 assert set(manifest['figure_files'])==set(figures) and manifest['figure_assignments']==5
 expected_clips={
  'physics-gravitation-ex1-q036-graphs.png':[74,144,280,296],
  'physics-gravitation-ex1-q039-option1.png':[89,660,201,721],
  'physics-gravitation-ex1-q039-option2.png':[89,719,201,780],
  'physics-gravitation-ex1-q039-option3.png':[345,73,456,137],
  'physics-gravitation-ex1-q039-option4.png':[345,139,456,202]}
 for ref,f in figures.items():
  name=Path(ref).name;assert name in expected_clips and f['clip_points']==expected_clips[name]
  assert f['pdf_page']==6 and f['printed_number']==(36 if name.startswith('physics-gravitation-ex1-q036') else 39)
  assert f['slot']==('stem' if f['printed_number']==36 else 'option')
  assert f['option_index']==(None if f['slot']=='stem' else int(name[-5])-1)
  assert f['visually_compared_with_print'] and f['excludes_neighbouring_questions']
  image=(ROOT/'images'/ref).read_bytes();assert image.startswith(b'\x89PNG\r\n\x1a\n') and sha(image)==f['sha256']==manifest['figure_files'][ref]
  if origin:served(origin,'images/'+ref,image)
 assigned=[]
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,bank['questions'],audit['questions']):
  page=6 if n<=42 else 7
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==(['pdf-figures/physics-gravitation-ex1-q036-graphs.png'] if n==36 else [])
  assert q['optionImages']==r['ordered_option_figures']
  assert q['optionImages']==([[f'pdf-figures/physics-gravitation-ex1-q039-option{i}.png'] for i in range(1,5)] if n==39 else [[],[],[],[]])
  assert all(o.strip() or q['optionImages'][i] for i,o in enumerate(q['o']))
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
  assigned+=q['img']+[f for group in q['optionImages'] for f in group]
 assert set(assigned)==set(figures) and len(assigned)==5
 print('PASS Gravitation I Q36–52, 68 ordered choices, 5 graph crops and printed keys; Q1/Q11–12/Q53–100 and II Q11/Q25 held'+ ('; bank and crops byte-matched at '+origin if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
