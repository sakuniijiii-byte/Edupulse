#!/usr/bin/env python3
"""One-shot Kinematics Exercise I p.3 publisher: Q12–20 only; Q21 held."""
import importlib.util,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';OUT=R/'.cache/new-physics-review/kinematics-ex1-page3-preview'
spec=importlib.util.spec_from_file_location('kinematics_p3_gate',R/'scripts/test-kinematics-ex1-page3-published.py')
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)
def main():
 gate.verify(staged=True)  # All preconditions before any file copy; never rerun.
 a=json.loads((OUT/'source-audit.json').read_text())
 names=list(gate.FILES.values());review='pdf-kinematics-ex1-page3-source-review.json';manifest='pdf-kinematics-ex1-page3-chapter-manifest.json'
 assert all(not (D/name).exists() for name in [*names,review,manifest]),'Already published; never rerun the publisher'
 for name in names:shutil.copyfile(OUT/'data'/name,D/name)
 a.update(status='LOCALLY PUBLISHED KINEMATICS I Q12–20; Q21 HELD; PRODUCTION NOT VERIFIED',local_published=True,
          local_browser_viewports=[1280,390],browser_rendered_per_viewport=9)
 (D/review).write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
 m={'source_pdf':gate.PDF,'source_sha256':gate.PDF_SHA,
    'chapter_counts':{'Physics|Motion in a Plane':97,'Physics|Motion in a Straight Line':12},
    'bank_files':names,'new_questions':9,'new_ordered_choices':36,'printed_key_cells':9,
    'held_source_questions':gate.HELD,'figure_assignments':0,'figure_files':{},
    'local_preview_passed':True,'source_review_file':'data/'+review,'production_verified':False,
    'scope':'Kinematics Exercise I PDF p.3 Q12–20 only; Q21 zero-distance ratio undefined and held along with Q22–207, Exercises II/III.'}
 (D/manifest).write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Kinematics I Q12–20: eight straight-line, one planar, no diagrams; Q21 held')
if __name__=='__main__':main()
