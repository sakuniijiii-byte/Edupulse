#!/usr/bin/env python3
"""Pinned Kinematics I PDF p.12 source-key, ordered-option and figure guard."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Straight Line'
BANK='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z10.json';REVIEW='pdf-kinematics-ex1-page12-source-review.json';MANIFEST='pdf-kinematics-ex1-page12-chapter-manifest.json'
KEY=[4,2,2,3,1,2];CODES=[f'KN{n:04}' for n in range(101,107)]
DIGEST='87c127f667001109d37562cc8f0ee7fc32bc1c5f96257c91aa370edba5bb0a06'
FIGURES={'q104-plot': '887cce4429c970d394b56af82f502d7a889259e50b10235323cb41be176ad4ce', 'q106-plot': '653512cf1f3263ba5b9daaa48279b3e43d6e846cf47d3520d0a76cc2872ac544', 'q107-plot': '16ff8baa8baebd740e072a34ff7bdd572ad72e69724430c5d6d7ed849546d021', 'q108-opt1': '8a9dc76fcc9cc2fde9b151d6c3158487def47cc56eea916f81266b2ac1cb9efb', 'q108-opt2': '0e670738b55d14df4a4755ba4d8d6266c5757559293d6e46a8aa8630539b1b8a', 'q108-opt3': '9d49815d6f5d0c4f160fa5f05126c84aa8e49801700aeb0b993a54884e6210f5', 'q108-opt4': 'c035f5a0ad1dc88798d0f00eb873fad78fdf8ab2fb3021542ef90d203c34b004', 'q109-opt1': '10ae1af76bb46a3d6c5e44b073946c77f6159b4f4f11ccf5557b962d37508386', 'q109-opt2': '0102b369b0e7eefe84f6683ccca0b6a22a900a11d1221f7aa1f8ef283a09f755', 'q109-opt3': '6c5af78f15282511e27623194fa8eafe32af62c64989cbcf62b1af118f1452d7', 'q109-opt4': '466996ae6b2d81cbc6004ad198a4824a1e9fab994ebb1b8ae2af06cff4ddf8cd'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 section=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert section['text_layer_key_candidate'][103:109]==KEY and section['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=527 and idx['chapterCounts']['Physics|'+CH]>=119 and idx['files'].count(BANK)==1
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());qs=bank['questions'];rows=audit['questions']
 assert bank['chapter']==CH and bank['exercise']=='ex1' and bank['sourcePdf']==PDF and bank['sourceId']=='allen-pdf-kinematics'
 assert audit['source_sha256']==mf['source_sha256']==src['sha256'] and audit['printed_key_pdf_page']==22 and audit['source_question_pdf_pages']==[12]
 assert mf['bank_files']==[BANK] and mf['new_questions']==5 and mf['new_ordered_choices']==20 and mf['held_questions']==[105]
 assert audit['held_source_questions']['105']['printed_key']==2 and audit['held_source_questions']['105']['reason']
 assert [q['no'] for q in qs]==[104,106,107,108,109] and len(rows)==5
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES}
 assert audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];answer=KEY[n-104]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==12 and q['sourcePdf']==PDF and r['publisher_code']==CODES[n-104]
  assert q['a']==r['printed_key']==answer and q['acceptedCorrect']==[answer-1]
  assert q['lockOrder'] is True and q['pdfReviewComplete'] is False and q['c']==r['chapter']==CH
  assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  imgs=[mf['figure_files'][f'q{n}-plot']] if n in (104,106,107) else []
  options=[[mf['figure_files'][f'q{n}-opt{i}']] for i in range(1,5)] if n in (108,109) else [[],[],[],[]]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==options
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.12: five source-reviewed cards, one hold, eleven figures; production unverified')
if __name__=='__main__':main()
