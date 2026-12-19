#!/usr/bin/env python3
"""Guard Magnetic Effects I p.9 eleven cards and Q77 turn-count hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page9-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page9-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z08.json'}
FIG_SHA={}
PRINT_KEYS_70_TO_81=[2,4,3,1,2,3,2,1,3,1,2,1]
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert sec['text_layer_key_candidate'][69:81]==PRINT_KEYS_70_TO_81 and sec['candidate_key_cells']==124
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=402 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Moving Charges and Magnetism',75)])
 assert review['transcription_digest']=='aac0ce24828f3ea88bfa8a2c180fdb48ef909353c1917815a2fc6cc566eb418b'
 assert review['source_question_pdf_pages']==[9] and manifest['source_review_file']=='data/'+REVIEW
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[77] and set(review['held_source_questions'])=={'77'} and 'turn count' in review['held_source_questions']['77']['reason']
 assert len(review['questions'])==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':11}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(70,82))-{77} and len({q['id'] for q in byno.values()})==11
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==0
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(70,82),'MG0073 MG0074 MG0075 MG0076 MG0077 MG0078 MG0079 MG0080 MG0081 MG0082 MG0084 MG0085'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==9 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==PRINT_KEYS_70_TO_81[n-70] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise I p.9: eleven cards, Q77 held, no figures; production unverified')
if __name__=='__main__':main()
