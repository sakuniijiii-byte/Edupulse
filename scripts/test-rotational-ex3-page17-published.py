#!/usr/bin/env python3
"""Pin reviewed Rotational Motion Exercise III PDF p.17: seven cards, four figures, no holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Rotational Motion - Exercise (1).pdf'
BANK='physics-rotational-motion-allen-pdf-rotational-ex3z01.json'
REVIEW='pdf-rotational-ex3-page17-source-review.json';MANIFEST='pdf-rotational-ex3-page17-chapter-manifest.json'
CH='Rotational Motion';KEY=[1,3,2,1,3,2,2]
CODES=[f'RT{n:04}' for n in range(151,158)]
EXPECTED_DIGEST='1301b13a1c4c2f9bdd9ae1b3b03a570a012867a7ea8bcf90437179aaae82f017'
EXPECTED_FIGURES={'q03-two-wire-block': '7b7698067b3db0956e46dd4e9db0af60927dccbf3cdefdc4ed14860d9b1e4dd9', 'q04-square-axes': '00a31609f4e313a96d20fd612d319882d9c68b77aa3619bd8d324e20eed232d2', 'q05-force-triangle': 'b2a657ac7f93b9e9b2a54b4556256c7204545473487a0b23c793d5cae9399a11', 'q07-rolling-disc-ramp': '0df8d53207566b170609a0bb7c966892f22e86e751b6e1e3605bd0d2007b12e8'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==9 and sec['printed_key_pdf_page']==18
 assert review['printed_key_pdf_page']==18 and review['source_question_pdf_pages']==[17]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=475 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=105
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3' and bank['sourceId']=='allen-pdf-rotational-motion'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==list(range(1,8))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-rotational-motion-ex3-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1]
  assert q['id']==q['qKey']==r['id']==f'physics-rotational-motion-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-rotational-motion' and q['sourcePage']==r['pdf_page']==17 and r['publisher_code']==CODES[n-1]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==4
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Rotational Motion III p.17: seven reviewed cards and four figures; production unverified')
if __name__=='__main__':main()
