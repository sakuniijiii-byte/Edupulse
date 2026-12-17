#!/usr/bin/env python3
"""Stage printed Exercise I Q19–25, holding Q8/Q18 and Q26–76.

Q19 is on PDF p.3; Q20–25 are on PDF p.4. Printed keys are on
PDF p.9. Text-layer code fragments are identity checks, not copy text.
"""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-kinetic'
NAME='Work_ Energy and Power - Exercise (1).pdf'
BANK='physics-work-energy-and-power-allen-pdf-work-energy-ex1z02.json'
KEYS=[2,1,3,4,1,2,1]
CODES={19:'WE0086',20:'WE0018',21:'WE0019',22:'WE0020',23:'WE0021',24:'WE0022',25:'WE0023'}
CARDS={
19:(r'A uniform force of $(3\hat i+\hat j)$ newton acts on a particle of mass 2kg. Hence the particle is displaced from position $(2\hat i+\hat k)$ meter to position $(4\hat i+3\hat j-\hat k)$ meter. The work done by the force on the particle is :-',
    ['15 J','9 J','6 J','13 J']),
20:(r'A force acts on a 30 g particle in such a way that the position of the particle as a function of time is given by $x=3t-4t^2+t^3$, where x is in metres and t is in seconds. The work done during the first 4 second is :-',
    ['5.28 J','450 mJ','490 mJ','530 mJ']),
21:(r'A constant force F is applied to a body of mass m moving with initial velocity u. If after the body undergoes a displacement S, its velocity becomes v, then the total work done is :-',
    [r'$m[v^2+u^2]$',r'$\frac{m}{2}[u^2+v^2]$',r'$\frac{m}{2}[v^2-u^2]$',r'$m[v^2-u^2]$']),
22:('If the momentum of a body is increased n times, its kinetic energy increases.',
    ['n times','2n times',r'$\sqrt n$ times',r'$n^2$ times']),
23:('If K.E. increases by 3%. Then momentum will increase by :-',
    ['1.5%','9%','3%','2%']),
24:("If K.E. body is increased by 100%. Then % change in 'P'.",
    ['50%','41.4%','10%','20%']),
25:('2 particles of mass 1 Kg and 5 kg have same momentum, calculate ratio of their K.E.',
    ['5 : 1','25 : 1','1 : 1','10 : 1']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
    pdf=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(pdf)==src['sha256']
    doc=pymupdf.open(stream=pdf,filetype='pdf');assert len(doc)==14
    assert src['sections'][0]['text_layer_key_candidate'][18:25]==KEYS
    prior=json.loads((ROOT/'data/pdf-work-energy-ex1-next-page-chapter-manifest.json').read_text())
    assert prior['new_questions']==9 and prior['source_sha256']==src['sha256']
    rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows']
          if r['source_pdf']==NAME and r['exercise']=='ex1'];assert len(rows)==76
    assert [(r['printed_number_candidate'],r['code_pdf_page'],r['publisher_code_candidate']) for r in rows[18:25]]==[
        (n,3 if n==19 else 4,CODES[n]) for n in range(19,26)]
    (OUT/'data').mkdir(parents=True,exist_ok=True)
    entries=[];audit=[]
    for n,key in zip(range(19,26),KEYS):
        stem,choices=CARDS[n];row=rows[n-1];page=3 if n==19 else 4
        assert stem and len(choices)==4 and all(choices)
        ident=f'physics-work-energy-pdf-ex1-q{n:03}'
        entries.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,
            'acceptedCorrect':[key-1],'c':'Work, Energy and Power','source':'allen-pdf-work-energy',
            'section':'ex1','sourcePdf':NAME,'sourcePage':page,'lockOrder':True,
            'img':[],'optionImages':[[],[],[],[]],
            'note':f'Exercise 1 · Q{n} · PDF p.{page} · {CODES[n]}','pdfReviewComplete':False})
        audit.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':CODES[n],
            'printed_key':key,'source_fragment_sha256':sha(row['raw_text_layer_candidate'].encode()),
            'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
            'figure':None,'transcribed_from_print':True})
    bank={'sourceId':'allen-pdf-work-energy','sourceLabel':'ALLEN PDF · Work, Energy and Power (Exercise I partial; held rows excluded)',
          'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)',
          'chapter':'Work, Energy and Power','subject':'Physics','sourcePdf':NAME,'questions':entries}
    (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
    held=[8,18]+list(range(26,77))
    audit={'status':'UNPUBLISHED KINETIC-PAGE PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
        'pdf_pages_question':[3,4],'pdf_page_printed_key':9,'printed_key_transcription':KEYS,
        'publisher_codes':CODES,'published_prior_ex1':16,'published_prior_II_III':29,'ex1_total':76,
        'held_numbers':held,'bank_file':BANK,'questions':audit,'figures':[],
        'all_scientific_answers_independently_verified':False,'production_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    count=index['chapterCounts']['Physics|Work, Energy and Power'];assert count in (45,52)
    if count==52:
        assert BANK in index['files'] and (ROOT/'data'/BANK).read_bytes()==(OUT/'data'/BANK).read_bytes()
        index['files'].remove(BANK)
    else:assert BANK not in index['files']
    index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Work, Energy and Power']=52
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED Exercise I Q19–25: seven source-reviewed cards; Q8, Q18 and Q26–76 held')
if __name__=='__main__':main()
