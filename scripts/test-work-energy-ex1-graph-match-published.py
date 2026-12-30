#!/usr/bin/env python3
"""Guard Q8's four ordered force graphs, printed match/key and optional served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data'
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z07.json'
REFS=[f'pdf-figures/physics-work-energy-ex1-q008-{x}.png' for x in 'abcd']
CLIPS=[(326,126,441,193),(326,196,441,289),(326,291,441,382),(326,383,441,450)]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
  assert response.status==200 and response.read()==raw,path
def main(origin):
 index=json.loads((DATA/'practice-bank-index.json').read_text())
 manifest=json.loads((DATA/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').read_text())
 audit=json.loads((DATA/'pdf-work-energy-ex1-graph-match-source-review.json').read_text())
 prior=json.loads((DATA/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').read_text())
 assert manifest['chapter_counts']['Physics|Work, Energy and Power']==104 and index['chapterCounts']['Physics|Work, Energy and Power']==222+int((ROOT/'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json').exists())+len(json.loads((ROOT/'data/physics-work-energy-and-power-pikachu.json').read_text())['questions'])
 assert manifest['source_sha256']==audit['source_sha256']==prior['source_sha256']
 src=ROOT/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']
 assert manifest['new_questions']==manifest['printed_key_cells']==1 and manifest['new_ordered_choices']==4
 assert manifest['bank_files']==[NAME] and NAME in index['files']
 assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert manifest['held_source_questions']=={'exercise':'ex1','numbers':[52],'count':1}
 assert audit['held_numbers']==[52] and audit['printed_key_transcription']==[2]
 assert 'B and C have F=0 from 0–1 m' in audit['source_interpretation'] and 'A-P, B-R, C-R, D-Q' in audit['source_interpretation']
 assert manifest['local_preview_passed'] and audit['local_published'] and audit['browser_rendered_per_viewport']==1
 assert not manifest['production_verified'] and not audit['production_verified']
 raw=(DATA/NAME).read_bytes();bank=json.loads(raw)
 if origin:served(origin,'data/'+NAME,raw)
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1',audit['source_pdf'],'Exercise 1 (partial)')
 assert len(bank['questions'])==len(audit['questions'])==1 and len(audit['figures'])==4
 q=bank['questions'][0];r=audit['questions'][0];figs=audit['figures']
 assert q['id']==q['qKey']==r['id']=='physics-work-energy-pdf-ex1-q008' and q['no']==r['printed_number']==8
 assert q['sourcePage']==r['pdf_page']==2 and r['publisher_code']=='WE0008' and 'WE0008' in q['note']
 assert q['a']==r['printed_key']==2 and q['acceptedCorrect']==[1]
 assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
 assert all(x in q['q'] for x in ['(P) 100 J','(Q) 13.5 J','(R) 15 J'])
 assert q['img']==r['stem_figures']==REFS and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 assert [f['ref'] for f in figs]==REFS and [f['clip_points'] for f in figs]==[list(c) for c in CLIPS]
 assert manifest['figure_files']=={f['ref']:f['sha256'] for f in figs}
 for f in figs:
  assert f['pdf_page']==2 and f['slot']=='stem' and f['visually_compared_with_print'] and f['excludes_neighbouring_options']
  raw=(ROOT/'images'/f['ref']).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
  if origin:served(origin,'images/'+f['ref'],raw)
 print('PASS: Work/Energy Exercise I Q8, four choices, printed key (2), four readable graph crops; Q52 held; chapter 104'+
       ('; bank and crops byte-matched at '+origin if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
