#!/usr/bin/env python3
"""One-shot publisher for source- and browser-reviewed Q18. Do not rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-dashed-interval'
DATA=ROOT/'data';NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z06.json'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 audit=json.loads((OUT/'source-audit.json').read_text());browser=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((DATA/'pdf-work-energy-ex1-power-chapter-manifest.json').read_text())
 index=json.loads((DATA/'practice-bank-index.json').read_text())
 assert audit['status']=='UNPUBLISHED Q18 DASHED-INTERVAL PREVIEW' and audit['source_sha256']==prior['source_sha256']
 assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
 assert audit['printed_key_transcription']==[4] and audit['held_numbers']==[8,52]
 assert audit['published_prior_ex1']==73 and audit['published_prior_II_III']==29
 assert '13 J' in audit['source_interpretation'] and audit['nonsequential_printed_code']=='WE0083'
 assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,103,1,1),(390,844,103,1,1)]
 assert index['chapterCounts']['Physics|Work, Energy and Power']==102 and NAME not in index['files'] and not (DATA/NAME).exists()
 bank=json.loads((OUT/'data'/NAME).read_text());assert len(bank['questions'])==1
 q=bank['questions'][0];r=audit['questions'][0];f=audit['figures'][0]
 assert q['id']==q['qKey']==r['id']=='physics-work-energy-pdf-ex1-q018' and q['no']==r['printed_number']==18
 assert q['sourcePage']==r['pdf_page']==f['pdf_page']==3 and q['sourcePdf']==audit['source_pdf']
 assert r['publisher_code']=='WE0083' and 'WE0083' in q['note']
 assert q['a']==r['printed_key']==4 and q['acceptedCorrect']==[3]
 assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
 assert q['img']==r['stem_figures']==[f['ref']] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 assert f['slot']=='stem' and f['clip_points']==[377,495,469,576] and f['visually_compared_with_print'] and f['excludes_neighbouring_options']
 raw=(OUT/'images'/f['ref']).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
 dest=ROOT/'images'/f['ref'];assert not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OUT/'images'/f['ref'],dest)
 shutil.copyfile(OUT/'data'/NAME,DATA/NAME)
 audit.update(status='LOCALLY PUBLISHED Q18; Q8/Q52 held; production not verified',local_published=True,
              local_browser_viewports=[1280,390],browser_rendered_per_viewport=1)
 (DATA/'pdf-work-energy-ex1-dashed-interval-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
   'chapter_counts':{'Physics|Work, Energy and Power':103},'bank_files':[NAME],
   'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
   'new_questions':1,'new_ordered_choices':4,'printed_key_cells':1,
   'held_source_questions':{'exercise':'ex1','numbers':[8,52],'count':2},
   'figure_files':{f['ref']:f['sha256']},'figure_assignments':1,'local_preview_passed':True,
   'source_review_file':'data/pdf-work-energy-ex1-dashed-interval-source-review.json',
   'production_verified':False,'scope':'Exercise I Q18 only. Q8 and Q52 held.'}
 (DATA/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Q18 and full graph; Q8/Q52 held')
if __name__=='__main__':main()
