#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise III PDF p.25, five analytical cards and Q32/Q36/Q39 holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page25-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page25-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a05.json'}
KEY=[3,2,1,3,2,1,3,2]
CODES={32:'MG0263',33:'MG0267',34:'MG0269',35:'MG0270',36:'MG0273',37:'MG0274',38:'MG0275',39:'MG0276'}
FIG_SHA={}
DIGEST='60e6f81d6deece663151a1475cf9bf75214e4f67b4484ac83650021761f55c41'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert sec['text_layer_key_candidate'][31:39]==KEY and sec['candidate_key_cells']==61
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=424 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=135 and idx['chapterCounts']['Physics|Magnetism and Matter']>=52
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[25] and review['printed_key_pdf_page']==28
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[32,36,39] and set(review['held_source_questions'])=={'32','36','39'} and len(review['questions'])==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':5}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(32,40))-{32,36,39}
 assert len({q['id'] for q in byno.values()})==5 and len(manifest['figure_files'])==len(review['figure_sha256'])==0
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex3-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==25 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-32] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise III p.25: five analytical cards, Q32/Q36/Q39 held; production unverified')
if __name__=='__main__':main()
