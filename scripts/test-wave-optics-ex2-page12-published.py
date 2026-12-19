#!/usr/bin/env python3
"""Guard all released Wave Optics Exercise II p.12 stems/choices/keys and held cells."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex2z01.json'
def sha(x):return hashlib.sha256(x).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 audit=json.loads((D/'pdf-wave-optics-ex2-page12-source-review.json').read_text())
 manifest=json.loads((D/'pdf-wave-optics-ex2-page12-chapter-manifest.json').read_text())
 idx=json.loads((D/'practice-bank-index.json').read_text())
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-optics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(s for s in src['sections'] if s['exercise']=='ex2')['text_layer_key_candidate']
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert audit['production_verified'] is manifest['production_verified'] is False
 assert manifest['bank_files']==[BANK] and manifest['held_questions']==[]
 assert idx['chapterCounts']['Physics|Wave Optics']>=128 and idx['files'].count(BANK)==1
 questions=json.loads((D/BANK).read_text())['questions']
 assert audit['transcription_digest']=='5cf97640d8749ed91d9fbd0fcac5f34f029ecb895f3a248d47e24ac7bc68377c'
 assert sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
 assert len(questions)==len(audit['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 assert set(int(n) for n in audit['held_source_questions'])==set()
 for n,row in audit['held_source_questions'].items():
  assert row['printed_key']==k.PRINTED_KEYS[int(n)-1] and row['reason']
 byno={q['no']:q for q in questions}
 assert set(byno)==set(range(1,10))
 assert len({q['id'] for q in questions})==9
 for row in audit['questions']:
  n=row['printed_number'];q=byno[n]
  assert row['id']==q['id']==q['qKey']==f'physics-wave-optics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==row['pdf_page']==12
  assert row['printed_key']==q['a']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert row['publisher_code'] in q['note'] and row['scientific_answer_check'] and row['transcribed_from_rendered_print']
  assert row['stem_sha256']==sha(q['q'].encode())
  assert row['ordered_choice_sha256']==[sha(o.encode()) for o in q['o']]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Wave Optics'
  assert q['img']==row['stem_figures']==[] and q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
 print('PASS Wave Optics Exercise II p.12: nine cards, Q10–31 pending, source-locked; production unverified')
if __name__=='__main__':main()
