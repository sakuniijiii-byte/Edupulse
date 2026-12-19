#!/usr/bin/env python3
"""Guard PDF p.12 split chapters, nine original graph crops and held Q111."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
THERM='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z10.json';KINETIC='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z01.json'
REVIEW='pdf-thermal-physics-ex1-page12-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page12-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 banks={f:json.loads((D/f).read_text()) for f in (THERM,KINETIC)};audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert [len(banks[f]['questions']) for f in (THERM,KINETIC)]==[4,6] and len(audit['questions'])==manifest['new_questions']==10
 assert len(idx['files'])>=252 and all(idx['files'].count(f)==1 for f in banks)
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=98 and idx['chapterCounts']['Physics|Kinetic Theory of Gases']>=6
 assert manifest['chapter_counts']=={'Physics|Thermal Properties of Matter':4,'Physics|Kinetic Theory of Gases':6}
 assert audit['transcription_digest_by_bank']=={THERM:'600ddb09bb474da2ca31b399714549f438ae836163c39442df7cf1f11761b251',
 KINETIC:'88ce1d313ca0bf0d73fa3f7741edbc5e1c2ad33ce413771b438e4f61ef6e3f2f'}
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[THERM,KINETIC]
 assert set(audit['held_source_questions'])=={'111'} and manifest['held_questions']==[111]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 codes={103:'HT0104',104:'HT0102',105:'HT0093',106:'HT0092',107:'HT0122',108:'HT0123',109:'HT0125',110:'HT0126',111:'HT0128',112:'HT0129',113:'HT0132'}
 assert audit['held_source_questions']['111']['printed_key']==g.PRINTED_KEYS[PDF][110]==3
 assert audit['held_source_questions']['111']['publisher_code']==codes[111] and 'temperature is not specified' in audit['held_source_questions']['111']['reason']
 figs={'104.1':'4e0a3fae5912c783d9314bbe239d33f65b2c4f5b6373f750c4d012cf6467c5e0',
'104.2':'0a5106c5cc03005ec7ee5a5d7a2821b271f074d9f68a65854962d213af4b2a04',
'104.3':'9100b767383a47f6b4cc3b1617f85963a2b56d337805c2d13784acf665f756b0',
'104.4':'86efecbb09d611e9a928c40d04e490d8bbbfdb994db797fa2913710acce840d9',
'113':'7645b69c1172be7b4f82fc00e5cfe18bd7eed5cbad83bf1ea87e14eb67cde7b4',
'113.1':'21bae5b28251137381548b1821cd2cfd3a5844d9bc4144f732e76c19cd9097c2',
'113.2':'696321546828c4d398cdfe7c3ec3f277ae8d87e5acb72ceff002eef9f27f02e7',
'113.3':'0f454b534539d45c285b555584dfd1b537b3d11a761f10248d91d1c586778ed7',
'113.4':'8b43fb6bc59d5f56d0d688b3c9dbdd8adcca65fd06ad42dbe2bcc12c0d17bc4a'}
 assert audit['figure_sha256']==figs
 records={r['printed_number']:r for r in audit['questions']};assert set(records)==set(range(103,114))-{111}
 for bankfile,bank in banks.items():
  assert sha(json.dumps(bank['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest_by_bank'][bankfile]
  chapter='Thermal Properties of Matter' if bankfile==THERM else 'Kinetic Theory of Gases'
  assert bank['chapter']==chapter and {q['no'] for q in bank['questions']}==(set(range(103,107)) if bankfile==THERM else set(range(107,114))-{111})
  for q in bank['questions']:
   n=q['no'];r=records[n];assert q['sourcePage']==r['pdf_page']==12 and q['c']==r['chapter']==chapter and r['bank_file']==bankfile
   assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1] and r['publisher_code']==codes[n]
   assert r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
   assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
   assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
   stem=['pdf-figures/physics-kinetic-theory-ex1-q113-diagram.png'] if n==113 else []
   prefix='physics-thermal-properties' if n==104 else 'physics-kinetic-theory'
   opts=[['pdf-figures/'+prefix+f'-ex1-q{n}-opt{i}.png'] for i in range(1,5)] if n in (104,113) else [[],[],[],[]]
   assert q['img']==r['stem_figures']==stem and q['optionImages']==r['ordered_option_figures']==opts
   for ref in q['img']+[x for group in opts for x in group]:
    key='113' if ref.endswith('-diagram.png') else f'{n}.'+ref.rsplit('opt',1)[1].split('.',1)[0]
    assert sha((R/'images'/ref).read_bytes())==figs[key]
 print('PASS Thermal Physics I p.12: four Thermal Properties, six Kinetic Theory, nine figures, Q111 held; production unverified')
if __name__=='__main__':main()
