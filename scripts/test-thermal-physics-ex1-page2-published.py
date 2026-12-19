#!/usr/bin/env python3
"""Lock thermal temperature/expansion p.2 keys, figures and chapter routing."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z01.json';REVIEW='pdf-thermal-physics-ex1-page2-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page2-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==8
 assert len(idx['files'])>=242 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=8
 assert idx['chapterCounts']['Physics|Thermodynamics']>=6  # printed Thermodynamics section begins at Q185
 assert idx['chapterCounts']['Physics|Kinetic Theory of Gases']>=6  # Q107 onward is a separate gas-laws chapter
 assert audit['transcription_digest']=='f6dc1e76ab33d21ff193261130c8563cb11d151fe1b52c558956c28105e2e43d'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 figures={3:'76c5f2eb2e4b01519f1e433a6c79e0f020d587ca7faeb51b5eb170e60c510b21',
          4:'2328c80a233ee83b3fb5e6106bde2f1d674441ac7cd05554470c2bfc2296646a',
          8:'1a16f148ddf39917be4925663ef256e7f9735d9cc7ea993c485ba4b03974068f'}
 assert audit['figure_sha256']=={str(n):digest for n,digest in figures.items()}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==2
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==('HT0293' if n==6 else f'HT{n:04}')
  assert r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  assert q['optionImages']==[[],[],[],[]] and q['img']==r['stem_figures']==([f'pdf-figures/physics-thermal-properties-ex1-q{n:03}-diagram.png'] if n in figures else [])
  for ref in q['img']:assert sha((R/'images'/ref).read_bytes())==figures[n]
 print('PASS Thermal Physics I p.2: eight cards, 32 alternatives, three diagrams, printed HT0293 and correct chapter; production unverified')
if __name__=='__main__':main()
