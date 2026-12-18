#!/usr/bin/env python3
"""One-shot local publisher for source-reviewed Kinematics I PDF p.6 Q46–58."""
import importlib.util,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';OUT=R/'.cache/new-physics-review/kinematics-ex1-page6-preview'
spec=importlib.util.spec_from_file_location('p6_stage',R/'scripts/test-kinematics-ex1-page6-staged.py')
stage=importlib.util.module_from_spec(spec);spec.loader.exec_module(stage)
def main():
 stage.main()  # Source digest, printed keys, holds, preview, index and collisions before the first copy.
 review='pdf-kinematics-ex1-page6-source-review.json';manifest='pdf-kinematics-ex1-page6-chapter-manifest.json'
 assert all(not (D/name).exists() for name in [stage.FILE,review,manifest]),'Already published: never rerun this one-shot publisher'
 a=json.loads((OUT/'source-audit.json').read_text())
 shutil.copyfile(OUT/'data'/stage.FILE,D/stage.FILE)
 a.update(status='LOCALLY PUBLISHED KINEMATICS I P.6 Q46–58; Q21/Q38/Q40/Q41 HELD; PRODUCTION NOT VERIFIED',
          local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=13)
 (D/review).write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
 m={'source_pdf':stage.PDF,'source_sha256':stage.PDF_SHA,
    'chapter_counts':{'Physics|Motion in a Plane':98,'Physics|Motion in a Straight Line':45},
    'bank_files':[stage.FILE],'new_questions':13,'new_ordered_choices':52,'printed_key_cells':13,
    'held_source_questions':a['held_source_questions'],'figure_assignments':0,'figure_files':{},
    'local_preview_passed':True,'source_review_file':'data/'+review,'production_verified':False,
    'scope':'Kinematics I PDF p.6 Q46–58 only; Q21/Q38/Q40/Q41 held; Q59–207 and Exercises II/III unreviewed.'}
 (D/manifest).write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Kinematics I p.6: thirteen straight-line cards; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
