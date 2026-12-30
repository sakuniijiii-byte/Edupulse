#!/usr/bin/env python3
"""Guard Q18's printed dashed interval, key, full figure and optional served bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data'
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z06.json'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
 with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
  assert response.status==200 and response.read()==raw,path
def main(origin):
 index=json.loads((DATA/'practice-bank-index.json').read_text())
 manifest=json.loads((DATA/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').read_text())
 audit=json.loads((DATA/'pdf-work-energy-ex1-dashed-interval-source-review.json').read_text())
 prior=json.loads((DATA/'pdf-work-energy-ex1-power-chapter-manifest.json').read_text())
 assert manifest['chapter_counts']['Physics|Work, Energy and Power']==103
 graph_match=(DATA/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').exists()
 assert index['chapterCounts']['Physics|Work, Energy and Power']==int((ROOT/'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json').exists())+len(json.loads((ROOT/'data/physics-work-energy-and-power-pikachu.json').read_text())['questions'])+(222 if graph_match else 221)
 assert manifest['source_sha256']==audit['source_sha256']==prior['source_sha256']
 src=ROOT/'source-pdfs'/audit['source_pdf']
 if src.exists():assert sha(src.read_bytes())==audit['source_sha256']
 assert manifest['new_questions']==manifest['printed_key_cells']==1 and manifest['new_ordered_choices']==4
 assert manifest['bank_files']==[NAME] and NAME in index['files']
 assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
 assert manifest['held_source_questions']=={'exercise':'ex1','numbers':[8,52],'count':2}
 assert audit['held_numbers']==[8,52] and audit['printed_key_transcription']==[4]
 assert 'x=0–3 is a dashed horizontal guide' in audit['source_interpretation'] and '13 J' in audit['source_interpretation']
 assert manifest['local_preview_passed'] and audit['local_published'] and audit['browser_rendered_per_viewport']==1
 assert not manifest['production_verified'] and not audit['production_verified']
 raw=(DATA/NAME).read_bytes();bank=json.loads(raw)
 if origin:served(origin,'data/'+NAME,raw)
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1',audit['source_pdf'],'Exercise 1 (partial)')
 assert len(bank['questions'])==len(audit['questions'])==len(audit['figures'])==1
 q=bank['questions'][0];r=audit['questions'][0];f=audit['figures'][0]
 assert q['id']==q['qKey']==r['id']=='physics-work-energy-pdf-ex1-q018' and q['no']==r['printed_number']==18
 assert q['sourcePage']==r['pdf_page']==f['pdf_page']==3 and r['publisher_code']=='WE0083' and 'WE0083' in q['note']
 assert q['a']==r['printed_key']==4 and q['acceptedCorrect']==[3]
 assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
 assert q['img']==r['stem_figures']==[f['ref']] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 assert f['clip_points']==[377,495,469,576] and f['slot']=='stem' and f['visually_compared_with_print'] and f['excludes_neighbouring_options']
 assert manifest['figure_files']=={f['ref']:f['sha256']}
 raw=(ROOT/'images'/f['ref']).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
 if origin:served(origin,'images/'+f['ref'],raw)
 print('PASS: Work/Energy Exercise I Q18, four choices, printed key (4), full graph; Q8/Q52 held; chapter 103'+
       ('; bank and crop byte-matched at '+origin if origin else ''))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base-url');main(p.parse_args().base_url)
