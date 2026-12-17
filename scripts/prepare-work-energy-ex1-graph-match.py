#!/usr/bin/env python3
"""Stage Q8 only after 8x printed graph review; no publication on import."""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-graph-match'
NAME='Work_ Energy and Power - Exercise (1).pdf';BANK='physics-work-energy-and-power-allen-pdf-work-energy-ex1z07.json'
REFS=[f'pdf-figures/physics-work-energy-ex1-q008-{letter}.png' for letter in 'abcd']
CLIPS=[(326,126,441,193),(326,196,441,289),(326,291,441,382),(326,383,441,450)]
STEM='Calculate the work done for following F-d curves. (P) 100 J; (Q) 13.5 J; (R) 15 J'
CHOICES=['(A - P); (B - Q); (C - Q); (D - R)',
         '(A - P); (B - R); (C - R); (D - Q)',
         '(A - P); (B - P); (C - Q); (D - R)',
         '(A - P); (B - P); (C - R); (D - Q)']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
 raw=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(raw)==src['sha256']
 doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==14
 prior=json.loads((ROOT/'data/pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').read_text())
 assert prior['source_sha256']==src['sha256'] and prior['chapter_counts']['Physics|Work, Energy and Power']==103
 assert src['sections'][0]['text_layer_key_candidate'][7]==2
 rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if r['source_pdf']==NAME and r['exercise']=='ex1']
 assert len(rows)==76 and rows[7]['printed_number_candidate']==8 and rows[7]['code_pdf_page']==2 and rows[7]['publisher_code_candidate']=='WE0008'
 (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
 figs=[]
 for ref,clip in zip(REFS,CLIPS):
  dest=OUT/'images'/ref
  doc[1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*clip),alpha=False).save(dest)
  figs.append({'ref':ref,'sha256':sha(dest.read_bytes()),'pdf_page':2,'clip_points':list(clip),'printed_number':8,
      'slot':'stem','visually_compared_with_print':True,'excludes_neighbouring_options':True})
 ident='physics-work-energy-pdf-ex1-q008';key=2
 q={'id':ident,'qKey':ident,'no':8,'q':STEM,'o':CHOICES,'a':key,'acceptedCorrect':[key-1],
  'c':'Work, Energy and Power','source':'allen-pdf-work-energy','section':'ex1','sourcePdf':NAME,'sourcePage':2,
  'lockOrder':True,'img':REFS,'optionImages':[[],[],[],[]],
  'note':'Exercise 1 · Q8 · PDF p.2 · WE0008','pdfReviewComplete':False}
 bank={'sourceId':'allen-pdf-work-energy','sourceLabel':'ALLEN PDF · Work, Energy and Power (Exercise I partial; held rows excluded)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Work, Energy and Power','subject':'Physics',
  'sourcePdf':NAME,'questions':[q]}
 (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 audit={'status':'UNPUBLISHED Q8 GRAPH-MATCH PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
  'pdf_pages_question':[2],'pdf_page_printed_key':9,'printed_key_transcription':[2],
  'published_prior_ex1':74,'published_prior_II_III':29,'ex1_total':76,'held_numbers':[52],
  'source_interpretation':('At 8x print zoom, B and C have F=0 from 0–1 m; their 5 N segments start at x=1, not x=0. '
   'Areas: A = 100 J (P); B = 5+15-15+10 = 15 J (R); C = 5+10+0 = 15 J (R); '
   'D = 9+4.5 = 13.5 J (Q). Printed matching alternative (2) exactly follows A-P, B-R, C-R, D-Q.'),
  'bank_file':BANK,'questions':[{'id':ident,'printed_number':8,'pdf_page':2,'publisher_code':'WE0008',
   'printed_key':key,'source_fragment_sha256':sha(rows[7]['raw_text_layer_candidate'].encode()),
   'stem_sha256':sha(STEM.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in CHOICES],
   'stem_figures':REFS,'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True}],
  'figures':figs,'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 index=json.loads((ROOT/'data/practice-bank-index.json').read_text());assert index['chapterCounts']['Physics|Work, Energy and Power'] in (103,104)
 if index['chapterCounts']['Physics|Work, Energy and Power']==104:
  assert BANK in index['files'] and (ROOT/'data'/BANK).read_bytes()==(OUT/'data'/BANK).read_bytes();index['files'].remove(BANK)
 else:assert BANK not in index['files']
 index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Work, Energy and Power']=104
 (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
 print('UNPUBLISHED Q8: graph areas independently agree with printed matching choice (2); Q52 held')
if __name__=='__main__':main()
