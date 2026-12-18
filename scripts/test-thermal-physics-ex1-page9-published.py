#!/usr/bin/env python3
"""Guard Thermal Physics I p.9 printed radiation keys and hold of Q70."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z07.json';REVIEW='pdf-thermal-physics-ex1-page9-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page9-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==11
 assert len(idx['files'])>=248 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=73
 assert audit['transcription_digest']=='950f05174234ed683e416c94a92aa9d32561902677e69964afdc76bd5edccf3e'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'70'} and manifest['held_questions']==[70]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 codes={69:'HT0098',70:'HT0100',71:'HT0105',72:'HT0068',73:'HT0069',74:'HT0070',75:'HT0072',76:'HT0073',77:'HT0076',78:'HT0085',79:'HT0087',80:'HT0090'}
 assert audit['held_source_questions']['70']['printed_key']==g.PRINTED_KEYS[PDF][69]==2
 assert audit['held_source_questions']['70']['publisher_code']==codes[70] and 'skin color' in audit['held_source_questions']['70']['reason']
 assert {q['no'] for q in bank['questions']}==set(range(69,81))-{70}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==9
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]] and q['img']==r['stem_figures']==[]
 print('PASS Thermal Physics I p.9: 11 radiation cards, Stefan math, Q70 held; production unverified')
if __name__=='__main__':main()
