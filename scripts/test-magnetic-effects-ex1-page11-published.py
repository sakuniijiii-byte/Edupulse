#!/usr/bin/env python3
"""Guard Magnetic Effects I p.11 eleven Magnetism and Matter cards, three holds, watch-glass figure."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page11-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page11-chapter-manifest.json'
BANKS={'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex1z02.json'}
FIG_SHA={'q98-watch-glass': '92ae66717a148a029032e0fb83c239871f9123a604d18a915a49bb6c763be708'}
PRINT_KEYS_95_TO_108=[2,4,2,2,4,2,1,2,1,3,2,3,2,3]
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert sec['text_layer_key_candidate'][94:108]==PRINT_KEYS_95_TO_108 and sec['candidate_key_cells']==124
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=404 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Magnetism and Matter',22)])
 assert review['transcription_digest']=='1f4dba439439a3203fce3cbe9195b63f6da848ba6550d4b493a1c38e44a3bea3'
 assert review['source_question_pdf_pages']==[11] and manifest['source_review_file']=='data/'+REVIEW
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[95,102,107] and set(review['held_source_questions'])=={'95','102','107'} and '1.04' in review['held_source_questions']['102']['reason']
 assert len(review['questions'])==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Magnetism and Matter':11}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(95,109))-{95,102,107} and len({q['id'] for q in byno.values()})==11
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==1
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-magnetism-and-matter-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes={n:f'MG{n+9:04}' for n in range(95,109)}
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-magnetism-and-matter-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==11 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==PRINT_KEYS_95_TO_108[n-95] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q98-watch-glass']] if n==98 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise I p.11: eleven Magnetism and Matter cards, Q95/Q102/Q107 held; production unverified')
if __name__=='__main__':main()
