#!/usr/bin/env python3
"""One-shot local publisher for source-reviewed Kinematics I p.8, preserving prior holds."""
import importlib.util,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';OUT=R/'.cache/new-physics-review/kinematics-ex1-page8-preview'
spec=importlib.util.spec_from_file_location('p8_stage',R/'scripts/test-kinematics-ex1-page8-staged.py')
stage=importlib.util.module_from_spec(spec);spec.loader.exec_module(stage)
def main():
 stage.main()  # Source, content digest, holds, preview, index and collisions before the first copy.
 names=list(stage.FILES.values());review='pdf-kinematics-ex1-page8-source-review.json';manifest='pdf-kinematics-ex1-page8-chapter-manifest.json'
 assert all(not (D/name).exists() for name in [*names,review,manifest]),'Already published: never rerun this one-shot publisher'
 a=json.loads((OUT/'source-audit.json').read_text())
 for name in names:shutil.copyfile(OUT/'data'/name,D/name)
 a.update(status='LOCALLY PUBLISHED KINEMATICS I P.8 Q71–81; Q21/Q38/Q40/Q41 HELD; PRODUCTION NOT VERIFIED',
          local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=11)
 (D/review).write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
 m={'source_pdf':stage.PDF,'source_sha256':stage.PDF_SHA,
    'chapter_counts':{'Physics|Motion in a Plane':100,'Physics|Motion in a Straight Line':66},
    'bank_files':names,'new_questions':11,'new_ordered_choices':44,'printed_key_cells':11,
    'held_source_questions':a['held_source_questions'],'figure_assignments':0,'figure_files':{},
    'local_preview_passed':True,'source_review_file':'data/'+review,'production_verified':False,
    'scope':'Kinematics I PDF p.8 Q71–81 only; Q21/Q38/Q40/Q41 held; Q82–207 and II/III unreviewed.'}
 (D/manifest).write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Kinematics I p.8: eleven cards split 2 planar/9 straight-line; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
