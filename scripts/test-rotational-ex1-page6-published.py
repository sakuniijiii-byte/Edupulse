#!/usr/bin/env python3
"""Pin reviewed Rotational Motion Exercise I PDF p.6: nine cards, four graphs, one duplicate hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Rotational Motion - Exercise (1).pdf'
BANK='physics-rotational-motion-allen-pdf-rotational-ex1z05.json'
REVIEW='pdf-rotational-ex1-page6-source-review.json';MANIFEST='pdf-rotational-ex1-page6-chapter-manifest.json'
CH='Rotational Motion';KEY=[1,4,3,4,3,1,4,1,1,1]
CODES=['RT0053','RT0054','RT0055','RT0114','RT0120','RT0056','RT0057','RT0058','RT0059','RT0060']
EXPECTED_DIGEST='f85b4166b622d4a12f62d15e6d6d9e79cdb54a87f66dac51b58a82d2abbf36a3'
EXPECTED_FIGURES={'q58-graph1': '39d561fb0c002bd41fd01d746578ace4864a261f9fbdff7b16acd805c056647f', 'q58-graph2': '12c2a5c9e2de48b574a6be54783b1b138b494ec3c451471b8e477b59d2a2dc6c', 'q58-graph3': 'aa31857366d0f1db2799041edbf5e882dab498d0715200c7943429dd002d9e49', 'q58-graph4': 'bd7df8554da05f0507594c7a5175d4b90134a04afdecc64023781aba1e78d9b6'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][52:62]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[6]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[59] and set(review['held_source_questions'])=={'59'} and review['held_source_questions']['59']['printed_key']==4
 assert len(idx['files'])>=469 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=59
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-rotational-motion'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 assert [q['no'] for q in questions]==[n for n in range(53,63) if n!=59]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-53]
  assert q['id']==q['qKey']==r['id']==f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-rotational-motion' and q['sourcePage']==r['pdf_page']==6 and r['publisher_code']==CODES[n-53]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q58-graph{i}']] for i in range(1,5)] if n==58 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==4
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Rotational Motion I p.6: nine reviewed cards, four graph options and one hold; production unverified')
if __name__=='__main__':main()
