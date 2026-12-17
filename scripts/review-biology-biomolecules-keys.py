#!/usr/bin/env python3
"""Printed-grid transcription checkpoint for BIOLOGY Biomolecules; no publishing."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/biology-biomolecules-review'
SOURCE='BIOMOLECULES.pdf'
# Read from rendered PDF pp.4,10,17, in printed row order, not text extraction.
ROWS=(
    ((1,'2 3 3 4 2 1 2 2 1 3 2 1 3 2 3'),(16,'1 1 4 4 2 1 1 1 4 3 1 3 1 2 1'),
     (31,'1 4 1 2 2 3 3 4 2 3 1 4 1 3 2'),(46,'3 2 4 2 3 4 2 2 1 1 3 4 4 2 3'),(61,'1 4')),
    ((1,'3 3 3 3 1 3 4 2 3 3 1 1 4 2 4'),(16,'1 3 2 4 3 4 4 4 4 4 1 2 3 2 2'),
     (31,'2 1 1 2 1 2 2 3 1 4 1 4 3 2 2'),(46,'2 1 3 2 1')),
    ((1,'3 3 1 1 3 2 2 4 2 1 4 4 4 3 1'),
     (16,'4 4 1 4 2'),
     (38,'2 3 1 4 4 4 4 4 2 4'),
     (48,'2 4 1 2 3 2 3 2 4 1 3 3 2 3 3'),
     (63,'3 4'),
     (21,'4 4 4 4 4 2 2 4 4 3 4 2 2 4 4 4 2'),
     (65,'2 4 4')),
)
def main():
    intake=json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text());source=next(s for s in intake['sources'] if s['source_pdf']==SOURCE)
    assert hashlib.sha256((ROOT/'source-pdfs'/SOURCE).read_bytes()).hexdigest()==source['source_sha256']
    keys=[]
    for ex,groups in enumerate(ROWS,1):
        bynum={}
        for start,string in groups:
            for n,digit in enumerate(string.split(),start):
                assert n not in bynum and digit in '1234'
                bynum[n]=digit
        assert set(bynum)==set(range(1,source['sections'][ex-1]['printed_question_count']+1))
        ordered=''.join(bynum[n] for n in sorted(bynum))
        keys.append(ordered)
        assert ordered==source['sections'][ex-1]['text_layer_key_candidate'],f'ex{ex} key disagrees with text-layer candidate'
    DEST.mkdir(parents=True,exist_ok=True)
    record={'status':'UNPUBLISHED key checkpoint; no banks or figures approved',
            'source_pdf':SOURCE,'source_sha256':source['source_sha256'],'printed_key_pages':[4,10,17],
            'printed_key_rows':ROWS,'keys_in_question_order':keys,'independently_read_printed_cells':179,
            'notable_layout':'Exercise III printed grid jumps from 20 to 38, then 63–64, then 21–37, then 65–67.',
            'stem_choice_review_complete':False,'diagrams_review_complete':False,'published':False}
    (DEST/'key-checkpoint.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print('Biology Biomolecules: 179 independently read printed key cells match text layer; UNPUBLISHED')
if __name__=='__main__':main()
