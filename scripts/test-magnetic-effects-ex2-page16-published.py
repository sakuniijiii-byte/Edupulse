#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise II PDF p.16, split-loop geometry and four graph choices."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page16-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page16-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a03.json',
       'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b03.json'}
KEY=[1,1,1,2,2,4,3]
CODES={16:'MG0335',17:'MG0336',18:'MG0337',19:'MG0338',20:'MG0339',21:'MG0340',22:'MG0341'}
FIG_SHA={'q18-split-loop': '02b8639f191488d1d016e84b7e1ee4236e1c469c3c6c76549ff7309c7cc636ca', 'q22-graph-a': 'c108234a18b52b1f16a56c8a6bfccd92fc4c45ccb5494bd8afe0682503c70d43', 'q22-graph-b': '46220936dd437a28ca2f37f77cfb2b174823061e2d30d6387943c753c2450929', 'q22-graph-c': '84feec329760f8f1075f0f9d3c1e69812c63f4cd20f1e5ee6282c7fcf0e8569a', 'q22-graph-d': 'ea8caaa393431e53e51c51f4c2000c376d580bbda2a04448a01bdab8b3ac8914'}
DIGEST='5ecceaddd0776615c6a36b70ae8247a806776b69ea6e02849a07e45e4068764d'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert sec['text_layer_key_candidate'][15:22]==KEY and sec['candidate_key_cells']==44
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=412 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=81 and idx['chapterCounts']['Physics|Magnetism and Matter']>=39
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[16] and review['printed_key_pdf_page']==20
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[] and review['held_source_questions']=={} and len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':6,'Magnetism and Matter':1}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(16,23))
 assert len({q['id'] for q in byno.values()})==7 and len(manifest['figure_files'])==len(review['figure_sha256'])==5
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex2-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==16 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-16] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q18-split-loop']] if n==18 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==([[manifest['figure_files']['q22-graph-'+letter]] for letter in 'abcd'] if n==22 else [[],[],[],[]])
 print('PASS Magnetic Effects Exercise II p.16: seven cards, five source figures; production unverified')
if __name__=='__main__':main()
