#!/usr/bin/env python3
"""Source intake review checkpoint ONLY — does not publish Evolution MCQs.

Printed answer rows were read from rendered pages 10, 16, 28. Checks textual
candidate alignment. Questions/choices and diagrams require separate review.
"""
from pathlib import Path
import hashlib,json,pymupdf
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/evolution-review'
FILENAME='EXERCISE - ORIGIN AND EVOLUTION OF LIFE  (1).pdf'
# Each nested row corresponds to a visible row of 15 (last row shorter).
PRINTED_ROWS=(
    ('3 3 3 2 4 2 2 1 1 2 3 2 3 2 3',
     '2 2 3 3 2 1 3 2 1 2 4 2 2 2 2',
     '2 4 4 4 3 3 3 3 3 3 1 4 2 1 3',
     '4 2 1 2 1 2 1 2 2 3 4 3 3 4 3',
     '4 3 1 3 2 1 1 1 2 1 1 2 4 3 1',
     '1 4 4 2 1 3 4 1 3 3 1 1 3 4 2',
     '4 1 1 3 3 1 2 3 3 1'),
    ('3 2 3 3 3 3 2 4 2 3 3 4 4 1 1',
     '1 4 2 2 2 3 4 4 2 3 2 4 1 3 4',
     '1 4 1 2 1 3 1 3 4 3 1 2'),
    ('1 1 3 3 4 1 2 3 2 2 1 3 2 1 1',
     '4 3 3 1 4 1 1 3 2 2 3 1 2 3 2',
     '3 2 3 2 4 1 3 4 3 1 2 3 1 4 1',
     '2 4 1 2 3 2 4 3 3 2 4 3 3 4 3',
     '4 1 4 2 2 4 2 1 3 3 3 2 4 3 4',
     '2 2 4 3 3 4 1 3 3 4 1 3 3 4 2',
     '3 1 3 3 2 4 1 2 4 3 4 1 3 1 4',
     '4 4 3 3 3 3 3 1'),
)
def sha(x):return hashlib.sha256(x).hexdigest()
def main():
    intake=json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text())
    source=next(x for x in intake['sources'] if x['source_pdf']==FILENAME)
    raw=(ROOT/'source-pdfs'/FILENAME).read_bytes();assert sha(raw)==source['source_sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==28
    keys=[''.join(''.join(row.split()) for row in rows) for rows in PRINTED_ROWS]
    assert list(map(len,keys))==[100,42,113]
    assert keys==[s['text_layer_key_candidate'] for s in source['sections']], 'printed key transcription disagrees with PDF text candidate'
    rows=[r for r in json.loads((ROOT/'.cache/five-biology-review/candidates.json').read_text()) if r['source_pdf']==FILENAME]
    assert len(rows)==255 and all(r['answer_key_text_layer_candidate']==keys[int(r['exercise'][-1])-1][r['printed_number']-1] for r in rows)
    DEST.mkdir(parents=True,exist_ok=True)
    record={'status':'UNPUBLISHED SOURCE-KEY CHECKPOINT: no reviewed stems/choices yet',
            'source_pdf':FILENAME,'source_sha256':sha(raw),'question_count':255,
            'printed_key_pages':[10,16,28],'printed_key_rows':PRINTED_ROWS,
            'printed_key_cells_transcribed':255,'text_layer_grid_match':True,
            'five_provisional_choice_parse_exceptions':[(r['exercise'],r['printed_number']) for r in rows if r['choices_draft'] is None],
            'question_text_review_complete':False,'all_pages_visually_reviewed':False,
            'diagrams_review_complete':False,'preview_complete':False,'published':False,'production_verified':False}
    assert len(record['five_provisional_choice_parse_exceptions'])==5
    (DEST/'key-checkpoint.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print('Evolution: 255 printed-grid cells match text-layer candidate. UNPUBLISHED; five choice-layout exceptions and question review remain.')
if __name__=='__main__':main()
