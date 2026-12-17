#!/usr/bin/env python3
"""Stage Q18 after high-resolution source review: dashed 0–3 line is a guide."""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-dashed-interval'
NAME='Work_ Energy and Power - Exercise (1).pdf';BANK='physics-work-energy-and-power-allen-pdf-work-energy-ex1z06.json'
REF='pdf-figures/physics-work-energy-ex1-q018.png';CLIP=(377,495,469,576)
STEM='Force F on a particle moving in a straight line varies with distance d as shown in the figure. The work done on the particle during its displacement of 12 m is :'
CHOICES=['18 J','21 J','26 J','13 J']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
 raw=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(raw)==src['sha256']
 doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==14
 prior=json.loads((ROOT/'data/pdf-work-energy-ex1-power-chapter-manifest.json').read_text())
 assert prior['source_sha256']==src['sha256'] and prior['chapter_counts']['Physics|Work, Energy and Power']==102
 assert src['sections'][0]['text_layer_key_candidate'][17]==4
 rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if r['source_pdf']==NAME and r['exercise']=='ex1']
 assert len(rows)==76 and rows[17]['printed_number_candidate']==18 and rows[17]['code_pdf_page']==3 and rows[17]['publisher_code_candidate']=='WE0083'
 (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
 dest=OUT/'images'/REF
 doc[2].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*CLIP),alpha=False).save(dest)
 fig={'ref':REF,'sha256':sha(dest.read_bytes()),'pdf_page':3,'clip_points':list(CLIP),'printed_number':18,'slot':'stem','visually_compared_with_print':True,'excludes_neighbouring_options':True}
 ident='physics-work-energy-pdf-ex1-q018';key=4
 q={'id':ident,'qKey':ident,'no':18,'q':STEM,'o':CHOICES,'a':key,'acceptedCorrect':[key-1],
  'c':'Work, Energy and Power','source':'allen-pdf-work-energy','section':'ex1','sourcePdf':NAME,'sourcePage':3,
  'lockOrder':True,'img':[REF],'optionImages':[[],[],[],[]],
  'note':'Exercise 1 · Q18 · PDF p.3 · WE0083','pdfReviewComplete':False}
 bank={'sourceId':'allen-pdf-work-energy','sourceLabel':'ALLEN PDF · Work, Energy and Power (Exercise I partial; held rows excluded)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Work, Energy and Power','subject':'Physics',
  'sourcePdf':NAME,'questions':[q]}
 (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 audit={'status':'UNPUBLISHED Q18 DASHED-INTERVAL PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
  'pdf_pages_question':[3],'pdf_page_printed_key':9,'printed_key_transcription':[4],
  'published_prior_ex1':73,'published_prior_II_III':29,'ex1_total':76,'held_numbers':[8,52],
  'source_interpretation':'At 8x rendered print, x=0–3 is a dashed horizontal guide to F=2, not the solid force curve. Solid F=2 exists only x=3–7, followed by solid decline to F=0 at x=12. Work = (7-3)*2 + (12-7)*2/2 = 13 J, printed choice (4).',
  'nonsequential_printed_code':'WE0083','bank_file':BANK,
  'questions':[{'id':ident,'printed_number':18,'pdf_page':3,'publisher_code':'WE0083','printed_key':key,
   'source_fragment_sha256':sha(rows[17]['raw_text_layer_candidate'].encode()),'stem_sha256':sha(STEM.encode()),
   'ordered_choice_sha256':[sha(x.encode()) for x in CHOICES],'stem_figures':[REF],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True}],
  'figures':[fig],'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 index=json.loads((ROOT/'data/practice-bank-index.json').read_text());assert index['chapterCounts']['Physics|Work, Energy and Power'] in (102,103)
 if index['chapterCounts']['Physics|Work, Energy and Power']==103:
  assert BANK in index['files'] and (ROOT/'data'/BANK).read_bytes()==(OUT/'data'/BANK).read_bytes();index['files'].remove(BANK)
 else:assert BANK not in index['files']
 index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Work, Energy and Power']=103
 (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
 print('UNPUBLISHED Q18: printed key (4), WE0083, complete graph; Q8/Q52 held')
if __name__=='__main__':main()
