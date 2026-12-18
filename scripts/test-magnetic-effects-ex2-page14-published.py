#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise II PDF p.14 and both diagram assignments."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page14-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page14-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a01.json',
       'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b01.json'}
KEY=[4,3,2,3,1,1,1]
CODES={1:'MG0176',2:'MG0180',3:'MG0181',4:'MG0182',5:'MG0183',6:'MG0192',7:'MG0193'}
FIG_SHA={'q3-bent-wire':'b6192ea82af2789fb81c2ce0a4fdb8bbdb24ce0a55f759d195fcc605592f44bb',
         'q6-square-loop':'7efd7d003dce386d3b94069095e7961ecc0c1250f2c79b5a5c7faf789c8cd9db'}
DIGEST='82da4adf6c3f77b4a0d4844e44d7f3060bb0745d38fc9f9c6e1fdfec48fc00a5'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==44
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=408 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=81 and idx['chapterCounts']['Physics|Magnetism and Matter']>=39
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[14] and review['printed_key_pdf_page']==20
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[] and review['held_source_questions']=={} and len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':6,'Magnetism and Matter':1}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(1,8))
 assert len({q['id'] for q in byno.values()})==7 and len(manifest['figure_files'])==len(review['figure_sha256'])==2
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex2-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==14 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q3-bent-wire']] if n==3 else [manifest['figure_files']['q6-square-loop']] if n==6 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise II p.14: seven cards, two source figures; production unverified')
if __name__=='__main__':main()
