#!/usr/bin/env python3
"""Guard source-locked Q92–93/Q96–100 and both diagram assignments."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
R=Path(__file__).resolve().parents[1];D=R/'data';BANK='physics-gravitation-allen-pdf-gravitation-ex1z08.json'
NUMBERS=[92,93,96,97,98,99,100];KEYS=[3,2,4,4,3,2,2]
CODES=['GR0094','GR0095','GR0096','GR0097','GR0098','GR0102','GR0107']
CLIPS={92:[111,170,219,279],97:[405,405,550,486]}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:assert response.status==200 and response.read()==raw
def main(origin):
 a=json.loads((D/'pdf-gravitation-ex1-last-page-source-review.json').read_text())
 m=json.loads((D/'pdf-gravitation-ex1-last-page-chapter-manifest.json').read_text())
 prior=json.loads((D/'pdf-gravitation-ex1-page11-chapter-manifest.json').read_text())
 idx=json.loads((D/'practice-bank-index.json').read_text());raw=(D/BANK).read_bytes();bank=json.loads(raw)
 src=R/'source-pdfs'/a['source_pdf']
 if src.exists():assert sha(src.read_bytes())==a['source_sha256']
 assert a['source_sha256']==m['source_sha256']==prior['source_sha256']
 assert m['chapter_counts']['Physics|Gravitation']==130 and idx['chapterCounts']['Physics|Gravitation']>=130
 assert m['bank_files']==[BANK] and BANK in idx['files']
 assert set(m['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert m['new_questions']==m['printed_key_cells']==7 and m['new_ordered_choices']==28
 held={'ex1':[1,11,12,86,88,94,95],'ex2':[11,25]}
 assert m['held_source_questions']=={'ex1':{'numbers':held['ex1'],'count':7},'ex2':{'numbers':[11,25],'count':2}}
 assert a['held_source_questions']==held and a['pdf_pages_question']==[12,13] and a['pdf_page_printed_key']==13
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 assert a['local_published'] and m['local_preview_passed'] and a['browser_rendered_per_viewport']==7
 assert a['all_scientific_answers_independently_verified'] and sorted(a['scientific_answer_checks'],key=int)==[str(n) for n in NUMBERS]
 assert not a['production_verified'] and not m['production_verified']
 assert 'GR0041/GR0047' in a['special_hold'] and len(bank['questions'])==len(a['questions'])==7
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',a['source_pdf'])
 if origin:served(origin,'data/'+BANK,raw)
 refs=[]
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,bank['questions'],a['questions']):
  page=13 if n==100 else 12
  assert q['id']==q['qKey']==row['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==page
  assert q['sourcePdf']==a['source_pdf'] and row['publisher_code']==code and code in q['note']
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==([f'pdf-figures/physics-gravitation-ex1-q{n:03}-'+('energy' if n==92 else 'ellipse')+'.png'] if n in CLIPS else [])
  assert q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
  refs+=q['img']
 assert len(refs)==m['figure_assignments']==2 and set(refs)==set(m['figure_files'])
 for f in a['figures']:
  ref=f['ref'];assert f['pdf_page']==12 and f['clip_points']==CLIPS[f['printed_number']] and f['slot']=='stem'
  img=(R/'images'/ref).read_bytes();assert img.startswith(b'\x89PNG\r\n\x1a\n') and sha(img)==f['sha256']==m['figure_files'][ref]
  if origin:served(origin,'images/'+ref,img)
 assert bank['questions'][-1]['o']==[r'$v_e=\sqrt{2v_0}$',r'$v_e=\sqrt{2}v_0$',r'$v_0=\sqrt{2v_e}$',r'$v_0=v_e$']
 print('PASS Gravitation I Q92–93/Q96–100, 28 ordered choices, 2 complete stem figures; Q94/Q95 held'+ ('; served bytes match' if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
