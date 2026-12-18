#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise III PDF p.22, six analytical cards, eight figures and Q12 hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page22-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page22-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a02.json'}
KEY=[4,3,1,2,2,2,1]
CODES={n:f'MG{n+224:04}' for n in range(7,14)}
FIG_SHA={'q7-diamond-circuits': '9e28021b8c97c20731ac5b76c097924a6cc1f6612b8a7ce8fe262c6a78feedfd', 'q8-perpendicular-wires': '483fd4c42daaee1d7638bcc578679ef09936724e29e08f3692dac8aeed0eedc1', 'q9-rotated-ring': 'c9722e862735186d13b2955e56298a7779abc16d9bc8ece13a1dfb1135c7a8c5', 'q10-graph-a': '1b84a3c732c95c9030ccb92f823fd8ee5efc4eb0711a0cba6ccdc62759eca7f9', 'q10-graph-b': 'd35048b5053abc5a18ecaadaac61cfc7ed937642af370afbd53facacd58074fa', 'q10-graph-c': '29f72269c1764761fb38e7881e0874d47d69be1f06f02659eed6d66a1ab84a28', 'q10-graph-d': 'f18d73e00658e53791348e427b6ea821083b86ef2b5b114a91b04fa00d8d4fdd', 'q13-tracks': 'cc3ff472abfabea6ee8ceb21f9c2d1dbac5a315dac4c6feda401dd7afeab25e6'}
DIGEST='f796dfff359d85c613c583cdd7f87ed601747448ce59205f220a73a86cc2bd82'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert sec['text_layer_key_candidate'][6:13]==KEY and sec['candidate_key_cells']==61
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=420 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=121 and idx['chapterCounts']['Physics|Magnetism and Matter']>=44
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[22] and review['printed_key_pdf_page']==28
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[12] and set(review['held_source_questions'])=={'12'} and len(review['questions'])==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':6}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(7,14))-{12}
 assert len({q['id'] for q in byno.values()})==6 and len(manifest['figure_files'])==len(review['figure_sha256'])==8
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex3-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==22 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-7] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{7:'q7-diamond-circuits',8:'q8-perpendicular-wires',9:'q9-rotated-ring',13:'q13-tracks'}[n]]] if n in (7,8,9,13) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==([[manifest['figure_files']['q10-graph-'+letter]] for letter in 'abcd'] if n==10 else [[],[],[],[]])
 print('PASS Magnetic Effects Exercise III p.22: six analytical cards, Q12 held, eight source figures; production unverified')
if __name__=='__main__':main()
