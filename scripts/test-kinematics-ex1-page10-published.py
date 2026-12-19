#!/usr/bin/env python3
"""Pinned Kinematics I PDF p.10 source-key, ordered-option and figure guard."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Straight Line'
BANK='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z08.json';REVIEW='pdf-kinematics-ex1-page10-source-review.json';MANIFEST='pdf-kinematics-ex1-page10-chapter-manifest.json'
KEY=[1,1,2,2,4,2,3,4,1];CODES=[f'KN{n:04}' for n in range(88,97)]
DIGEST='6694eacbc86597e38e2ad20ebcde49723fd4cdbddcb7f08858dc31d19868baa2'
FIGURES={'q91-plot': '3702da15e9ca009aee57c0109a69d8567a4ebb3212f5463a8f45d5e7cf3ba2a5', 'q92-plot': '280071d2cdc72b1234c39b3ef622c4f60c8ddf175390ad3f7282337bebd87b76', 'q93-plot': 'fcf23d3e6cfa36606b82458cf8c721eb446e3861fbaf6118167800a1d45b0926', 'q94-opt1': 'a53b943975e37b3ff66dbf5c5773df2bafc366a43c95d96228d615c026058c0c', 'q94-opt2': '51c4d2cdc8c9de44ba3b22ff50c744de95e1728061544cfd2dfe3b9eaede1c5c', 'q94-opt3': '40aef1cb2893841e8e3c120c6339ca4657c61f501bfcc2d5935c28232d175078', 'q94-opt4': 'ac79b8c9d97d5887ed10028d009bf1e948cd816153b1217517d027ae243cc214', 'q95-rocket': '916b59b301a2bd8aed0d07a3e650c6a75f70c03ce5f36e248a20d8a246f7a823'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 section=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert section['text_layer_key_candidate'][90:99]==KEY and section['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=525 and idx['chapterCounts']['Physics|'+CH]>=111 and idx['files'].count(BANK)==1
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());qs=bank['questions'];rows=audit['questions']
 assert bank['chapter']==CH and bank['exercise']=='ex1' and bank['sourcePdf']==PDF and bank['sourceId']=='allen-pdf-kinematics'
 assert audit['source_sha256']==mf['source_sha256']==src['sha256'] and audit['printed_key_pdf_page']==22 and audit['source_question_pdf_pages']==[10]
 assert mf['bank_files']==[BANK] and mf['new_questions']==9 and mf['new_ordered_choices']==36 and mf['held_questions']==[]
 assert audit['held_source_questions']=={}
 assert [q['no'] for q in qs]==list(range(91,100)) and len(rows)==9
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES}
 assert audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];answer=KEY[n-91]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==10 and q['sourcePdf']==PDF and r['publisher_code']==CODES[n-91]
  assert q['a']==r['printed_key']==answer and q['acceptedCorrect']==[answer-1]
  assert q['lockOrder'] is True and q['pdfReviewComplete'] is False and q['c']==r['chapter']==CH
  assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  imgs=[mf['figure_files'][f'q{n}-plot']] if n in (91,92,93) else ([mf['figure_files']['q95-rocket']] if n in (95,96,97,98,99) else [])
  options=[[mf['figure_files'][f'q94-opt{i}']] for i in range(1,5)] if n==94 else [[],[],[],[]]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==options
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.10: nine source-reviewed cards, eight figures; production unverified')
if __name__=='__main__':main()
