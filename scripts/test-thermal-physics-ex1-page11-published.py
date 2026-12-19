#!/usr/bin/env python3
"""Guard Thermal Physics I p.11 graph choices, Wien stem figure and held Q94."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z09.json';REVIEW='pdf-thermal-physics-ex1-page11-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page11-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==11
 assert len(idx['files'])>=250 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=94
 assert audit['transcription_digest']=='8ea43a8ef1c48484705ec764d4733fa5cd99e0f14f8ce9919a881fd12dcead07'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'94'} and manifest['held_questions']==[94]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 codes={91:'HT0095',92:'HT0096',93:'HT0099',94:'HT0106',95:'HT0078',96:'HT0079',97:'HT0080',98:'HT0082',99:'HT0097',100:'HT0108',101:'HT0112',102:'HT0115'}
 assert audit['held_source_questions']['94']['printed_key']==g.PRINTED_KEYS[PDF][93]==4
 assert audit['held_source_questions']['94']['publisher_code']==codes[94] and '10 min' in audit['held_source_questions']['94']['reason']
 figs={'91.1':'4a700390bfc0a5f6a569e8d7f97c17647cfdc02209477a523cebf4ddf08a9f01',
 '91.2':'5a9417a46fc60a93cf8e7bce32033a0a92ec0e3d01140246040707f7344f55cf',
 '91.3':'952e8acafcf2174974b323cc0e0ee749906de3fed3c0bb07ce7758e4b594c4b4',
 '91.4':'1224120484445ccb4724b64df699580d06cc5fb7b6d2df2c779f96433457da7a',
 '95':'566b6f15939ed072e5f9928da64ade64ee248bd3d2dc553f872e56d1b322b473'}
 assert audit['figure_sha256']==figs and {q['no'] for q in bank['questions']}==set(range(91,103))-{94}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==11
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  stem=['pdf-figures/physics-thermal-properties-ex1-q095-diagram.png'] if n==95 else []
  opts=[['pdf-figures/physics-thermal-properties-ex1-q091-opt'+str(i)+'.png'] for i in range(1,5)] if n==91 else [[],[],[],[]]
  assert q['img']==r['stem_figures']==stem and q['optionImages']==r['ordered_option_figures']==opts
  for ref in q['img']+[x for group in opts for x in group]:
   key='95' if n==95 else '91.'+ref.rsplit('opt',1)[1].split('.',1)[0]
   assert sha((R/'images'/ref).read_bytes())==figs[key]
 print('PASS Thermal Physics I p.11: 11 cards, five graphics, Q94 exact-law dispute held; production unverified')
if __name__=='__main__':main()
