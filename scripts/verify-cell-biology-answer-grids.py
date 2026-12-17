#!/usr/bin/env python3
"""Compare all six grid cells to independently transcribed rendered PDF keys.

Transcriptions below were read row-by-row from 2× rendered answer-key tables,
not populated by the PDF text layer. This checks keys only, NOT MCQ text,
choice order, diagram assignment, or production publication.
"""
import json
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
# Every line is one printed Ans. row, in question-number order.
GRID={
 ('cycle',1):[
 '2 2 4 1 2 4 1 1 1 4 3 1 4 1 2',
 '2 4 1 1 2 4 1 2 2 1 2 4 4 2 2',
 '2 3 1 1 4 2 3 3 2 2 3 2 3 4 1',
 '2 3 1 1 2 3 3 2 1 1',
 ],
 ('cycle',2):[
 '4 1 1 2 3 2 1 3 4 3 1 2 2 4 3',
 '2 2 3 4 3 4 4 2 2 4 3 3 1 1 3',
 '4 3 3 2 2 1 1 2 3 3 1 4 3 2 3',
 '1 3 1 2 1 2 1 3 2 4 4 3',
 ],
 ('cycle',3):[
 '1 4 3 2 4 1 3 1 2 3 4 3 4 2 1',
 '1 2 4 4 3 3 2 4 3 2 4 4 2 4 4',
 '4 4 3 1 2 4 2 4 2 4',
 ],
 ('unit',1):[
 '4 4 2 2 4 1 4 1 3 4 1 4 1 1 4',
 '1 2 2 1 4 4 3 2 2 3 3 3 1 3 4',
 '1 2 2 3 2 1 1 3 1 2 4 4 1 4 1',
 '4 1 1 3 4 3 2 2 1 2 2 3 4 2 3',
 '1 4 1 4 3 3 1 3 4 1',
 ],
 ('unit',2):[
 '2 2 1 1 3 1 1 1 2 3 1 1 3 3 2',
 '1 3 4 3 3 4 2 4 4 2 3 4 1 2 2',
 '3 1 4 4 4 1 1 3 1 2 1 4 4 4 2',
 '2 2 1 2 1 2 2',
 ],
 ('unit',3):[
 '2 3 4 2 3 2 4 2 3 2 1 2 2 3 3',
 '3 4 3 4 3 4 3 1 2 1 2 2 3 3 3',
 '4 4 4 3 1 2 3 3 2 3 1 3 2 3 1',
 '4 1 4 3 3 4 1 3 2 4 2 3 4 2 3',
 '3 2 4 3 1 2 2 3 2 4',
 ],
}

def main():
 intake=json.loads((ROOT/'data/pdf-cell-biology-intake.json').read_text())
 rows=json.loads((ROOT/'.cache/cell-biology-intake/text-layer-candidates.json').read_text())
 assert len(GRID)==6
 total=0
 for chapter in intake['source_files']:
  label='cycle' if 'Cycle' in chapter['chapter'] else 'unit'
  for n,section in enumerate(chapter['sections'],1):
   lines=GRID[(label,n)];v=[''.join(row.split()) for row in lines]
   assert all(len(row)==15 for row in v[:-1]),(label,n)
   keys=''.join(v)
   assert len(keys)==section['printed_question_count'],(label,n,len(keys))
   assert keys==section['text_layer_answer_grid_candidate'],(label,n,'visual grid mismatch')
   candidates=[r for r in rows if r['pdf_source']==chapter['source_pdf'] and r['exercise']==n]
   assert len(candidates)==len(keys)
   for i,r in enumerate(candidates):
    assert r['printed_question_number_candidate']==i+1 and r['answer_key_text_layer_candidate']=='ABCD'[int(keys[i])-1]
   total+=len(keys)
   print(label,n,section['printed_question_count'],'independently transcribed printed-grid cells agree')
 assert total==344
 attestation={'status':'PRINTED ANSWER GRIDS ONLY — QUESTION/CHOICE REVIEW OUTSTANDING',
  'source_sha256':{r['source_pdf']:r['source_sha256'] for r in intake['source_files']},
  'grid_pdf_pages':{'cycle':[6,14,19],'unit':[7,14,23]},
  'independently_transcribed_printed_key_cells':total,
  'question_texts_independently_reviewed':0,'published':0,
  'grid_transcription_sha256':hashlib.sha256(json.dumps({f'{label}-{ex}':v for (label,ex),v in GRID.items()},sort_keys=True).encode()).hexdigest(),
  'warning':'The checked answer grids alone are not authority to publish candidate MCQs.'}
 (ROOT/'data/pdf-cell-biology-answer-grid-review.json').write_text(json.dumps(attestation,indent=2)+'\n')
 print('PASS 344/344 printed answer-key cells in six rendered grids; MCQ print review remains outstanding')
if __name__=='__main__':main()
