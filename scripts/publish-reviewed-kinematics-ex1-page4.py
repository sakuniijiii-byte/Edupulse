#!/usr/bin/env python3
"""One-shot Kinematics I PDF p.4 publisher: Q22–33; Q21 held."""
import importlib.util,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';OUT=R/'.cache/new-physics-review/kinematics-ex1-page4-preview'
spec=importlib.util.spec_from_file_location('kinematics_p4_gate',R/'scripts/test-kinematics-ex1-page4-published.py')
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)
def main():
 gate.verify(staged=True)  # Complete source/preview/collision gate before first copy. Never rerun.
 name=gate.FILE;review='pdf-kinematics-ex1-page4-source-review.json';manifest='pdf-kinematics-ex1-page4-chapter-manifest.json'
 assert all(not (D/file).exists() for file in (name,review,manifest)),'Already published; do not rerun'
 a=json.loads((OUT/'source-audit.json').read_text())
 shutil.copyfile(OUT/'data'/name,D/name)
 a.update(status='LOCALLY PUBLISHED KINEMATICS I Q22–33; Q21 HELD; PRODUCTION NOT VERIFIED',
          local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=12)
 (D/review).write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
 m={'source_pdf':gate.PDF,'source_sha256':gate.PDF_SHA,
    'chapter_counts':{'Physics|Motion in a Plane':97,'Physics|Motion in a Straight Line':24},
    'bank_files':[name],'new_questions':12,'new_ordered_choices':48,'printed_key_cells':12,
    'held_source_questions':gate.HELD,'figure_assignments':0,'figure_files':{},
    'local_preview_passed':True,'source_review_file':'data/'+review,'production_verified':False,
    'scope':'Kinematics I PDF p.4 Q22–33 only; Q21 zero-distance ratio held; Q34–207 and Exercises II/III held.'}
 (D/manifest).write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Kinematics I Q22–33: twelve straight-line cards; Q21 held')
if __name__=='__main__':main()
