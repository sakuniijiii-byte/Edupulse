#!/usr/bin/env python3
"""Source-locked next Gravitation I batch, printed keys/holds, optional served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';BANK='physics-gravitation-allen-pdf-gravitation-ex1z05.json'
NUMBERS=list(range(63,72));KEYS=[1,3,2,1,3,1,3,4,3];CODES=[f'GR{n-1:04}' for n in NUMBERS]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main(origin):
 idx=json.loads((DATA/'practice-bank-index.json').read_text());audit=json.loads((DATA/'pdf-gravitation-ex1-planetary-source-review.json').read_text());manifest=json.loads((DATA/'pdf-gravitation-ex1-planetary-chapter-manifest.json').read_text());prior=json.loads((DATA/'pdf-gravitation-ex1-orbits-chapter-manifest.json').read_text())
 assert audit['source_sha256']==manifest['source_sha256']==prior['source_sha256']
 src=ROOT/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']
 assert manifest['chapter_counts']['Physics|Gravitation']==105 and idx['chapterCounts']['Physics|Gravitation']>=105 # Historical release, later banks may extend the chapter.
 assert manifest['bank_files']==[BANK] and BANK in idx['files']
 assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert manifest['new_questions']==manifest['printed_key_cells']==9 and manifest['new_ordered_choices']==36
 assert manifest['held_source_questions']=={'ex1':{'numbers':[1,11,12]+list(range(72,101)),'count':32},'ex2':{'numbers':[11,25],'count':2}}
 assert audit['held_source_questions']=={'ex1':[1,11,12]+list(range(72,101)),'ex2':[11,25]}
 assert audit['pdf_pages_question']==[9] and audit['pdf_page_printed_key']==13
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==CODES
 assert audit['local_published'] and manifest['local_preview_passed']
 assert audit['browser_rendered_per_viewport']==9 and audit['all_scientific_answers_independently_verified']
 assert not audit['production_verified'] and not manifest['production_verified'] and len(audit['figures'])==2 and manifest['figure_assignments']==2
 raw=(DATA/BANK).read_bytes();bank=json.loads(raw)
 if origin:
  with urllib.request.urlopen(origin.rstrip('/')+'/data/'+BANK,timeout=20) as response:assert response.status==200 and response.read()==raw
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',audit['source_pdf'])
 assert len(bank['questions'])==len(audit['questions'])==9
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,bank['questions'],audit['questions']):
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==9
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==([f'pdf-figures/physics-gravitation-ex1-q{n:03}-'+('ellipse' if n==63 else 'energy')+'.png'] if n in (63,64) else [])
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 refs={f['ref']:f for f in audit['figures']}
 assert set(refs)==set(manifest['figure_files']) and len(refs)==2
 for ref,f in refs.items():
  assert f['pdf_page']==9 and f['clip_points']==({63:[103,115,231,223],64:[103,315,258,418]}[f['printed_number']])
  image=(ROOT/'images'/ref).read_bytes();assert image.startswith(b'\x89PNG\r\n\x1a\n') and sha(image)==f['sha256']==manifest['figure_files'][ref]
  if origin:
   with urllib.request.urlopen(origin.rstrip('/')+'/images/'+ref,timeout=20) as response:assert response.status==200 and response.read()==image
 assert bank['questions'][5]['o'][3]=='all locations are eqaully good'
 assert 'additional velocity be given' in bank['questions'][6]['q']
 assert bank['questions'][8]['o'][1]==r'$h=\left[\frac{4\pi^2GM}{T^2}\right]^{1/2}-R$'
 assert '$r_p$' in bank['questions'][4]['q']
 print('PASS Gravitation I Q63–71, 36 ordered choices, 2 figures and printed keys; Q1/Q11–12/Q72–100 and II Q11/Q25 held'+ ('; bank byte-matched at '+origin if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
