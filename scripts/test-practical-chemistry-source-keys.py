#!/usr/bin/env python3
"""Compare independently transcribed *printed* class-12 MCQ answer grids.

Read visually at PDF pp.13, 37, 52 (printed 51, 75, 90). These are separate
from the PDF text layer; they do not certify stems, choices or diagrams.
"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
# Each string is one printed 15-cell row (the final row may be shorter).
PRINTED={
 'CRP':('223131224211113','111234324324111','231212431231241','44'),
 'CPI':('213122111111141','411233241341312','443442233324341',
        '442222111132213','243321141421321','343122233212312'),
 'CRO':('221414123121221','421414213122212','212111232132334','2244141334'),
}
def main():
    report=json.loads((ROOT/'data/pdf-practical-chemistry-intake.json').read_text())
    rows=json.loads((ROOT/'.cache/pdf-drafts/chemistry-practical-chemistry/candidate-questions.json').read_text())
    assert report['class_12_exercise_questions']==len(rows)==192
    for section in report['sections']:
        prefix=section['code_prefix'];digits=''.join(PRINTED[prefix]);expected=section['question_count']
        assert len(digits)==expected,(prefix,len(digits),expected)
        assert section['key_text_layer_candidate']==digits,(prefix,'parsed key differs from independent print')
        candidates=[r for r in rows if r['section']==prefix]
        assert len(candidates)==expected
        for n,(r,d) in enumerate(zip(candidates,digits),1):
            assert (r['code'],r['question_number'],r['key_candidate'])==(
                f'{prefix}{n:03}',n,'ABCD'[int(d)-1]),(prefix,n)
    assert report['independently_checked_printed_key_cells']==192
    print(f"PASS 192 independent printed key cells (47 physical, 90 inorganic, 55 organic); "
          f"source-reviewed {report['independently_source_reviewed']}, unpublished {report['class_12_exercise_questions']}")
if __name__=='__main__':main()
