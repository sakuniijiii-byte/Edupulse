"""Unpublished printed-page review: Hydrocarbons Exercise II Q46–47 (PDF p.16)."""
import hashlib
import json
from pathlib import Path
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex2.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex2-page16'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_46_47='CA'

def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SOURCE_SHA256
    doc=pymupdf.open(SOURCE);qs=json.loads(DRAFT.read_text())['questions']
    assert len(doc)==21 and len(qs)==47
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in (46,47):
        q=qs[n-1]
        assert (q['question_number'],q['page'],q['correct_answer'])==(n,16,PRINTED_KEYS_46_47[n-46])
        assert q['question_text'] and len(q['options'])==4 and all(q['options'].values())
        checked.append({'id':f'chemistry-hydrocarbons-ex2-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':16,'printed_page':150,
            'printed_key':PRINTED_KEYS_46_47[n-46], 'question_text':q['question_text'],
            'options':q['options'],'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':[],'option_panels':{},'notes':'Text and all four choices compared with rendered print.'})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-II Q46–47; no panels required; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
