#!/usr/bin/env python3
"""Pin reviewed Rotational Motion Exercise I PDF p.5: thirteen cards, one figure, two holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Rotational Motion - Exercise (1).pdf'
BANK='physics-rotational-motion-allen-pdf-rotational-ex1z04.json'
REVIEW='pdf-rotational-ex1-page5-source-review.json';MANIFEST='pdf-rotational-ex1-page5-chapter-manifest.json'
CH='Rotational Motion';KEY=[2,2,1,2,3,2,2,2,4,1,2,1,3,3,3]
CODES=[f'RT{n:04}' for n in range(38,53)]
EXPECTED_DIGEST='f6a1cc0512ff43547b58be5020c024051e2cb1118a0c97b6e1f4d85ab4148cab'
EXPECTED_FIGURES={'q38-wood-steel-pivots': 'ef0e2ce7f3e5d7d3927be3fea979a454bce4b0ad04514fba4a1314e7507afc87'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][37:52]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[5]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[48,50] and set(review['held_source_questions'])=={'48','50'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (48,50)]==[2,3]
 assert len(idx['files'])>=468 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=50
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-rotational-motion'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==13 and manifest['new_ordered_choices']==52
 assert [q['no'] for q in questions]==[n for n in range(38,53) if n not in (48,50)]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-38]
  assert q['id']==q['qKey']==r['id']==f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-rotational-motion' and q['sourcePage']==r['pdf_page']==5 and r['publisher_code']==CODES[n-38]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Rotational Motion I p.5: thirteen reviewed cards, one figure and two holds; production unverified')
if __name__=='__main__':main()
