#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise III PDF p.27, nine analytical cards and loop-force diagram."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page27-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page27-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a07.json',
       'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex3b03.json'}
KEY=[2,4,4,2,1,4,2,3,2]
CODES={50:'MG0288',51:'MG0290',52:'MG0138',53:'MG0139',54:'MG0143',55:'MG0144',56:'MG0145',57:'MG0146',58:'MG0149'}
FIG_SHA={'q55-loop-forces': 'e81948d4de70842c74c41e23751d5b8bfb8b7e48b134ae77a8dde8e0684e3831'}
DIGEST='ab3ac77ab9a8fa1456741e4566a94da931a01d10c8d4bf306139455022e28c0d'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert sec['text_layer_key_candidate'][49:58]==KEY and sec['candidate_key_cells']==61
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=428 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=145 and idx['chapterCounts']['Physics|Magnetism and Matter']>=60
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[27] and review['printed_key_pdf_page']==28
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[] and review['held_source_questions']=={} and len(review['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':8,'Magnetism and Matter':1}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(50,59))
 assert len({q['id'] for q in byno.values()})==9 and len(manifest['figure_files'])==len(review['figure_sha256'])==1
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex3-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==27 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-50] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q55-loop-forces']] if n==55 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise III p.27: nine analytical cards, one force diagram; production unverified')
if __name__=='__main__':main()
