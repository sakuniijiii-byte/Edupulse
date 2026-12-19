#!/usr/bin/env python3
"""Pin reviewed Rotational Motion Exercise I PDF p.3: twelve cards, six figures, no holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Rotational Motion - Exercise (1).pdf'
BANK='physics-rotational-motion-allen-pdf-rotational-ex1z02.json'
REVIEW='pdf-rotational-ex1-page3-source-review.json';MANIFEST='pdf-rotational-ex1-page3-chapter-manifest.json'
CH='Rotational Motion';KEY=[3,3,4,2,3,4,4,1,2,2,1,3]
CODES=[f'RT{n:04}' for n in range(13,25)]
EXPECTED_DIGEST='8b37f9b7339cabe703f29140ff784f8563d439969c0a02d8c2b49ec7c7304ea6'
EXPECTED_FIGURES={'q16-graph1': 'c118347a86e6ede59ce5fad531b40d337337314000ce6fa98a9aba9592eb784d', 'q16-graph2': 'e8083fef337cb6925b7a8c88320f09bed164f7470d35752fe81248e67c6ac16b', 'q16-graph3': 'a9837bf3afd3337eb6e8c6cdd66e0f68706f42d3d3b19f24f631dfb24971f246', 'q16-graph4': 'cf2393af29b6cd9ce2e0d611dd9da14c2dd688997484aea32b2fb47d8d6c6629', 'q17-offset-ring-axis': 'ceacf6d15079aaffc6ef352d54b726111382cc83b12300951802e90d4fcb43c4', 'q18-xy-point-array': 'a898162d6731458f690222c6b5c90b855b4ad3aa721dad2a4248e9d078a49597'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][12:24]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[3]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=466 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=24
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-rotational-motion'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==12 and manifest['new_ordered_choices']==48
 assert [q['no'] for q in questions]==list(range(13,25))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-13]
  assert q['id']==q['qKey']==r['id']==f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-rotational-motion' and q['sourcePage']==r['pdf_page']==3 and r['publisher_code']==CODES[n-13]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and not name.startswith('q16-graph')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q16-graph{i}']] for i in range(1,5)] if n==16 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==6
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Rotational Motion I p.3: twelve reviewed cards and six figures; production unverified')
if __name__=='__main__':main()
