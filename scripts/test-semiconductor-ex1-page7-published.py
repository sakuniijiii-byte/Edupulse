#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise I PDF p.7: eleven cards, eleven figures and one scientific hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z06.json'
REVIEW='pdf-semiconductor-ex1-page7-source-review.json';MANIFEST='pdf-semiconductor-ex1-page7-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[2,4,1,2,2,4,2,4,4,4,1,1]
CODES=['SC0051','SC0052','SC0053','SC0055','SC0057','SC0082','SC0083','SC0084','SC0085','SC0086','SC0087','SC0088']
EXPECTED_DIGEST='1f794170c6e2747ad0cb4fb9acb3cb3183a165392d58cea84d738c0d4391b9c7'
EXPECTED_FIGURES={'q54-rectifier-waveform': 'b8a2933a141157c310486e5de15caa08be901a62529aa88b0e441b0536547dbd', 'q59-three-input-gate': '1015d14368e4ec475ff0bd0e20118012ba1e05fe36cc4e9bcbe1bf66b4ba7925', 'q61-option1': '4fb0e052f2a593cea6ffc21395aa0efc99620e3c3c4367e4a13ae3468c4aa0c1', 'q61-option2': '2d1b83b2567e528d8c527d594d5df594f00a069f6f655acdc548a239d58a0d2a', 'q61-option3': '8f22a1e2ba3766687a48cbf683883b66d12831864ddb962fd6ba0246d75dead0', 'q61-option4': '6cd88af88a90c1a380b4cb7b43bf925c478053506010e735704ab19526a39d65', 'q62-option1': '3ce35ac8f442abc260feeea8cf00bba2d3ff0f16c7f2cd03aeb92877585a49ac', 'q62-option2': '3d4e95c224ae74bce25bda75448dd80a79b6774b431fab034664a74594cf89d2', 'q62-option3': 'dde1d0d0673352660b8581172e39ea1844f5d24fdccd55fc46a5007e27225d37', 'q62-option4': '915a30bb0b08c98049239d88a3e2e18e422d9dc4d2c13df65161b30738c2acb6', 'q64-xnor-truth-table': '3df11ed705bd7a821eac75ecae2d687463217c37fd6289d5bca60783420ce7e9'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][53:65]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[7]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[57] and set(review['held_source_questions'])=={'57'} and review['held_source_questions']['57']['printed_key']==2 and 'voltage' in review['held_source_questions']['57']['reason']
 assert len(idx['files'])>=452 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=57
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 assert [q['no'] for q in questions]==[54,55,56,58,59,60,61,62,63,64,65]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-54]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==7 and r['publisher_code']==CODES[n-54]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q{n}-option{i}']] for i in range(1,5)] if n in (61,62) else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==11
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor I p.7: eleven reviewed cards, eleven figures and Q57 held; production unverified')
if __name__=='__main__':main()
