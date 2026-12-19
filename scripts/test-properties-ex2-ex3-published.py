#!/usr/bin/env python3
"""Pinned source/transcription/figure checks for Properties Exercises II–III.

Hashes intentionally fixed independently of the publisher: do not regenerate from a release under test.
"""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
SOLID='Mechanical Properties of Solids';FLUID='Mechanical Properties of Fluids'
KEYS={'ex2':[2,3,2,2,3,3,3,2,4,4,4,3,3,3,1,3,3,1,4,2,2,4,1,3,2,1,2,3,1,4,2,3,4,1,1,1,2,1,1,4,3,1],
      'ex3':[1,2,4,3,1,3,1,3,1,2,1,3,2,2,2,3,1,2,3,1,3,4,3]}
# page: first printed number, last printed number, held numbers, independent serialized-card digest, source-crop digests
PAGES={
13:(10,18,[], 'd2c186227aaa8add24e5e766b94939b5eb64967933d1430b90d49ede6cb96fc8',{'q13-diagram':'14d224e8da350effa177fd5fb7137b12d1d18e49979644eb66f561e28c77a6f8'}),
14:(19,27,[], '6cb719c878e9706ee6dea9490da70bcd8099616d1e38205d42ba47372705ff2f',{'q20-diagram':'63cf70795b587aca772f8606b145026c3f25b8dfae2cf557812d90b4668f089c'}),
15:(28,35,[], '6b8bc7a1c6cbbd2ac75f04f09949b8e008870b1671c3772e056d626b4b31d803',{'q29-diagram':'548327dce24c87b742ab86d4b13ce60032b67933da62eb7b09668a486546930f','q33-diagram':'fbc7c9c57beac36fab7e7aaa98bd3311a526047868796fb4b71e043b1f17f539'}),
16:(36,42,[], 'e098547f37b97eaaa48d743ee98bdd10190eed6f332753d3363f934296bf8425',{}),
17:(1,8,[2], '75dc83cf0d0f451dd88902e57e3712f6a2c389130ee894afdce43b0103a090cb',{'q01-diagram':'8e1f6c8d8b9758a57939f90f34bb2dcff62483eeb984dfa413351855c661c0d2','q04-diagram':'2591acde78bfc6e56f82bad0a4a93e48a69c99d2ba61e9a7e645404f87d40e05','q05-diagram':'9a8973f59646cf928a2c663c0bee9e24fe6bf642bbfd3acaae75cc57c5de335e','q06-diagram':'a7010cf9fa86dd1151abb3ab545bd1c04e7e89c2df28323164df80d40b5296be'}),
18:(9,16,[9,12], '93d2b3461e4dc4cd66757e7decc01ca3bc7e7f085ef670e6c83eae88a6015ad2',{'q10-diagram':'c806146a57442787d822321a229d8c6a67275ccdad8a9fd8ce12b3b7e9cc505f','q16-diagram':'912b0b49e0ae77b7a4e8e9d63d02d88c1a25a4b1d9f77223e63073e0853abede'}),
19:(17,23,[19,23], '6b1d704560b2ead2f25e728e304b80ca97adbd1e5d4774693799f39b51051ba7',{})
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=523
 assert idx['chapterCounts']['Physics|'+SOLID]>=32 and idx['chapterCounts']['Physics|'+FLUID]>=112
 for ex,key,grid in [('ex2',KEYS['ex2'],16),('ex3',KEYS['ex3'],19)]:
  section=next(s for s in src['sections'] if s['exercise']==ex)
  assert section['text_layer_key_candidate']==key and section['candidate_key_cells']==len(key) and section['printed_key_pdf_page']==grid
  for page,(first,last,held,digest,figure_hashes) in PAGES.items():
   if (page<17)!=(ex=='ex2'):continue
   prefix=f'pdf-properties-{ex}-page{page}'
   audit=json.loads((D/f'{prefix}-source-review.json').read_text());manifest=json.loads((D/f'{prefix}-chapter-manifest.json').read_text())
   assert audit['source_sha256']==manifest['source_sha256']==src['sha256']
   assert audit['source_question_pdf_pages']==[page] and audit['printed_key_pdf_page']==grid
   assert not audit['production_verified'] and not manifest['production_verified']
   assert manifest['held_questions']==held and sorted(map(int,audit['held_source_questions']))==held
   banks=manifest['chapter_bank_files'];assert manifest['bank_files']==list(banks.values())
   questions=[]
   for ch,file in banks.items():
    assert ch in (SOLID,FLUID) and idx['files'].count(file)==1
    bank=json.loads((D/file).read_text());assert bank['chapter']==ch and bank['sourceId']=='allen-pdf-properties' and bank['exercise']==ex
    questions.extend(bank['questions'])
   questions.sort(key=lambda q:q['no']);rows=audit['questions']
   assert len(questions)==len(rows)==manifest['new_questions']==last-first+1-len(held)
   assert manifest['new_ordered_choices']==4*len(questions)
   assert [q['no'] for q in questions]==list(sorted(set(range(first,last+1))-set(held)))
   assert audit['transcription_digest']==digest==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
   for n in held:
    h=audit['held_source_questions'][str(n)];assert h['printed_key']==key[n-1] and h['reason'] and h['pdf_page']==page
   all_figs=manifest['figure_files'];assert set(all_figs)==set(figure_hashes)
   assert audit['figure_sha256']==figure_hashes
   for name,path in all_figs.items():assert sha((R/'images'/path).read_bytes())==figure_hashes[name]
   for q,r in zip(questions,rows):
    n=q['no'];ch=q['c'];assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-{ex}-q{n:03}'
    assert q['a']==r['printed_key']==key[n-1] and q['acceptedCorrect']==[key[n-1]-1]
    assert q['sourcePage']==r['pdf_page']==page and q['sourcePdf']==PDF and q['section']==ex
    assert q['c']==r['chapter']==ch and q['lockOrder'] is True and q['pdfReviewComplete'] is False
    assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
    assert sha(q['q'].encode())==r['stem_sha256'] and [sha(c.encode()) for c in q['o']]==r['ordered_choice_sha256']
    expected=[path for name,path in all_figs.items() if name.startswith(f'q{n:02}-')]
    assert q['img']==r['stem_figures']==expected and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Properties Exercises II–III pages 13–19: 51 cards, five holds, ten figures; public production unverified')
if __name__=='__main__':main()
