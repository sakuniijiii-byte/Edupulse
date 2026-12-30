#!/usr/bin/env python3
"""Fail closed on the six-page EMW attachment: 41 cards, seven numbered holds, three source tables."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EECTROMAGNETICS WAVES (EMW).pdf'
SOURCE_SHA='802ce12eaeb596335a52dda1afc2d64ca02c22f5e0ca2a814d3a6195960784db'
KEYS={'ex1':[3,2,2,1,3,2,4,1,2,3,2,4,1,2,3,3,3,4,1,3],
      'ex2':[4,4,3,1,1,3,2,2,1,4,3,1,2,1,4,3,3,2,1,2,3,3,4,2],
      'ex3':[2,2,1,4]}
DIGESTS={'ex1':'7bc5af418742473f87b6b34a025d861f9dcb3b6e1c623bb00f4809edd5852a25',
         'ex2':'cc665b495521bd7a2474624847e5ad3e09ab3b8fa3233d207a3ace6360912402',
         'ex3':'162985bfd8f5ef882a840218defb2586e6666711c3c2311c22c6106d2bfbe890'}
FIGURES={'ex2-q022-table':'ceefc7abfc7dfd01d7f15e02fa8fe22fec830448ede7e45bfeec36fbbe516ac8',
         'ex3-q002-table':'86fcb49e9af73e50fbf21271b2d98147efba612861964174c5b0148bc51361b7',
         'ex3-q004-table':'bb06186c3a1458eac462fa5674dbeefae19c343e7f6fe8e3933bd9bbf039247c'}
HELD={'ex1-q10','ex1-q13','ex1-q15','ex1-q20','ex2-q07','ex2-q08','ex2-q11'}
def sha(data):return hashlib.sha256(data).hexdigest()
def main():
 review=json.loads((D/'pdf-electromagnetic-waves-emw-source-review.json').read_text())
 mf=json.loads((D/'pdf-emw-chapter-manifest.json').read_text())
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert review['source_pdf']==mf['source_pdf']==PDF
 assert review['source_sha256']==mf['source_sha256']==SOURCE_SHA
 assert review['source_pdf_pages']==6 and review['printed_key_pdf_pages']=={'ex1':2,'ex2':5,'ex3':6}
 assert review['printed_key_grids']==KEYS and review['production_verified'] is mf['production_verified'] is False
 assert mf['chapter']=='Electromagnetic Waves' and (mf['new_questions'],mf['new_ordered_choices'])==(41,164)
 assert set(mf['held_questions'])==set(review['held_source_questions'])==HELD
 assert idx['chapterCounts']['Physics|Electromagnetic Waves']==944
 assert len(idx['files'])>=546 and len(set(mf['bank_files']))==3
 assert mf['figure_files']=={k:'pdf-figures/physics-electromagnetic-waves-'+k+'.png' for k in FIGURES}
 assert review['figure_sha256']=={Path(path).name:FIGURES[k] for k,path in mf['figure_files'].items()}
 for k,path in mf['figure_files'].items():
  assert sha((R/'images'/path).read_bytes())==FIGURES[k],k
 rows={(r['exercise'],r['printed_number']):r for r in review['questions']}
 assert len(rows)==len(review['questions'])==41
 published=set()
 for ex in ('ex1','ex2','ex3'):
  filename=f'physics-electromagnetic-waves-allen-digital-emw-{ex}.json'
  assert filename in mf['bank_files'] and idx['files'].count(filename)==1
  bank=json.loads((D/filename).read_text());qs=bank['questions']
  assert (bank['chapter'],bank['subject'],bank['exercise'],bank['sourcePdf'],bank['sourceId'])==(
   'Electromagnetic Waves','Physics',ex,PDF,'allen-digital-pdf-emw')
  assert sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGESTS[ex]==review['bank_transcription_sha256'][filename]
  assert len(qs)=={'ex1':16,'ex2':21,'ex3':4}[ex]
  assert [q['no'] for q in qs]==sorted(q['no'] for q in qs)
  for q in qs:
   n=q['no'];key=KEYS[ex][n-1];r=rows[ex,n];published.add((ex,n))
   page=1 if ex=='ex1' and n<=16 else 2 if ex=='ex1' else 3 if ex=='ex2' and n<=9 else 4 if ex=='ex2' and n<=20 else 5 if ex=='ex2' else 6
   assert q['id']==q['qKey']==r['id']==f'physics-emw-pdf-{ex}-q{n:03}'
   assert q['sourcePage']==r['pdf_page']==page and q['a']==r['printed_key']==key
   assert q['c']==bank['chapter'] and q['source']==bank['sourceId'] and q['section']==ex and q['sourcePdf']==PDF
   assert q['lockOrder'] is True and q['pdfReviewComplete'] is False and q['acceptedCorrect']==[key-1]
   assert len(q['o'])==len(q['optionImages'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
   assert sha(q['q'].encode())==r['stem_sha256']
   assert [sha(o.encode()) for o in q['o']]==r['ordered_choices_sha256']
   expected_fig=([mf['figure_files'][f'{ex}-q{n:03}-table']] if f'{ex}-q{n:03}-table' in FIGURES else [])
   assert q['img']==r['source_table_figure']==expected_fig
   assert f'Exercise {ex[-1]} · Q{n} · PDF p.{page}' in q['note']
 assert len(published)==41
 held=set()
 for id,row in review['held_source_questions'].items():
  ex=row['exercise'];n=row['printed_number'];held.add((ex,n))
  assert id==f'{ex}-q{n:02}' and row['printed_key']==KEYS[ex][n-1] and len(row['reason'])>=90
  assert row['pdf_page']==(1 if ex=='ex1' and n<=16 else 2 if ex=='ex1' else 3 if n<=9 else 4)
 assert published.isdisjoint(held) and published|held=={(ex,n) for ex,keys in KEYS.items() for n in range(1,len(keys)+1)}
 pdf=R/'source-pdfs'/PDF
 if pdf.exists():
  assert sha(pdf.read_bytes())==SOURCE_SHA
  if importlib.util.find_spec('pymupdf') is not None:
   import pymupdf
   doc=pymupdf.open(pdf);assert len(doc)==6
   assert [sha(page.get_text().encode()) for page in doc]==review['page_text_sha256']
   for ex,n in published|held:
    pg=rows[ex,n]['pdf_page'] if (ex,n) in published else review['held_source_questions'][f'{ex}-q{n:02}']['pdf_page']
    assert f'{n}. ' in doc[pg-1].get_text(),(ex,n,pg)
 print('PASS EMW 48 source cells: 41 distinct cards + 7 numbered scientific holds; 3 table crops SHA-pinned; production unverified')
if __name__=='__main__':main()
