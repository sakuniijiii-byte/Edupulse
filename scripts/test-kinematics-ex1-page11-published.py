#!/usr/bin/env python3
"""Pinned Kinematics I PDF p.11 source-key, ordered-option and figure guard."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Straight Line'
BANK='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z09.json';REVIEW='pdf-kinematics-ex1-page11-source-review.json';MANIFEST='pdf-kinematics-ex1-page11-chapter-manifest.json'
KEY=[4,1,3,2];CODES=[f'KN{n:04}' for n in range(97,101)]
DIGEST='90e5c4b4179bfd63de6f8f65b457e88a99edeb8e29ec77338ed89f944525d6fb'
FIGURES={'q102-opt1': 'd7339a6c980976b5b5dabbe8352914de52cb1f03a5ca8bcb34b87dd94f2b77e5', 'q102-opt2': '4a26bffff17eea209861dcf6c2145007b9628f82b2e3017e13266e9565e56484', 'q102-opt3': '2f1655caee60631a3fc7ce9925b0ec252fcc11e189bff791ce1441a06f726eab', 'q102-opt4': 'b17e601e90fbbefa81299407b0b28363d826419eaf8250c49f6a3da3795a2d42', 'q103-opt1': '5c8a35dfc39acb5bfff62d053c510243f4fa7369659020a527e5e5856262c5a0', 'q103-opt2': '306a9b1800a389259e688072ccc0cba404bb96ed89bcf16bedf11f6af60bf1c8', 'q103-opt3': '64364d60ea690d266c219e169147663ae4f029707362ff9fd99f58a64498cad3', 'q103-opt4': 'c7ab380fe3f7738fcdd4576631fdcbb52753f47a1d9d71ff7810eb3c7ecfa3b2'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 section=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert section['text_layer_key_candidate'][99:103]==KEY and section['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=526 and idx['chapterCounts']['Physics|'+CH]>=114 and idx['files'].count(BANK)==1
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());qs=bank['questions'];rows=audit['questions']
 assert bank['chapter']==CH and bank['exercise']=='ex1' and bank['sourcePdf']==PDF and bank['sourceId']=='allen-pdf-kinematics'
 assert audit['source_sha256']==mf['source_sha256']==src['sha256'] and audit['printed_key_pdf_page']==22 and audit['source_question_pdf_pages']==[11]
 assert mf['bank_files']==[BANK] and mf['new_questions']==3 and mf['new_ordered_choices']==12 and mf['held_questions']==[101]
 assert audit['held_source_questions']['101']['printed_key']==1 and audit['held_source_questions']['101']['reason']
 assert [q['no'] for q in qs]==[100,102,103] and len(rows)==3
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES}
 assert audit['figure_sha256']==FIGURES
 assert sha((R/'images/pdf-figures/physics-kinematics-ex1-q95-rocket.png').read_bytes())=='916b59b301a2bd8aed0d07a3e650c6a75f70c03ce5f36e248a20d8a246f7a823'
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];answer=KEY[n-100]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==11 and q['sourcePdf']==PDF and r['publisher_code']==CODES[n-100]
  assert q['a']==r['printed_key']==answer and q['acceptedCorrect']==[answer-1]
  assert q['lockOrder'] is True and q['pdfReviewComplete'] is False and q['c']==r['chapter']==CH
  assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  imgs=['pdf-figures/physics-kinematics-ex1-q95-rocket.png'] if n==100 else []
  options=[[mf['figure_files'][f'q{n}-opt{i}']] for i in range(1,5)] if n in (102,103) else [[],[],[],[]]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==options
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.11: three source-reviewed cards, one hold, eight figures; production unverified')
if __name__=='__main__':main()
