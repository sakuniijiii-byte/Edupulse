#!/usr/bin/env python3
"""Pinned Kinematics I PDF p.9 source-key, ordered-option and figure guard."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Straight Line'
BANK='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z07.json';REVIEW='pdf-kinematics-ex1-page9-source-review.json';MANIFEST='pdf-kinematics-ex1-page9-chapter-manifest.json'
KEY=[1,3,2,4,3,4,2,4,4];CODES=['KN0078','KN0079','KN0080','KN0081','KN0082','KN0084','KN0085','KN0086','KN0087']
DIGEST='d8fd764d39871dba4166f5ba49bb4fde5134f8b7bc26a2d9685600b5a9384684'
FIGURES={'q88-plot':'a1d016d839f730223b502782e2fed6c3f35b2e25c22d9b66d4afed6f01130dc3','q89-opt1':'24844e4f7fab3accdf6e5076fba5976f779428fc20ba8c962b00c8d37050cdf9','q89-opt2':'52bbafdd0784615377f6df497d4cab414f1bab16362f810d6dcec928d2540ff4','q89-opt3':'5bf7763e7fd1360af56480ccfcff08e38302226a96f10e63cd3d931af52b42e7','q89-opt4':'ebc2682dea63edbadc46c68aac5afbde8c63b19e1aaffc0cfae0bb5f57f42d05','q90-plot':'e32adac2bbfa836159994ea6da84709400fb93c5b782df8b4f8d73c24e12ff01'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 section=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert section['text_layer_key_candidate'][81:90]==KEY and section['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=524 and idx['chapterCounts']['Physics|'+CH]>=102 and idx['files'].count(BANK)==1
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());qs=bank['questions'];rows=audit['questions']
 assert bank['chapter']==CH and bank['exercise']=='ex1' and bank['sourcePdf']==PDF and bank['sourceId']=='allen-pdf-kinematics'
 assert audit['source_sha256']==mf['source_sha256']==src['sha256'] and audit['printed_key_pdf_page']==22 and audit['source_question_pdf_pages']==[9]
 assert mf['bank_files']==[BANK] and mf['new_questions']==8 and mf['new_ordered_choices']==32 and mf['held_questions']==[82]
 assert audit['held_source_questions']['82']['printed_key']==1 and audit['held_source_questions']['82']['reason']
 assert [q['no'] for q in qs]==list(range(83,91)) and len(rows)==8
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES}
 assert audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];answer=KEY[n-82]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==9 and q['sourcePdf']==PDF and r['publisher_code']==CODES[n-82]
  assert q['a']==r['printed_key']==answer and q['acceptedCorrect']==[answer-1]
  assert q['lockOrder'] is True and q['pdfReviewComplete'] is False and q['c']==r['chapter']==CH
  assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  imgs=[mf['figure_files'][f'q{n}-plot']] if n in (88,90) else []
  options=[[mf['figure_files'][f'q89-opt{i}']] for i in range(1,5)] if n==89 else [[],[],[],[]]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==options
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.9: eight source-reviewed cards, one hold, six figures; production unverified')
if __name__=='__main__':main()
