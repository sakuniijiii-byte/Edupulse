#!/usr/bin/env python3
"""Pin reviewed Rotational Motion Exercise I PDF p.11: five cards, no figures, one hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Rotational Motion - Exercise (1).pdf'
BANK='physics-rotational-motion-allen-pdf-rotational-ex1z10.json'
REVIEW='pdf-rotational-ex1-page11-source-review.json';MANIFEST='pdf-rotational-ex1-page11-chapter-manifest.json'
CH='Rotational Motion';KEY=[3,1,2,3,1,2]
CODES=[f'RT{n:04}' for n in range(105,111)]
EXPECTED_DIGEST='d6ab5b9dac7518de4fcd3b19101cf6a10eeb4d58a56f5c164088d6dc4f781a1b'
EXPECTED_FIGURES={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][106:112]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[11]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[108] and set(review['held_source_questions'])=={'108'} and review['held_source_questions']['108']['printed_key']==1
 assert len(idx['files'])>=474 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=98
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-rotational-motion'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 assert [q['no'] for q in questions]==[107,109,110,111,112]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-107]
  assert q['id']==q['qKey']==r['id']==f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-rotational-motion' and q['sourcePage']==r['pdf_page']==11 and r['publisher_code']==CODES[n-107]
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
 print('PASS Rotational Motion I p.11: five reviewed cards and one hold; production unverified')
if __name__=='__main__':main()
