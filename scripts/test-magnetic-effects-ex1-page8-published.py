#!/usr/bin/env python3
"""Guard Magnetic Effects I p.8 eight cards, four diagrams and Q64/Q68 holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page8-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page8-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z07.json'}
FIG_SHA={'q60-crossed-wires': 'adce90c8134690f440c2bc378688d4161057392de59bb8590171807c91673994', 'q61-bent-wire': 'ae3181139217c24cf61c35097688181ccb35265123d40154123b937f57e29d40', 'q63-three-wires': 'a2e68170c96106b7869935671f55cf340869d87487e66fd5a673a5fc774daa9b', 'q67-wire-loop': '858878098c13130b91f839900208ac2fd499c0d01fdd0bfec92bb4f4a70a6b84'}
PRINT_KEYS_60_TO_69=[4,1,1,1,1,3,1,2,1,1]
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert sec['text_layer_key_candidate'][59:69]==PRINT_KEYS_60_TO_69 and sec['candidate_key_cells']==124
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=401 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Moving Charges and Magnetism',64)])
 assert review['transcription_digest']=='d6d2b09e1879ab44f55eab8801e9c7f9acadbc7c27ba1e7152fbbfdb27e1bb1e'
 assert review['source_question_pdf_pages']==[8] and manifest['source_review_file']=='data/'+REVIEW
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[64,68] and set(review['held_source_questions'])=={'64','68'} and 'N/m' in review['held_source_questions']['64']['reason'] and 'parallel' in review['held_source_questions']['68']['reason']
 assert len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':8}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(60,70))-{64,68} and len({q['id'] for q in byno.values()})==8
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==4
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(60,70),'MG0061 MG0062 MG0063 MG0065 MG0066 MG0067 MG0069 MG0070 MG0071 MG0072'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==8 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==PRINT_KEYS_60_TO_69[n-60] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{60:'q60-crossed-wires',61:'q61-bent-wire',63:'q63-three-wires',67:'q67-wire-loop'}[n]]] if n in (60,61,63,67) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise I p.8: eight cards, Q64/Q68 held, four figures; production unverified')
if __name__=='__main__':main()
