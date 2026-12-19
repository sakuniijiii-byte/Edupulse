#!/usr/bin/env python3
"""Guard published Q81–85/Q87/Q89–91 against source, manifest, ordered choices and served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
R=Path(__file__).resolve().parents[1];D=R/'data';BANK='physics-gravitation-allen-pdf-gravitation-ex1z07.json'
NUMBERS=[81,82,83,84,85,87,89,90,91];KEYS=[1,1,2,1,4,4,3,2,1]
CODES=['GR0081','GR0082','GR0083','GR0085','GR0086','GR0089','GR0091','GR0092','GR0093']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main(origin):
 audit=json.loads((D/'pdf-gravitation-ex1-page11-source-review.json').read_text())
 manifest=json.loads((D/'pdf-gravitation-ex1-page11-chapter-manifest.json').read_text())
 prior=json.loads((D/'pdf-gravitation-ex1-page10-chapter-manifest.json').read_text())
 idx=json.loads((D/'practice-bank-index.json').read_text());raw=(D/BANK).read_bytes();bank=json.loads(raw)
 src=R/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']
 assert audit['source_sha256']==manifest['source_sha256']==prior['source_sha256']
 assert manifest['chapter_counts']['Physics|Gravitation']==123 and idx['chapterCounts']['Physics|Gravitation']>=123
 assert manifest['bank_files']==[BANK] and BANK in idx['files']
 assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert manifest['new_questions']==manifest['printed_key_cells']==9 and manifest['new_ordered_choices']==36
 held={'ex1':[1,11,12]+[86,88]+list(range(92,101)),'ex2':[11,25]}
 assert manifest['held_source_questions']=={'ex1':{'numbers':held['ex1'],'count':14},'ex2':{'numbers':[11,25],'count':2}}
 assert audit['held_source_questions']==held and audit['pdf_pages_question']==[11] and audit['pdf_page_printed_key']==13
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
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==11
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 assert [q['no'] for q in bank['questions']]==NUMBERS and 86 not in NUMBERS and 88 not in NUMBERS
 assert '11.2' in audit['special_hold'] and '-1/2' in audit['special_hold']
 assert 'projected form' in bank['questions'][5]['q']
 assert 'radius R a round' in bank['questions'][-1]['q']
 assert bank['questions'][6]['o'][2]==r'$\sqrt{\frac{2}{3}}v_0$'
 print('PASS Gravitation I Q81–85/Q87/Q89–91, 36 ordered choices, printed keys, no figures; Q86/Q88 and Q1/Q11–12/Q92–100 held'+ ('; served bytes match' if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
