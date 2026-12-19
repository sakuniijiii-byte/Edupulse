#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise III PDF p.28, final three cards, two diagrams and complete grid."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page28-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page28-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a08.json',
       'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex3b04.json'}
FULL_KEY=[3,2,3,2,2,3,4,3,1,2,2,2,1,4,2,
          2,4,2,1,1,1,4,3,3,2,2,1,2,2,1,
          3,3,2,1,3,2,1,3,2,2,3,2,4,3,2,
          2,4,3,1,2,4,4,2,1,4,2,3,2,1,1,3]
KEY=FULL_KEY[58:61]
CODES={59:'MG0161',60:'MG0171',61:'MG0173'}
FIG_SHA={'q59-wire-loop': '3442d422021926054bd275c373bd234a030212e04e4b03cf052e7baae3c45354', 'q61-bent-magnet': 'd59f4b74dfad4bbd6998daa367510aea0894b0390bd04eb32c928f050dfb41c4'}
DIGEST='58e9422421a11db58639b4ae583f32efb079dea2e60e53275173981fae01d834'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert sec['text_layer_key_candidate']==FULL_KEY and sec['text_layer_key_candidate'][58:61]==KEY and sec['candidate_key_cells']==61
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=430 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=147 and idx['chapterCounts']['Physics|Magnetism and Matter']>=61
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[28] and review['printed_key_pdf_page']==28
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[] and review['held_source_questions']=={} and len(review['questions'])==manifest['new_questions']==3 and manifest['new_ordered_choices']==12
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':2,'Magnetism and Matter':1}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(59,62))
 assert len({q['id'] for q in byno.values()})==3 and len(manifest['figure_files'])==len(review['figure_sha256'])==2
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-{"magnetism-and-matter" if name.startswith("q61") else "moving-charges-and-magnetism"}-ex3-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex3-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==28 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-59] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q59-wire-loop']] if n==59 else [manifest['figure_files']['q61-bent-magnet']] if n==61 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise III p.28: three final cards, full grid and two source diagrams; production unverified')
if __name__=='__main__':main()
