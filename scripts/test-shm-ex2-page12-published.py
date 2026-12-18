#!/usr/bin/env python3
"""Guard SHM Exercise II p.12 source circular projection, printed keys and nine cards."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex2-page12-source-review.json';MANIFEST='pdf-shm-ex2-page12-chapter-manifest.json'
BANKS={'Oscillations': 'physics-oscillations-allen-pdf-shm-ex2z02.json'}
FIG_SHA={'q11-circle': 'a299223c416212bd911ca31f07d1e1f767a7cafb46b3d4d654b8b853b5e14ffa'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=317 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Oscillations',34)])
 assert review['transcription_digest']=='842cc45e5b49edab9a1b875c2ee1565cd412dd8a579e39a74fb4afa6d13dc966'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Oscillations':9}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(8,17)) and len({q['id'] for q in byno.values()})==9
 assert manifest['figure_files']=={'q11-circle':'pdf-figures/physics-shm-ex2-q11-circle.png'}
 assert sha((R/'images'/manifest['figure_files']['q11-circle']).read_bytes())==review['figure_sha256']['q11-circle']==FIG_SHA['q11-circle']
 codes=dict(zip(range(8,17),'SH0140 SH0171 SH0172 SH0173 SH0174 SH0175 SH0176 SH0177 SH0178'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-shm-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==12 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q11-circle']] if n==11 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS SHM Exercise II p.12: nine cards and source circular projection; production unverified')
if __name__=='__main__':main()
