#!/usr/bin/env python3
"""Fail closed on the 19-PDF intake: source-exercise-number identities must be published or numbered-held exactly once.

Historical broad page holds are intentionally excluded; only individually numbered, source-reviewed
held_source_questions count. The standalone EMI PDF is a duplicated legacy bundle and not a new release.
"""
from pathlib import Path
import collections,hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data'
EMI='Electromagnetic Induction and EM Waves - Exercise (1).pdf'
EXPECTED={
 'kinematics-ex1-final-holds':('EXERCISE - KINEMATICS (1).pdf','ex1',{21:(3,'KN0018',3),38:(5,'KN0035',2),40:(5,'KN0037',3),41:(5,'KN0038',3)}),
 'gravitation-ex1-final-holds':('Gravitation - Exercise (1).pdf','ex1',{1:(2,'GR0001',3),12:(3,'GR0012',3),86:(11,'GR0087',3),88:(11,'GR0090',2)}),
 'gravitation-ex2-final-holds':('Gravitation - Exercise (1).pdf','ex2',{11:(15,'GR0121',4),25:(16,'GR0170',3)}),
 'work-energy-ex1-final-holds':('Work_ Energy and Power - Exercise (1).pdf','ex1',{52:(7,'WE0050',2)})}
DIGESTS={'kinematics-ex1-final-holds': '1d376cfca3af58886d37e00b64d5c8ab5c6f7268d9e16aa066ab978870fe7979', 'gravitation-ex1-final-holds': '35dcf5cef2dc6ba98a3c688642188f330830d98f8efc572bad1da4ebc7722dc3', 'gravitation-ex2-final-holds': 'f77845e9a08ce0157a840ba8d88e800dbfb05ad19999d029d41c670c1c2597cf', 'work-energy-ex1-final-holds': 'fae0547501c0f613e33ef3d748f6fbdfc170a59ee9ec17b08cecdb17a19b4955'}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 assert len(intake['sources'])==19
 sources={s['source_pdf']:s for s in intake['sources']};assert EMI in sources
 for p,src in sources.items():
  source=R/'source-pdfs'/p
  if source.exists():assert sha(source.read_bytes())==src['sha256'],p
 universe={(p,sec['exercise'],n) for p,s in sources.items() if p!=EMI
           for sec in s['sections'] for n in range(1,sec['candidate_key_cells']+1)}
 assert len(universe)==2857 and sum(sec['candidate_key_cells'] for sec in sources[EMI]['sections'])==143
 index=json.loads((D/'practice-bank-index.json').read_text());assert len(index['files'])==543
 published=collections.defaultdict(list)
 for f in index['files']:
  b=json.loads((D/f).read_text());p=b.get('sourcePdf')
  if p not in sources:continue
  assert p!=EMI,'duplicate standalone EMI attachment must not become a second bank'
  section=next(sec for sec in sources[p]['sections'] if sec['exercise']==b['exercise'])
  for q in b['questions']:
   ident=(p,b['exercise'],q['no']);assert ident in universe,(f,ident)
   assert q['sourcePdf']==p and q['section']==b['exercise'],(f,ident)
   # Account for *usable* cards, not merely numbered JSON records. The intake's
   # text-layer grid is only a candidate; individual publisher/source guards
   # separately pin the rendered questions and resolve any key ambiguity.
   assert q['a']==section['text_layer_key_candidate'][q['no']-1],(f,ident,'printed key')
   assert q['sourcePage'] in section['question_pages'],(f,ident,'question page')
   assert q['lockOrder'] is True and len(q['o'])==len(q['optionImages'])==4,(f,ident,'ordered choices')
   assert q['acceptedCorrect']==[q['a']-1],(f,ident,'answer index')
   published[ident].append(f)
 assert len(published)==2606 and all(len(files)==1 for files in published.values())
 held=collections.defaultdict(list)
 for path in D.glob('pdf-*source-review.json'):
  a=json.loads(path.read_text());p=a.get('source_pdf');rows=a.get('held_source_questions')
  if p not in sources or not isinstance(rows,dict) or not all(str(n).isdigit() for n in rows):continue
  ex=a.get('exercise') or next((x for x in ('ex1','ex2','ex3') if x in path.name),None)
  assert ex in ('ex1','ex2','ex3'),path.name
  assert a['source_sha256']==sources[p]['sha256'],path.name
  section=next(sec for sec in sources[p]['sections'] if sec['exercise']==ex)
  for n,row in rows.items():
   ident=(p,ex,int(n));assert ident in universe,(path.name,ident)
   # Older individually numbered records sometimes store just the scientific reason.
   # Newer records must additionally anchor their page, publisher marker and printed key.
   if isinstance(row,str):
    assert len(row)>=35,(path.name,n)
   else:
    assert isinstance(row,dict) and len(row['reason'])>=35,(path.name,n)
    assert row['pdf_page'] in section['question_pages'] and row['publisher_code']
    assert row['printed_key']==section['text_layer_key_candidate'][int(n)-1],(path.name,n)
   held[ident].append(path.name)
 assert len(held)==251 and all(len(files)==1 for files in held.values())
 assert set(published).isdisjoint(held) and set(published)|set(held)==universe
 for slug,(pdf,ex,expected) in EXPECTED.items():
  path=D/f'pdf-{slug}-source-review.json';raw=path.read_bytes()
  assert sha(raw)==DIGESTS[slug],slug
  a=json.loads(raw);src=sources[pdf];sec=next(s for s in src['sections'] if s['exercise']==ex)
  assert a['source_pdf']==pdf and a['source_sha256']==src['sha256'] and a['exercise']==ex
  assert a['status'].startswith('FINAL NUMBERED SOURCE HOLD / NO PRACTICE CARD') and a['questions']==[] and a['production_verified'] is False
  assert a['printed_key_pdf_page']==sec['printed_key_pdf_page'] and a['source_question_pdf_pages']==sorted({v[0] for v in expected.values()})
  assert set(map(int,a['held_source_questions']))==set(expected)
  for n,(page,code,key) in expected.items():
   row=a['held_source_questions'][str(n)]
   assert (row['pdf_page'],row['publisher_code'],row['printed_key'])==(page,code,key)
   assert sec['text_layer_key_candidate'][n-1]==key and len(row['reason'])>80
   assert (pdf,ex,n) in held and (pdf,ex,n) not in published
  source=R/'source-pdfs'/pdf
  if source.exists():
   assert sha(source.read_bytes())==src['sha256']
   # CI omits attached PDFs; system Python on local machines may lack PyMuPDF.
   # With PyMuPDF installed, also verify each printed question/page marker.
   import importlib.util
   if importlib.util.find_spec('pymupdf') is not None:
    import pymupdf
    document=pymupdf.open(source)
    for n,(page,code,_) in expected.items():
     text=document[page-1].get_text()
     assert text.count(code)==1 and str(n)+'.' in text,(pdf,n)
 assert sum(len(x['questions']) for x in [json.loads((D/'physics-gravitation-allen-pdf-gravitation-ex1z09.json').read_text()),json.loads((D/'physics-gravitation-allen-pdf-gravitation-ex1z10.json').read_text())])==3
 print('PASS new Physics source disposition: 2857 nonduplicate cells = 2606 canonical cards + 251 individually numbered holds; 11 final disputes and three resolved Gravitation cells pinned; production unverified')
if __name__=='__main__':main()
