#!/usr/bin/env python3
"""Guard Magnetic Effects I p.10 eleven Magnetism and Matter cards, Q92/Q93 holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page10-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page10-chapter-manifest.json'
BANKS={'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex1z01.json'}
FIG_SHA={}
PRINT_KEYS_82_TO_94=[2,4,1,4,1,4,4,2,2,2,2,2,1]
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert sec['text_layer_key_candidate'][81:94]==PRINT_KEYS_82_TO_94 and sec['candidate_key_cells']==124
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=403 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Magnetism and Matter',11)])
 assert review['transcription_digest']=='1f71091c06b635ed27cab066e7d6144fc69c80032d65fe4cceca43aa3c053997'
 assert review['source_question_pdf_pages']==[10] and manifest['source_review_file']=='data/'+REVIEW
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[92,93] and set(review['held_source_questions'])=={'92','93'} and 'atomic' in review['held_source_questions']['92']['reason'] and 'overlap' in review['held_source_questions']['93']['reason']
 assert len(review['questions'])==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Magnetism and Matter':11}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(82,95))-{92,93} and len({q['id'] for q in byno.values()})==11
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==0
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-magnetism-and-matter-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(82,95),'MG0086 MG0087 MG0093 MG0094 MG0095 MG0096 MG0097 MG0098 MG0099 MG0100 MG0101 MG0102 MG0103'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-magnetism-and-matter-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==10 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==PRINT_KEYS_82_TO_94[n-82] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise I p.10: eleven Magnetism and Matter cards, Q92/Q93 held; production unverified')
if __name__=='__main__':main()
