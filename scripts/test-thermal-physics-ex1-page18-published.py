#!/usr/bin/env python3
"""Guard printed p.18 Q178–190, context shared by Q180–181 and chapter split at Q185."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
KTG='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z07.json'
THERMO='physics-thermodynamics-allen-pdf-thermal-ex1z01.json'
REVIEW='pdf-thermal-physics-ex1-page18-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page18-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 ktg=json.loads((D/KTG).read_text());thermo=json.loads((D/THERMO).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(ktg['questions'])==7 and len(thermo['questions'])==6 and len(audit['questions'])==manifest['new_questions']==13
 assert len(idx['files'])>=259 and idx['files'].count(KTG)==idx['files'].count(THERMO)==1
 assert idx['chapterCounts']['Physics|Kinetic Theory of Gases']>=68 and idx['chapterCounts']['Physics|Thermodynamics']>=6
 assert audit['transcription_digest']=='f1a9225ff9afc104caad322192c629af9861a1073bc49f07528681aeb20d8176'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[KTG,THERMO]
 assert audit['held_source_questions']=={} and manifest['held_questions']==[] and audit['figure_sha256']=={}
 assert manifest['chapters']=={'Physics|Kinetic Theory of Gases':7,'Physics|Thermodynamics':6}
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert len(g.PRINTED_KEYS[PDF])==245
 codes={178:'HT0194',179:'HT0182',180:'HT0187',181:'HT0188',182:'HT0207',183:'HT0212',184:'HT0303',185:'HT0213',186:'HT0214',187:'HT0215',188:'HT0220',189:'HT0227',190:'HT0228'}
 assert {q['no'] for q in ktg['questions']}==set(range(178,185))
 assert {q['no'] for q in thermo['questions']}==set(range(185,191))
 assert 'Five moles of helium' in ktg['questions'][2]['q'] and 'Five moles of helium' in ktg['questions'][3]['q']
 assert len({q['id'] for q in ktg['questions']+thermo['questions']})==13
 groups={ktg['chapter']:ktg['questions'],thermo['chapter']:thermo['questions']}
 assert sha(json.dumps(groups,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
 for q,r in zip(ktg['questions']+thermo['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==18
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']==('Kinetic Theory of Gases' if n<=184 else 'Thermodynamics')
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal I p.18: seven KTG, six Thermodynamics, shared stem, keys and codes; production unverified')
if __name__=='__main__':main()
