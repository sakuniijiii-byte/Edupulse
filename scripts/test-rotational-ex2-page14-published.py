#!/usr/bin/env python3
"""Pin reviewed Rotational Motion Exercise II PDF p.14: seven cards, no figures, two holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Rotational Motion - Exercise (1).pdf'
BANK='physics-rotational-motion-allen-pdf-rotational-ex2z03.json'
REVIEW='pdf-rotational-ex2-page14-source-review.json';MANIFEST='pdf-rotational-ex2-page14-chapter-manifest.json'
CH='Rotational Motion';KEY=[4,1,4,2,4,1,1,4,4]
CODES=['RT0143','RT0145','RT0146','RT0147','RT0148','RT0177','RT0178','RT0179','RT0180']
EXPECTED_DIGEST='3ae76a055a470cc831fc6ec72b095d307ba7391d35cbf436108fa7f304ef74a4'
EXPECTED_FIGURES={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][16:25]==KEY and sec['candidate_key_cells']==36 and sec['printed_key_pdf_page']==16
 assert review['printed_key_pdf_page']==16 and review['source_question_pdf_pages']==[14]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[17,20] and set(review['held_source_questions'])=={'17','20'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (17,20)]==[4,2]
 assert len(idx['files'])>=479 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=127
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-rotational-motion'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[18,19,21,22,23,24,25]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-rotational-motion-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-17]
  assert q['id']==q['qKey']==r['id']==f'physics-rotational-motion-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-rotational-motion' and q['sourcePage']==r['pdf_page']==14 and r['publisher_code']==CODES[n-17]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==0
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Rotational Motion II p.14: seven reviewed cards and two holds; production unverified')
if __name__=='__main__':main()
