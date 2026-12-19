#!/usr/bin/env python3
"""Guard Thermal Physics Exercise I p.8 thermal radiation, codes, and held Q68."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z06.json';REVIEW='pdf-thermal-physics-ex1-page8-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page8-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==10
 assert len(idx['files'])>=247 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=62
 assert audit['transcription_digest']=='a64448b2a546a02915474251a4c09d57073029bc7b3920b3b42a2916c64ebde4'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'68'} and manifest['held_questions']==[68]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 codes={58:'HT0065',59:'HT0066',60:'HT0067',61:'HT0101',62:'HT0088',63:'HT0110',64:'HT0116',65:'HT0121',66:'HT0109',67:'HT0081',68:'HT0083'}
 assert audit['held_source_questions']['68']['printed_key']==g.PRINTED_KEYS[PDF][67]==3
 assert audit['held_source_questions']['68']['publisher_code']==codes[68] and 'only' in audit['held_source_questions']['68']['reason']
 assert {q['no'] for q in bank['questions']}==set(range(58,69))-{68}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==8
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]] and q['img']==r['stem_figures']==[]
 print('PASS Thermal Physics I p.8: ten radiation cards, 40 choices, Q68 held; production unverified')
if __name__=='__main__':main()
