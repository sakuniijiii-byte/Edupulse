#!/usr/bin/env python3
"""Guard PDF p.3 canonical Thermal questions and the Q14 disputed key."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z02.json';REVIEW='pdf-thermal-physics-ex1-page3-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page3-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==9
 assert len(idx['files'])>=243 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=17
 assert audit['transcription_digest']=='5322381bd1704fb66196f00f3971a80b92af7967b26d6a5d70b965cc5ffda137'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'14'} and manifest['held_questions']==[14]
 assert '10⁻³' in audit['held_source_questions']['14']['reason'] and 'printed key' in audit['held_source_questions']['14']['reason']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert g.PRINTED_KEYS[PDF][13]==audit['held_source_questions']['14']['printed_key']==3
 codes={9:'HT0009',10:'HT0011',11:'HT0012',12:'HT0014',13:'HT0015',15:'HT0017',16:'HT0018',17:'HT0019',18:'HT0020'}
 figs={9:'618f836ac8186bce9d5e45602b77cd128ed4638deaa4674953f692e4da69301f',
       12:'bb0c667097fdae48c531bd85158b9b049b21016129dc99cd0cff6bb2d3e096db'}
 assert audit['figure_sha256']=={str(n):v for n,v in figs.items()}
 assert {q['no'] for q in bank['questions']}==set(range(9,19))-{14}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==3
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  assert q['optionImages']==[[],[],[],[]] and q['img']==r['stem_figures']==([f'pdf-figures/physics-thermal-properties-ex1-q{n:03}-diagram.png'] if n in figs else [])
  for ref in q['img']:assert sha((R/'images'/ref).read_bytes())==figs[n]
 print('PASS Thermal Physics I p.3: nine cards, two figures, Q14 held, nonconsecutive publisher codes; production unverified')
if __name__=='__main__':main()
