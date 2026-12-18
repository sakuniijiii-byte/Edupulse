#!/usr/bin/env python3
"""Guard published Q72–80 against source, manifest, ordered choices and served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
R=Path(__file__).resolve().parents[1];D=R/'data';BANK='physics-gravitation-allen-pdf-gravitation-ex1z06.json'
NUMBERS=list(range(72,81));KEYS=[1,1,4,2,3,2,3,3,2]
CODES=['GR0071','GR0072','GR0073','GR0075','GR0076','GR0077','GR0078','GR0079','GR0080']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main(origin):
 audit=json.loads((D/'pdf-gravitation-ex1-page10-source-review.json').read_text())
 manifest=json.loads((D/'pdf-gravitation-ex1-page10-chapter-manifest.json').read_text())
 prior=json.loads((D/'pdf-gravitation-ex1-planetary-chapter-manifest.json').read_text())
 idx=json.loads((D/'practice-bank-index.json').read_text());raw=(D/BANK).read_bytes();bank=json.loads(raw)
 src=R/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']
 assert audit['source_sha256']==manifest['source_sha256']==prior['source_sha256']
 assert manifest['chapter_counts']['Physics|Gravitation']==114 and idx['chapterCounts']['Physics|Gravitation']>=114
 assert manifest['bank_files']==[BANK] and BANK in idx['files']
 assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert manifest['new_questions']==manifest['printed_key_cells']==9 and manifest['new_ordered_choices']==36
 held={'ex1':[1,11,12]+list(range(81,101)),'ex2':[11,25]}
 assert manifest['held_source_questions']=={'ex1':{'numbers':held['ex1'],'count':23},'ex2':{'numbers':[11,25],'count':2}}
 assert audit['held_source_questions']==held and audit['pdf_pages_question']==[10] and audit['pdf_page_printed_key']==13
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==CODES
 assert audit['local_published'] and manifest['local_preview_passed'] and audit['browser_rendered_per_viewport']==9
 assert audit['all_scientific_answers_independently_verified'] and sorted(audit['scientific_answer_checks'])==[str(n) for n in NUMBERS]
 assert not audit['production_verified'] and not manifest['production_verified']
 assert audit['figures']==[] and manifest['figure_files']=={} and manifest['figure_assignments']==0
 assert len(bank['questions'])==len(audit['questions'])==9
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',audit['source_pdf'])
 if origin:
  with urllib.request.urlopen(origin.rstrip('/')+'/data/'+BANK,timeout=20) as response:assert response.status==200 and response.read()==raw
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,bank['questions'],audit['questions']):
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==10
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 assert 'round of earth' in bank['questions'][1]['q']
 assert bank['questions'][5]['o'][1]==r'$R^0$'
 assert bank['questions'][6]['o'][2]==r'$R\sqrt{\frac{g}{R+h}}$'
 print('PASS Gravitation I Q72–80, 36 ordered choices, printed keys, no figures; Q1/Q11–12/Q81–100 held'+ ('; served bytes match' if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
