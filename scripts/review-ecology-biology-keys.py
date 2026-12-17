#!/usr/bin/env python3
"""Printed-grid checkpoint for mixed Ecology; no topic routing or publication."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
SOURCE='EXERCISE - ECOLOGY  (2).pdf'
DEST=ROOT/'.cache/five-biology-review/ecology-review'
# Independently read from rendered printed grids on PDF pp.8,25,38.
ROWS=(
 ('2 3 2 1 3 1 1 1 2 2 3 4 2 1 1',
  '3 1 4 1 4 2 1 1 2 3 1 3 4 3 2',
  '3 4 3 4 1 2 1 1 4 1 1 4 1 1 1',
  '4 1 1 2 1 1 1 3 2 4 4 2 4 1 1',
  '3 3 1 4 4 3 2 3 4 2 3 3 3 2 3',
  '3 3 3'),
 ('2 4 3 2 4 1 1 1 3 4 1 3 1 1 1',
  '3 2 4 2 3 3 1 2 3 2 3 2 1 1 4',
  '3 1 4 2 4 4 1 2 3 4 3 2 2 1 4',
  '1 3 2 2 4 1 2 1 3 1 2 4 1 3 4',
  '1 4 4 1 2 3 1 3 1 2 2 2 4 2 2',
  '4 1 1 3 2 4 3 4 4 4 4 1 3 2 2',
  '1 2 4 1 4 4 2 4 2 2 2 2 3 4 1',
  '1 3 2 2 3 3 4 1 4 2 1 2 4 4 1',
  '4 4 1 3 1'),
 ('4 3 3 4 3 2 3 1 1 2 1 2 2 3 3',
  '1 4 1 1 3 1 1 1 2 1 2 1 2 3 1',
  '4 3 1 3 3 4 3 2 1 4 1 1 1 2 4',
  '3 2 3 3 1 2 1 3 3 4 3 3 3 2 3',
  '3 4 1 2 4 4 3 2 2 2 3 3 3 1 2',
  '1 3 3 3 3 2 3 4 2 2 3 1 2 3 1',
  '3 2 3 3 3 2 2 3 3 2 2 3 3 1 3',
  '3 3 2 4 4 2 4 2 4 4'),
)
def main():
    source=next(s for s in json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text())['sources'] if s['source_pdf']==SOURCE)
    raw=(ROOT/'source-pdfs'/SOURCE).read_bytes();assert hashlib.sha256(raw).hexdigest()==source['source_sha256']
    keys=[''.join(''.join(row.split()) for row in sec) for sec in ROWS]
    assert list(map(len,keys))==[78,125,115]
    for i,k in enumerate(keys):
        ref=source['sections'][i]['text_layer_key_candidate']
        assert k==ref,('ex'+str(i+1),[(n+1,a,b) for n,(a,b) in enumerate(zip(k,ref)) if a!=b][:20])
    DEST.mkdir(parents=True,exist_ok=True)
    record={'status':'UNPUBLISHED printed-key-only checkpoint; Ecology must be split by CONTENT, Environmental Issues held',
            'source_pdf':SOURCE,'source_sha256':source['source_sha256'],'printed_key_pages':[8,25,38],
            'printed_key_rows':ROWS,'keys_in_question_order':keys,'independently_read_printed_cells':318,
            'content_routing_complete':False,'figure_review_complete':False,'published':False,'production_verified':False}
    (DEST/'key-checkpoint.json').write_text(json.dumps(record,indent=2)+'\n')
    print('Ecology: 318 independently read printed grid cells match text-layer candidates; no chapter route approved yet.')
if __name__=='__main__':main()
