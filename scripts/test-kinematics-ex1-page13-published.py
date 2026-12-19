#!/usr/bin/env python3
"""Pinned Kinematics I PDF p.13 source-key, chapter split, graphs and option guard."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';STRAIGHT='Motion in a Straight Line';PLANE='Motion in a Plane'
BANKS={STRAIGHT:'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z11.json',PLANE:'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z04.json'}
REVIEW='pdf-kinematics-ex1-page13-source-review.json';MANIFEST='pdf-kinematics-ex1-page13-chapter-manifest.json'
KEY=[3,2,2,2,3,3,1,3];CODES=[f'KN{n:04}' for n in range(107,115)]
DIGEST='617e8c535fa5d00fdfce67c80df293e7faeddda451762da51e16016b29efe60a'
FIGURES={'q110-plot':'9487362688c1203316a558ad3a884cd7781c65b4e557a0b6b0272bc1f235bf04','q110-opt1':'cc2f8f6c4e8ac8803796cf718f4f3bb5f5775896e00798b8449d9a8741956c60','q110-opt2':'a270f8f8230ecbf34df2fd0ca641f6fc94e76f0a32cea0102ec6057b0be10f70','q110-opt3':'61a60d8d7b7f0aba452b89bc52ece5e40aff6c9dd42e1ee245e971420ee5172a','q110-opt4':'9d020d1a8d66940f9804d6481940073c0622eefdd370488081b3b0d93520ca81','q111-plot':'7299886acd67b4ccb8004edd7817839f041bc7ee2d7becdcf51daa3df7042889','q112-plot':'d33d9775998bf0e09cfbc599110be349f4a090fe56a175f579f6d2fe57843458','q113-plot':'6d0561ddf9082e990c2f9070a6382a317056605ea6057d88a315d208763be1cd','q115-plot':'c90f4bb9c0038736f8f32728c97d8a9da902526510c7ee61c23a4a05454302e2'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][109:117]==KEY and sec['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=529 and idx['chapterCounts']['Physics|'+STRAIGHT]>=124 and idx['chapterCounts']['Physics|'+PLANE]>=126
 audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());assert audit['source_sha256']==mf['source_sha256']==src['sha256']
 assert audit['source_question_pdf_pages']==[13] and audit['printed_key_pdf_page']==22 and audit['held_source_questions']=={}
 assert mf['bank_files']==list(BANKS.values()) and mf['chapter_bank_files']==BANKS and mf['new_questions']==8 and mf['new_ordered_choices']==32 and mf['held_questions']==[]
 qs=[]
 for ch,f in BANKS.items():
  assert idx['files'].count(f)==1;b=json.loads((D/f).read_text());assert b['chapter']==ch and b['exercise']=='ex1' and b['sourcePdf']==PDF and b['sourceId']=='allen-pdf-kinematics'
  qs.extend(b['questions'])
 qs.sort(key=lambda q:q['no']);rows=audit['questions'];assert [q['no'] for q in qs]==list(range(110,118)) and len(rows)==8
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES} and audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];a=KEY[n-110];ch=STRAIGHT if n<=114 else PLANE
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1] and r['publisher_code']==CODES[n-110]
  assert q['sourcePage']==r['pdf_page']==13 and q['c']==r['chapter']==ch and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(c.encode()) for c in q['o']]==r['ordered_choice_sha256']
  imgs=[mf['figure_files'][f'q{n}-plot']] if n in (110,111,112,113,115) else []
  opts=[[mf['figure_files'][f'q110-opt{i}']] for i in range(1,5)] if n==110 else [[],[],[],[]]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==opts
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.13: eight source-reviewed cards, two chapters, nine figures; production unverified')
if __name__=='__main__':main()
