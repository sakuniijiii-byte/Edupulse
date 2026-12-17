#!/usr/bin/env python3
"""One-shot publication of Q8 after printed graph-area and Practice review. Do not rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-graph-match'
DATA=ROOT/'data';NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z07.json'
REFS=[f'pdf-figures/physics-work-energy-ex1-q008-{x}.png' for x in 'abcd']
CLIPS=[(326,126,441,193),(326,196,441,289),(326,291,441,382),(326,383,441,450)]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 audit=json.loads((OUT/'source-audit.json').read_text());browser=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((DATA/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').read_text())
 index=json.loads((DATA/'practice-bank-index.json').read_text())
 assert audit['status']=='UNPUBLISHED Q8 GRAPH-MATCH PREVIEW' and audit['source_sha256']==prior['source_sha256']
 assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
 assert audit['printed_key_transcription']==[2] and audit['held_numbers']==[52]
 assert audit['published_prior_ex1']==74 and audit['published_prior_II_III']==29
 assert 'B and C have F=0 from 0–1 m' in audit['source_interpretation'] and 'A-P, B-R, C-R, D-Q' in audit['source_interpretation']
 assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,104,1,4),(390,844,104,1,4)]
 assert index['chapterCounts']['Physics|Work, Energy and Power']==103 and NAME not in index['files'] and not (DATA/NAME).exists()
 bank=json.loads((OUT/'data'/NAME).read_text());assert len(bank['questions'])==len(audit['questions'])==1
 q=bank['questions'][0];r=audit['questions'][0];figs=audit['figures']
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1','Exercise 1 (partial)')
 assert q['id']==q['qKey']==r['id']=='physics-work-energy-pdf-ex1-q008' and q['no']==r['printed_number']==8
 assert q['sourcePage']==r['pdf_page']==2 and q['sourcePdf']==audit['source_pdf']
 assert r['publisher_code']=='WE0008' and 'WE0008' in q['note']
 assert q['a']==r['printed_key']==2 and q['acceptedCorrect']==[1]
 assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
 assert all(x in q['q'] for x in ['(P) 100 J','(Q) 13.5 J','(R) 15 J'])
 assert q['img']==r['stem_figures']==REFS and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 assert len(figs)==4 and [f['ref'] for f in figs]==REFS and [f['clip_points'] for f in figs]==[list(c) for c in CLIPS]
 for f in figs:
  assert f['pdf_page']==2 and f['slot']=='stem' and f['visually_compared_with_print'] and f['excludes_neighbouring_options']
  raw=(OUT/'images'/f['ref']).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
  dest=ROOT/'images'/f['ref'];assert not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OUT/'images'/f['ref'],dest)
 shutil.copyfile(OUT/'data'/NAME,DATA/NAME)
 audit.update(status='LOCALLY PUBLISHED Q8; Q52 held; production not verified',local_published=True,
              local_browser_viewports=[1280,390],browser_rendered_per_viewport=1)
 (DATA/'pdf-work-energy-ex1-graph-match-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
   'chapter_counts':{'Physics|Work, Energy and Power':104},'bank_files':[NAME],
   'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
   'new_questions':1,'new_ordered_choices':4,'printed_key_cells':1,
   'held_source_questions':{'exercise':'ex1','numbers':[52],'count':1},
   'figure_files':{f['ref']:f['sha256'] for f in figs},'figure_assignments':4,'local_preview_passed':True,
   'source_review_file':'data/pdf-work-energy-ex1-graph-match-source-review.json',
   'production_verified':False,'scope':'Exercise I Q8 only. Q52 held.'}
 (DATA/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Q8 with four readable ordered graph crops; Q52 held')
if __name__=='__main__':main()
