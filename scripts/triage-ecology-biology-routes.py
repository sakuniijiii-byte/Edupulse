#!/usr/bin/env python3
"""Unpublished CONTENT-routing worksheet for Ecology; NEVER publish from this draft.

The publisher prefix is a starting hint, NOT a chapter decision. Overrides below
come from reading the stem/choices and require further PDF-layout review. All
questions still need source image comparison, including table and figure crops.
"""
from collections import Counter
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/ecology-review'
CHAPTERS={'OP':'Organisms and Populations','DG':'Organisms and Populations',
          'ES':'Ecosystem','BC':'Biodiversity and Conservation',
          'EC':'Biodiversity and Conservation','EI':'HOLD — Environmental Issues or out-of-scope'}
OP,ES,BC,HOLD=CHAPTERS['OP'],CHAPTERS['ES'],CHAPTERS['BC'],CHAPTERS['EI']
# EXERCISE NUMBER, not publisher code. Absent entries keep a provisional prefix hint.
# HOLD includes actual Environmental Issues and questions outside the three approved
# Ecology chapters. No holding question is silently omitted.
OVERRIDES={
 1:{68:ES},
 2:{26:BC,48:OP,56:BC,71:BC,101:BC,108:OP,113:OP,119:OP,120:BC,124:OP},
 3:{17:HOLD,24:HOLD,27:HOLD,29:OP,30:BC,34:BC,36:OP,
    37:OP,38:ES,39:BC,41:ES,42:HOLD,43:BC,44:HOLD,46:HOLD,47:OP,
    45:ES,48:BC,49:ES,50:HOLD,51:OP,53:ES,79:ES,87:HOLD,88:OP,89:BC,90:ES,
    91:ES,92:BC,105:OP},
}
def main():
    candidates=json.loads((DEST.parent/'candidates.json').read_text())
    source=next(s for s in json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text())['sources'] if s['source_pdf']=='EXERCISE - ECOLOGY  (2).pdf')
    assert hashlib.sha256((ROOT/'source-pdfs'/source['source_pdf']).read_bytes()).hexdigest()==source['source_sha256']
    src=[r for r in candidates if r['source_pdf']==source['source_pdf']]
    assert len(src)==318 and sorted(Counter(r['exercise'] for r in src).items())==[('ex1',78),('ex2',125),('ex3',115)]
    used=set();rows=[]
    for r in src:
        ex=int(r['exercise'][-1]);n=r['printed_number'];code=r['publisher_codes'][0]
        prefix=code[:2];assert prefix in CHAPTERS,(ex,n,code)
        changed=(ex,n) in {(e,k) for e,v in OVERRIDES.items() for k in v}
        route=OVERRIDES.get(ex,{}).get(n,CHAPTERS[prefix])
        if changed:used.add((ex,n))
        rows.append({'source_id':r['id'],'exercise':r['exercise'],'printed_number':n,
                     'publisher_code':code,'stem_text_layer':r['stem_draft'],
                     'prefix_hint':CHAPTERS[prefix],'draft_topic_route':route,
                     'content_override_from_prefix':changed,'publication_approved':False})
    assert used=={(e,k) for e,v in OVERRIDES.items() for k in v}
    assert len({r['source_id'] for r in rows})==318
    dest={'status':'UNPUBLISHED ROUTING WORKSHEET — no content or figure approval',
          'source_pdf':source['source_pdf'],'source_sha256':source['source_sha256'],
          'read_printed_grid_cells':318,'routing_is_final':False,'content_publication_approved':False,
          'draft_counts':dict(Counter(r['draft_topic_route'] for r in rows)),
          'override_count':len(used),'questions':rows}
    DEST.mkdir(parents=True,exist_ok=True)
    (DEST/'topic-routing-worksheet.json').write_text(json.dumps(dest,indent=2,ensure_ascii=False)+'\n')
    print(f"Ecology draft: {dest['draft_counts']}; {len(used)} content overrides; 318/318 tracked; no publication")
if __name__=='__main__':main()
