#!/usr/bin/env python3
"""Guard printed Gravitation III keys, held exercises, complete diagram and served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data'
BANK='physics-gravitation-allen-pdf-gravitation-ex3.json';REF='pdf-figures/physics-gravitation-ex3-q007.png'
KEYS=[1,4,4,4,4,4,1,1,2]
CODES=['GR0129','GR0130','GR0132','GR0133','GR0134','GR0135','GR0136','GR0137','GR0099']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
  assert response.status==200 and response.read()==raw,path
def main(origin):
 idx=json.loads((DATA/'practice-bank-index.json').read_text())
 manifest=json.loads((DATA/'pdf-gravitation-ex3-chapter-manifest.json').read_text())
 audit=json.loads((DATA/'pdf-gravitation-ex3-source-review.json').read_text())
 source=ROOT/'source-pdfs'/audit['source_pdf']
 if source.exists(): assert sha(source.read_bytes())==manifest['source_sha256']==audit['source_sha256']
 assert manifest['bank_files']==[BANK] and manifest['chapter_counts']['Physics|Gravitation']==9
 assert idx['chapterCounts']['Physics|Gravitation']>=9
 assert BANK in idx['files'] and manifest['new_questions']==manifest['printed_key_cells']==9 and manifest['new_ordered_choices']==36
 assert manifest['held_source_questions']=={'ex1':{'numbers':list(range(1,101)),'count':100},'ex2':{'numbers':list(range(1,31)),'count':30}}
 assert audit['held_source_questions']=={'ex1':list(range(1,101)),'ex2':list(range(1,31))}
 assert audit['printed_key_transcription']==KEYS and audit['printed_publisher_codes']==CODES
 assert audit['pdf_pages_question']==[18,19] and audit['pdf_page_printed_key']==19
 assert audit['local_published'] and manifest['local_preview_passed'] and audit['browser_rendered_per_viewport']==9
 assert not manifest['production_verified'] and not audit['production_verified'] and not audit['all_scientific_answers_independently_verified']
 raw=(DATA/BANK).read_bytes();bank=json.loads(raw)
 if origin:served(origin,'data/'+BANK,raw)
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex3',audit['source_pdf'])
 assert len(bank['questions'])==len(audit['questions'])==9
 assert len(audit['figures'])==1
 figure=audit['figures'][0];raw=(ROOT/'images'/REF).read_bytes()
 assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']==manifest['figure_files'][REF]
 assert (figure['ref'],figure['pdf_page'],figure['printed_number'],figure['slot'],figure['clip_points'])==(REF,18,7,'stem',[369,552,487,638])
 assert figure['visually_compared_with_print'] and figure['excludes_neighbouring_options']
 if origin:served(origin,'images/'+REF,raw)
 for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),1):
  page=18 if n<=7 else 19
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex3-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==CODES[n-1] and CODES[n-1] in q['note']
  assert q['a']==r['printed_key']==KEYS[n-1] and q['acceptedCorrect']==[KEYS[n-1]-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4
  assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==([REF] if n==7 else []) and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 assert audit['questions'][8]['nonsequential_code_retained'] and audit['nonsequential_code_note'].startswith('Q9 prints GR0099')
 print('PASS: Gravitation Exercise III Q1–9, printed keys/36 choices, complete ellipse, historical Exercise I/II hold ledger'+
       ('; bank and crop byte-matched at '+origin if origin else ''))
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--base-url');main(parser.parse_args().base_url)
