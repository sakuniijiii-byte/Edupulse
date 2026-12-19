#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise III PDF p.23, eight analytical cards and eight ordered option figures."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page23-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page23-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a03.json'}
KEY=[4,2,2,4,2,1,1,1]
CODES={14:'MG0238',15:'MG0239',16:'MG0240',17:'MG0242',18:'MG0243',19:'MG0245',20:'MG0246',21:'MG0247'}
FIG_SHA={'q16-option-a': '7d7b2f6ee63b8fcb145635f4bcdf7a8976b6d4e7d2142cb8ad25b8d1d17c40a6', 'q16-option-b': '448d1dedcdf9a9bb2bd6a17087430eeb1ca867038ab5899674f0b6e7699e7b26', 'q16-option-c': 'a581671d20d6c59a0562c38646108bf94591f029c6f970c338fb639222e113c6', 'q16-option-d': '40b9f470781518401c02f2a6490838c9618ce9aae27356bd4f0a8496196731dc', 'q19-option-a': 'a444e3b40d9046d965bdd4adc001b2a38d7fb120bbe5f95824ff94500bf1edb9', 'q19-option-b': '5943009001f43644c77fe099f1dd927bba8fcd4cee3ddb00329c356cd0dacec6', 'q19-option-c': '350aede5c387dfa246cb2f2e58258754c9a9c63c0fceccb407e61446b7efd5a5', 'q19-option-d': '7b19dd9f2e6c53a5a52abf5d99d64ad0291d28f05f756ce9841feb6c80183ecd'}
DIGEST='3c9a87adc7e86ce155ede89293a73fa60cc92da4995a5c2435ecbbf1d321a194'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert sec['text_layer_key_candidate'][13:21]==KEY and sec['candidate_key_cells']==61
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=421 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=129 and idx['chapterCounts']['Physics|Magnetism and Matter']>=44
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[23] and review['printed_key_pdf_page']==28
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[] and review['held_source_questions']=={} and len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':8}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(14,22))
 assert len({q['id'] for q in byno.values()})==8 and len(manifest['figure_files'])==len(review['figure_sha256'])==8
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex3-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==23 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-14] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==([[manifest['figure_files'][f'q{n}-option-'+letter]] for letter in 'abcd'] if n in (16,19) else [[],[],[],[]])
 print('PASS Magnetic Effects Exercise III p.23: eight analytical cards, eight ordered option figures; production unverified')
if __name__=='__main__':main()
