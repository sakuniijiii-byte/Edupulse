#!/usr/bin/env python3
"""Pin reviewed Rotational Motion Exercise II PDF p.15: seven cards, two figures, one hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Rotational Motion - Exercise (1).pdf'
BANK='physics-rotational-motion-allen-pdf-rotational-ex2z04.json'
REVIEW='pdf-rotational-ex2-page15-source-review.json';MANIFEST='pdf-rotational-ex2-page15-chapter-manifest.json'
CH='Rotational Motion';KEY=[4,1,3,1,1,1,3,3]
CODES=[f'RT{n:04}' for n in range(181,189)]
EXPECTED_DIGEST='7ce83abee265884fa5a6a40bd6a96f336812100575cdced44b677a40901b513f'
EXPECTED_FIGURES={'q26-rod-wedge-masses': '72fef8c8eb6b7bf889b7d010abdb262d3098dd20deed0b10eda7bc83a8b0316f', 'q29-square-frame-diagonal': 'aa47ed7885dee31465f15da8343941c7c7c9b98681439aded9aaea148c81f3b4'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][25:33]==KEY and sec['candidate_key_cells']==36 and sec['printed_key_pdf_page']==16
 assert review['printed_key_pdf_page']==16 and review['source_question_pdf_pages']==[15]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[32] and set(review['held_source_questions'])=={'32'} and review['held_source_questions']['32']['printed_key']==3
 assert len(idx['files'])>=480 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=134
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-rotational-motion'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[26,27,28,29,30,31,33]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-rotational-motion-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-26]
  assert q['id']==q['qKey']==r['id']==f'physics-rotational-motion-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-rotational-motion' and q['sourcePage']==r['pdf_page']==15 and r['publisher_code']==CODES[n-26]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==2
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Rotational Motion II p.15: seven reviewed cards, two figures and one hold; production unverified')
if __name__=='__main__':main()
