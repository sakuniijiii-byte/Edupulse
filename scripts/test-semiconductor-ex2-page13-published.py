#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise II PDF p.13: three cards, six figures and two duplicate holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z04.json'
REVIEW='pdf-semiconductor-ex2-page13-source-review.json';MANIFEST='pdf-semiconductor-ex2-page13-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[3,3,4,2,3]
CODES=['SC0278','SC0279','SC0280','SC0282','SC0283']
EXPECTED_DIGEST='9489bda11f1d099a07f5c5721d3de2a13cd68d32003fd2692377b9380733fc7e'
EXPECTED_FIGURES={'q26-inputs-and-gates': '4445d4d2e121d9488cbd88ca7b7ab7fd8f8c951f5b1f9cda2aab6df81730645e', 'q26-option1': '1469e9b720451d152963572c626468bfb03b5a77f39d0ad46d1abbec6a534b59', 'q26-option2': '6bcc98d404a3908505210d83f2ad8f98e6afe3f2dce508990fb006b653bcf55b', 'q26-option3': '1cdc8ac5c4e340e7794f612de62c8452318a5509f36f45ba0368e54b87705ee4', 'q26-option4': '557e6e552e982ca52d92bd113f67897b22c01da97f6e075a177a04c9b2e7551e', 'q29-three-circuits': '08c7c0a406c2a5f54f2b588022633a182a8541a3d35570db7effad1dd66630e6'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][24:29]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 assert review['printed_key_pdf_page']==15 and review['source_question_pdf_pages']==[13]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[27,28] and set(review['held_source_questions'])=={'27','28'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (27,28)]==[4,2]
 assert len(idx['files'])>=458 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=91
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==3 and manifest['new_ordered_choices']==12
 assert [q['no'] for q in questions]==[25,26,29]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-25]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==13 and r['publisher_code']==CODES[n-25]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q26-option{i}']] for i in range(1,5)] if n==26 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==6
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor II p.13: three reviewed cards, six figures and two holds; production unverified')
if __name__=='__main__':main()
