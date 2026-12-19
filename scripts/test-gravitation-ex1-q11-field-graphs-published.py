#!/usr/bin/env python3
"""Pinned Q11 field-vector sign, option-order, source figure and answer-grid guard."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Gravitation - Exercise (1).pdf';CH='Gravitation'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z10.json';REVIEW='pdf-gravitation-ex1-q11-field-graphs-source-review.json';MANIFEST='pdf-gravitation-ex1-q11-field-graphs-chapter-manifest.json'
DIGEST='24aad2d33616af0bfdc527a7a4b6a07c195c8d6945391f92e15f726e886e0c3e';FIGURES={'q011-opt1': 'cfdad3829d4b110dfff3eb37d453c26207a6976dc60d10d349683f1cb370e1d5', 'q011-opt2': '8e49a577e7f5b671f5c89af9c793812134ed77482d3c0de1d4c88c3bea19843a', 'q011-opt3': '3c284ea9762e7739dd93b88c66f45da295214724033ddae0a0c3deef3eb1de20', 'q011-opt4': 'eaf1bbfff79ca01b5791f22d3c15159f8a68feee999c5788a031ddf697fc687e'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][10]==1 and sec['printed_key_pdf_page']==13
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=543 and idx['chapterCounts']['Physics|'+CH]>=133 and idx['files'].count(BANK)==1
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());qs=bank['questions'];rows=audit['questions']
 assert bank['chapter']==CH and bank['exercise']=='ex1' and bank['sourcePdf']==PDF and bank['sourceId']=='allen-pdf-gravitation'
 assert audit['source_sha256']==mf['source_sha256']==src['sha256'] and audit['printed_key_pdf_page']==13 and audit['source_question_pdf_pages']==[3]
 assert mf['bank_files']==[BANK] and mf['new_questions']==1 and mf['new_ordered_choices']==4 and mf['held_questions']==[]
 assert audit['held_source_questions']=={} and len(qs)==len(rows)==1 and qs[0]['no']==11
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-gravitation-ex1-'+name+'.png' for name in FIGURES} and audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 q,r=qs[0],rows[0];assert q['id']==q['qKey']==r['id']=='physics-gravitation-pdf-ex1-q011'
 assert q['a']==r['printed_key']==1 and q['acceptedCorrect']==[0] and q['c']==r['chapter']==CH
 assert q['sourcePage']==r['pdf_page']==3 and r['publisher_code']=='GR0011'
 assert q['lockOrder'] is True and q['pdfReviewComplete'] is False and q['o']==['Graph (1)','Graph (2)','Graph (3)','Graph (4)']
 assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
 opts=[[mf['figure_files'][f'q011-opt{i}']] for i in range(1,5)]
 assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==opts
 assert '−GM/r²' in r['scientific_answer_check'] and 'positive magnitude' in r['scientific_answer_check']
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Gravitation I Q11: signed inward field, four ordered graph options; production unverified')
if __name__=='__main__':main()
