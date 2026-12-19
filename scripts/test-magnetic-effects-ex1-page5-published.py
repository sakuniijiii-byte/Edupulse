#!/usr/bin/env python3
"""Guard Magnetic Effects I p.5 eleven printed-key cards and cathode-ray diagram."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page5-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page5-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z04.json'}
FIG_SHA={'q35-cathode-rays': '830eaee0b6fde606438eb6389b19635cb83a59d3da17b0ed825580682b2dcd7d'}
PRINT_KEYS_28_TO_38=[4,3,4,3,2,2,2,4,3,4,3]
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert sec['text_layer_key_candidate'][27:38]==PRINT_KEYS_28_TO_38 and sec['candidate_key_cells']==124
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=398 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Moving Charges and Magnetism',37)])
 assert review['transcription_digest']=='3f6d0e44978cebfe6e24fe66ac4c5a1d2adde46a7baa6e596b7da266149fdd18'
 assert review['source_question_pdf_pages']==[5] and manifest['source_review_file']=='data/'+REVIEW
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':11}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(28,39)) and len({q['id'] for q in byno.values()})==11
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==1
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes={n:f'MG{n:04}' for n in range(28,39)}
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==5 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==PRINT_KEYS_28_TO_38[n-28] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q35-cathode-rays']] if n==35 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise I p.5: eleven cards, one figure; production unverified')
if __name__=='__main__':main()
