#!/usr/bin/env python3
"""Guard a 200-cell UNPUBLISHED queue against accidental promotion or mutation."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];P=R/'review-assets/new-physics-200-batch/queue.json'
spec=importlib.util.spec_from_file_location('physics_200_print_keys',R/'scripts/new-physics-200-print-keys.py')
grid=importlib.util.module_from_spec(spec);spec.loader.exec_module(grid)
EXPECTED='f50b60ef6fba8d51d0ebce226742c2c589218eed0f5c5a1ec5264aeee8fb3b13'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 q=json.loads(P.read_text());rows=q['rows']
 assert q['status'].startswith('MIXED DRAFT SNAPSHOT / CANONICAL RELEASES LINKED SEPARATELY / NOT A PRACTICE BANK')
 assert q['counts']=={'candidate_questions':200,'source_pdfs':2,'per_pdf':100,
                     'printed_keys_reviewed':200,'canonical_source_reviewed':179,
                     'canonical_locally_published_in_queue':179,'canonical_locally_published_outside_queue':1903,
                     'held_in_queue':21,'drafts_not_approved':200}
 assert len(rows)==len({r['review_id'] for r in rows})==200
 assert sum('math_or_units_to_compare' in r['risk_hints_not_exhaustive'] for r in rows)==75
 assert sum('context_reference_to_compare' in r['risk_hints_not_exhaustive'] for r in rows)==22
 assert sha(json.dumps(rows,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==EXPECTED
 assert len(q['sources'])==2 and [(s['pdf'],s['candidate_cells']) for s in q['sources']]==[
    ('EXERCISE- WAVE OPTICS (1).pdf',100),('EXERCISE- THERMAL PHYSICS (1).pdf',100)]
 intake=json.loads((R/'data/pdf-new-physics-intake.json').read_text())
 for source in q['sources']:
  known=next(s for s in intake['sources'] if s['source_pdf']==source['pdf'])
  assert known['sha256']==source['sha256']
  sec=next(x for x in known['sections'] if x['exercise']=='ex1')
  assert source['printed_key_pdf_page']==sec['printed_key_pdf_page']
  part=[r for r in rows if r['source_pdf']==source['pdf']]
  assert len(part)==100 and len({r['printed_number_candidate'] for r in part})==100
  assert len({r['publisher_code_candidate'] for r in part})==100
  for r in part:
   n=r['printed_number_candidate'];assert r['source_sha256']==source['sha256']
   assert r['answer_grid_pdf_page']==source['printed_key_pdf_page']
   assert r['first_pdf_page']<=r['code_pdf_page'] and r['code_pdf_page'] in source['question_pages']
   assert r['exercise']=='ex1' and r['key_text_layer_candidate']==sec['text_layer_key_candidate'][n-1]==grid.PRINTED_KEYS[source['pdf']][n-1]
   assert r['key_text_layer_candidate'] in (1,2,3,4) and r['stem_draft']
   assert r['key_independently_read_from_print'] is True
   assert len(r['ordered_choices_draft'])==len(set(r['ordered_choices_draft']))==4
   assert all(r['ordered_choices_draft'])
   for flag in ('stem_and_choices_compared_to_rendered_source',
                'figures_and_math_reviewed','scientific_answer_verified','topic_assigned','duplicate_reviewed','published'):
    assert r[flag] is False,(n,flag)
 index=R/'data/practice-bank-index.json';live=json.loads(index.read_text())
 # The queue pins the catalog *at regeneration*. Later, unrelated reviewed
 # chapters may add banks; reconstruct the historical snapshot instead of
 # forcing a live Practice catalog to stay permanently at 546 files.
 historical=json.loads(index.read_text())
 later='biology-animal-kingdom-dr-ali-ex1.json'
 if later in historical['files']:
  historical['files'].remove(later)
  historical['chapterCounts']['Biology|Animal Kingdom']-=190
 for name,count,chapter in [('biology-morphology-and-anatomy-of-flowering-plants-dr-ali-ex1.json',207,'Biology|Morphology and Anatomy of Flowering Plants'),
                            ('biology-morphology-and-anatomy-of-flowering-plants-dr-ali-ex1b.json',208,'Biology|Morphology and Anatomy of Flowering Plants'),
                            ('biology-structural-organisation-in-animals-dr-ali-ex1b.json',359,'Biology|Structural Organisation in Animals'),
                            ('biology-cell-the-unit-of-life-dr-ali-ex1b.json',311,'Biology|Cell: The Unit of Life'),
                            ('biology-cell-cycle-and-cell-division-dr-ali-ex1b.json',261,'Biology|Cell Cycle and Cell Division'),
    ('biology-biomolecules-dr-ali-ex1b.json',236,'Biology|Biomolecules'),
                            ('biology-microbes-in-human-welfare-dr-ali-ex1.json',26,'Biology|Microbes in Human Welfare'),
                            ('biology-microbes-in-human-welfare-dr-ali-ex1b.json',48,'Biology|Microbes in Human Welfare'),
                            ('biology-reproduction-in-organisms-dr-ali-ex1.json',45,'Biology|Reproduction in Organisms'),
                            ('biology-sexual-reproduction-in-flowering-plants-dr-ali-ex1.json',158,'Biology|Sexual Reproduction in Flowering Plants'),
                            ('biology-human-reproduction-dr-ali-ex1.json',172,'Biology|Human Reproduction'),
                            ('biology-reproductive-health-dr-ali-ex1.json',63,'Biology|Reproductive Health'),
                            ('biology-principles-of-inheritance-and-variation-dr-ali-ex1.json',207,'Biology|Principles of Inheritance and Variation'),
                            ('biology-molecular-basis-of-inheritance-dr-ali-ex1.json',288,'Biology|Molecular Basis of Inheritance'),
                            ('biology-evolution-dr-ali-ex1.json',189,'Biology|Evolution'),
                            ('biology-human-health-and-disease-dr-ali-ex1.json',180,'Biology|Human Health and Disease'),
                            ('biology-strategies-for-enhancement-in-food-production-dr-ali-ex1.json',19,'Biology|Strategies for Enhancement in Food Production'),
                            ('biology-biotechnology-principles-and-processes-dr-ali-ex1.json',138,'Biology|Biotechnology: Principles and Processes'),
                            ('biology-biotechnology-and-its-applications-dr-ali-ex1.json',133,'Biology|Biotechnology and its Applications'),
                            ('biology-organisms-and-populations-dr-ali-ex1.json',135,'Biology|Organisms and Populations'),
                            ('biology-ecosystem-dr-ali-ex1.json',166,'Biology|Ecosystem'),
                            ('biology-biodiversity-and-conservation-dr-ali-ex1.json',71,'Biology|Biodiversity and Conservation'),
                            ('biology-environmental-issues-dr-ali-ex1.json',75,'Biology|Environmental Issues')]:
  historical['files'].remove(name)
  historical['chapterCounts'][chapter]-=count
  if historical['chapterCounts'][chapter]==0:del historical['chapterCounts'][chapter]
 historical['files'].remove('biology-transport-in-plants-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Transport in Plants']-=213
 # Mineral Nutrition was added after the frozen Physics queue snapshot too.
 historical['files'].remove('biology-mineral-nutrition-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Mineral Nutrition']-=161
 # The later Photosynthesis review joins an existing Allen chapter, so subtract
 # only its reviewed Dr. Ali cards when reconstructing the frozen snapshot.
 historical['files'].remove('biology-photosynthesis-in-plants-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Photosynthesis in Plants']-=235
 # Respiration joins an existing Allen chapter too.
 historical['files'].remove('biology-respiration-in-plants-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Respiration in Plants']-=145
 # Plant Growth joins the existing Allen chapter; keep the frozen snapshot.
 historical['files'].remove('biology-plant-growth-and-development-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Plant Growth and Development']-=157
 historical['files'].remove('biology-digestion-and-absorption-dr-ali-ex1b.json')
 del historical['chapterCounts']['Biology|Digestion and Absorption']
 # Breathing joins an existing Allen chapter after the frozen snapshot.
 historical['files'].remove('biology-breathing-and-exchange-of-gases-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Breathing and Exchange of Gases']-=160
 # Body Fluids joins existing Allen cards after the frozen Physics snapshot.
 historical['files'].remove('biology-body-fluids-and-circulation-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Body Fluids and Circulation']-=216
 # First source-verified Excretion batch postdates the frozen Physics snapshot.
 historical['files'].remove('biology-excretory-products-and-their-elimination-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Excretory Products and their Elimination']-=211
 # Locomotion source-reviewed start postdates the frozen snapshot.
 historical['files'].remove('biology-locomotion-and-movement-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Locomotion and Movement']-=166
 historical['files'].remove('biology-neural-control-and-coordination-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Neural Control and Coordination']-=202
 historical['files'].remove('biology-chemical-coordination-and-integration-dr-ali-ex1b.json')
 historical['chapterCounts']['Biology|Chemical Coordination and Integration']-=175
 # First XI Full Syllabus Test I source-routed cells postdate the frozen snapshot.
 for file in ('biology-digestion-and-absorption-dr-ali-v1-full-test1-q1-15.json',
              'biology-biomolecules-dr-ali-v1-full-test1-q1-15.json',
              'biology-diversity-in-the-living-world-dr-ali-v1-full-test1-q1-15.json',
              'biology-morphology-and-anatomy-of-flowering-plants-dr-ali-v1-full-test1-q1-15.json',
              'biology-sexual-reproduction-in-flowering-plants-dr-ali-v1-full-test1-q16-30.json',
              'biology-mineral-nutrition-dr-ali-v1-full-test1-q31-52.json',
              'biology-photosynthesis-in-plants-dr-ali-v1-full-test1-q31-52.json',
              'biology-biotechnology-and-its-applications-dr-ali-v1-full-test1-q53-90.json',
              'biology-cell-cycle-and-cell-division-dr-ali-v1-full-test1-q53-90.json',
              'biology-chemical-coordination-and-integration-dr-ali-v1-full-test1-q53-90.json',
              'biology-human-reproduction-dr-ali-v1-full-test1-q53-90.json',
              'biology-molecular-basis-of-inheritance-dr-ali-v1-full-test1-q53-90.json',
              'biology-organisms-and-populations-dr-ali-v1-full-test1-q53-90.json',
              'biology-strategies-for-enhancement-in-food-production-dr-ali-v1-full-test1-q53-90.json',
              'biology-transport-in-plants-dr-ali-v1-full-test1-q53-90.json',
              'biology-diversity-in-the-living-world-dr-ali-v1-full-test2-q1-10.json',
              'biology-morphology-and-anatomy-of-flowering-plants-dr-ali-v1-full-test2-q11-26.json',
              'biology-respiration-in-plants-dr-ali-v1-full-test2-q11-26.json',
              'biology-cell-cycle-and-cell-division-dr-ali-v1-full-test2-q11-26.json',
              'biology-transport-in-plants-dr-ali-v1-full-test2-q27-38.json',
              'biology-mineral-nutrition-dr-ali-v1-full-test2-q27-38.json',
              'biology-photosynthesis-in-plants-dr-ali-v1-full-test2-q27-38.json',
              'biology-plant-growth-and-development-dr-ali-v1-full-test2-q39-48.json',
              'biology-structural-organisation-in-animals-dr-ali-v1-full-test2-q39-48.json',
              'biology-animal-kingdom-dr-ali-v1-full-test2-q39-48.json',
              'biology-excretory-products-and-their-elimination-dr-ali-v1-full-test2-q49-68.json',
              'biology-body-fluids-and-circulation-dr-ali-v1-full-test2-q49-68.json',
              'biology-digestion-and-absorption-dr-ali-v1-full-test2-q49-68.json',
              'biology-biomolecules-dr-ali-v1-full-test2-q49-68.json',
              'biology-locomotion-and-movement-dr-ali-v1-full-test2-q49-68.json',
              'biology-neural-control-and-coordination-dr-ali-v1-full-test2-q69-90.json',
              'biology-chemical-coordination-and-integration-dr-ali-v1-full-test2-q69-90.json',
              'biology-breathing-and-exchange-of-gases-dr-ali-v1-full-test2-q69-90.json',
              'biology-diversity-in-the-living-world-dr-ali-v1-full-test3-q1-16.json',
              'biology-morphology-and-anatomy-of-flowering-plants-dr-ali-v1-full-test3-q17-26.json',
              'biology-structural-organisation-in-animals-dr-ali-v1-full-test3-q17-26.json',
              'biology-principles-of-inheritance-and-variation-dr-ali-v1-full-test3-q17-26.json',
              'biology-structural-organisation-in-animals-dr-ali-v1-full-test3-q27-40.json',
              'biology-biomolecules-dr-ali-v1-full-test3-q27-40.json',
              'biology-cell-cycle-and-cell-division-dr-ali-v1-full-test3-q27-40.json',
              'biology-cell-the-unit-of-life-dr-ali-v1-full-test3-q27-40.json',
              'biology-principles-of-inheritance-and-variation-dr-ali-v1-full-test3-q27-40.json',
              'biology-transport-in-plants-dr-ali-v1-full-test3-q41-53.json',
              'biology-mineral-nutrition-dr-ali-v1-full-test3-q41-53.json',
              'biology-photosynthesis-in-plants-dr-ali-v1-full-test3-q41-53.json',
              'biology-respiration-in-plants-dr-ali-v1-full-test3-q54-90.json',
              'biology-plant-growth-and-development-dr-ali-v1-full-test3-q54-90.json',
              'biology-digestion-and-absorption-dr-ali-v1-full-test3-q54-90.json',
              'biology-excretory-products-and-their-elimination-dr-ali-v1-full-test3-q54-90.json',
              'biology-neural-control-and-coordination-dr-ali-v1-full-test3-q54-90.json'):
  historical['files'].remove(file)
 # Digestion count was deleted above with its only pre-test source bank.
 for ch, n in (('Biomolecules',1),
               ('Diversity in the Living World',50),('Morphology and Anatomy of Flowering Plants',28),
               ('Cell Cycle and Cell Division',10),('Molecular Basis of Inheritance',1),
               ('Chemical Coordination and Integration',3),('Human Reproduction',1),
               ('Biotechnology and its Applications',1),
               ('Strategies for Enhancement in Food Production',1),('Organisms and Populations',1),
               ('Photosynthesis in Plants',6),('Respiration in Plants',5),
               ('Plant Growth and Development',9),('Structural Organisation in Animals',8),('Animal Kingdom',22),
               ('Excretory Products and their Elimination',11),('Body Fluids and Circulation',3),
               ('Biomolecules',6),('Locomotion and Movement',1),
               ('Neural Control and Coordination',17),('Chemical Coordination and Integration',3),
               ('Breathing and Exchange of Gases',3),
               ('Transport in Plants',6),('Mineral Nutrition',6),
               ('Sexual Reproduction in Flowering Plants',3),('Principles of Inheritance and Variation',2),('Cell: The Unit of Life',5)):
  historical['chapterCounts']['Biology|'+ch]-=n
  if historical['chapterCounts']['Biology|'+ch]==0:
   del historical['chapterCounts']['Biology|'+ch]
 # Reconstruct the frozen catalog before the legacy Living World withdrawals.
 # Five duplicate NCERT-label rows are separately withdrawn; five corrected figure cards were restored, leaving 54 catalog cells changed.
 # Restore seventeen further indexed Plant Kingdom cells withdrawn after this snapshot.
 historical['chapterCounts']['Biology|Diversity in the Living World']+=71
 # MedZenith PYQ banks postdate the frozen snapshot too: remove them and
 # subtract their net chapter-count contributions (current minus pre-PYQ).
 _pyq_delta={'Chemistry|Biomolecules': 197, 'Chemistry|Chemical and Ionic Equilibrium': 195, 'Chemistry|Chemical Bonding': 248, 'Chemistry|Chemical Kinetics': 136, 'Chemistry|Chemical Thermodynamics': 136, 'Chemistry|Coordination Compounds': 300, 'Chemistry|d- and f-Block Elements': 212, 'Chemistry|Electrochemistry and Redox Reactions': 197, 'Chemistry|Haloalkanes and Haloarenes': 186, 'Chemistry|Hydrocarbons': 160, 'Chemistry|Nitrogen-Containing Compounds': 230, 'Chemistry|p-Block Elements': 262, 'Chemistry|Solutions': 124, 'Chemistry|Some Basic Concepts of Chemistry': 133, 'Chemistry|Structure of Atom': 172, 'Physics|Alternating Current': 143, 'Physics|Basic Mathematics and Vectors': 29, 'Physics|Current Electricity': 297, 'Physics|Dual Nature of Radiation and Matter': 204, 'Physics|Electromagnetic Induction': 109, 'Physics|Electromagnetic Waves': 164, 'Physics|Gravitation': 196, 'Physics|Kinetic Theory of Gases': 148, 'Physics|Laws of Motion': 135, 'Physics|Mechanical Properties of Fluids': 150, 'Physics|Mechanical Properties of Solids': 79, 'Physics|Motion in a Plane': 81, 'Physics|Rotational Motion': 298, 'Physics|Thermal Properties of Matter': 92, 'Physics|Thermodynamics': 194, 'Physics|Units and Measurements': 254, 'Physics|Wave Optics': 150, 'Physics|Waves': 128, 'Physics|Work, Energy and Power': 118, 'Chemistry|Classification of Elements and Periodicity': 175, 'Chemistry|General Organic Chemistry': 296, 'Chemistry|Oxygen-Containing Compounds': 453, 'Chemistry|Principles Related to Practical Chemistry': 155, 'Physics|Atoms': 183, 'Physics|Electric Charges and Fields': 249, 'Physics|Electrostatic Potential and Capacitance': 132, 'Physics|Magnetism and Matter': 72, 'Physics|Moving Charges and Magnetism': 210, 'Physics|Nuclei': 74, 'Physics|Oscillations': 145, 'Physics|Ray Optics and Optical Instruments': 214, 'Physics|Semiconductor Electronics': 225}
 for _f in [x for x in historical['files'] if x.endswith('-pyq.json')]:
  _b=json.loads((R/'data'/_f).read_text()); _ch=f"{_b['subject']}|{_b['chapter']}"
  historical['files'].remove(_f); historical['chapterCounts'][_ch]-=_pyq_delta[_ch]
  if historical['chapterCounts'][_ch]==0:del historical['chapterCounts'][_ch]
 # NK Sharma Masterclass banks (all 32 chapters), HC Verma banks and two
 # legacy Biology ex1 banks postdate the frozen snapshot too: remove them
 # and subtract their net chapter-count contributions (recon minus frozen).
 _post_delta={ 'Biology|Animal Kingdom': 159, 'Biology|Biodiversity and Conservation': 96, 'Biology|Biological Classification': 157, 'Biology|Biomolecules': 120, 'Biology|Biotechnology and its Applications': 66, 'Biology|Biotechnology: Principles and Processes': 95, 'Biology|Body Fluids and Circulation': 155, 'Biology|Breathing and Exchange of Gases': 114, 'Biology|Cell Cycle and Cell Division': 105, 'Biology|Cell: The Unit of Life': 115, 'Biology|Chemical Coordination and Integration': 123, 'Biology|Diversity in the Living World': 41, 'Biology|Ecosystem': 76, 'Biology|Evolution': 124, 'Biology|Excretory Products and their Elimination': 131, 'Biology|Human Health and Disease': 155, 'Biology|Human Reproduction': 121, 'Biology|Locomotion and Movement': 113, 'Biology|Microbes in Human Welfare': 78, 'Biology|Molecular Basis of Inheritance': 227, 'Biology|Morphology and Anatomy of Flowering Plants': 211, 'Biology|Neural Control and Coordination': 72, 'Biology|Organisms and Populations': 101, 'Biology|Photosynthesis in Plants': 132, 'Biology|Plant Growth and Development': 93, 'Biology|Plant Kingdom': 130, 'Biology|Principles of Inheritance and Variation': 96, 'Biology|Reproductive Health': 84, 'Biology|Respiration in Plants': 101, 'Biology|Sexual Reproduction in Flowering Plants': 149, 'Biology|Structural Organisation in Animals': 192, 'Physics|Alternating Current': 57, 'Physics|Atoms': 85, 'Physics|Current Electricity': 189, 'Physics|Dual Nature of Radiation and Matter': 190, 'Physics|Electric Charges and Fields': 157, 'Physics|Electromagnetic Induction': 141, 'Physics|Electromagnetic Waves': 32, 'Physics|Electrostatic Potential and Capacitance': 97, 'Physics|Kinetic Theory of Gases': 109, 'Physics|Magnetism and Matter': 93, 'Physics|Moving Charges and Magnetism': 170, 'Physics|Nuclei': 100, 'Physics|Relativity': 52, 'Physics|Semiconductor Electronics': 69, 'Physics|Thermal Properties of Matter': 201, 'Physics|Thermodynamics': 128 }
 _post_files=[x for x in historical['files'] if x.endswith('-nksharma.json') or '-hc-verma-' in x or x in ('biology-biological-classification-ex1.json','biology-plant-kingdom-ex1.json')]
 assert len(_post_files)==97
 for _f in _post_files: historical['files'].remove(_f)
 for _ch,_d in _post_delta.items():
  historical['chapterCounts'][_ch]-=_d
  if historical['chapterCounts'][_ch]==0:del historical['chapterCounts'][_ch]
 # Pikachu Books (PW) banks postdate the frozen snapshot too: remove them
 # and subtract their net chapter-count contributions (recon minus frozen).
 _pk_delta={ 'Biology|Animal Kingdom': 1026, 'Biology|Biodiversity and Conservation': 643, 'Biology|Biological Classification': 796, 'Biology|Biomolecules': 844, 'Biology|Biotechnology and its Applications': 729, 'Biology|Biotechnology: Principles and Processes': 911, 'Biology|Body Fluids and Circulation': 839, 'Biology|Breathing and Exchange of Gases': 709, 'Biology|Cell Cycle and Cell Division': 708, 'Biology|Cell: The Unit of Life': 907, 'Biology|Chemical Coordination and Integration': 821, 'Biology|Diversity in the Living World': 511, 'Biology|Ecosystem': 541, 'Biology|Environmental Issues': 40, 'Biology|Evolution': 1026, 'Biology|Excretory Products and their Elimination': 747, 'Biology|How Do Organisms Reproduce?': 37, 'Biology|Human Health and Disease': 989, 'Biology|Human Reproduction': 928, 'Biology|Life Processes': 58, 'Biology|Locomotion and Movement': 717, 'Biology|Microbes in Human Welfare': 612, 'Biology|Molecular Basis of Inheritance': 1125, 'Biology|Morphology and Anatomy of Flowering Plants': 1313, 'Biology|Natural Resources': 77, 'Biology|Neural Control and Coordination': 579, 'Biology|Organisms and Populations': 620, 'Biology|Photosynthesis in Plants': 850, 'Biology|Plant Growth and Development': 611, 'Biology|Plant Kingdom': 726, 'Biology|Principles of Inheritance and Variation': 1115, 'Biology|Reproductive Health': 734, 'Biology|Respiration in Plants': 626, 'Biology|Sexual Reproduction in Flowering Plants': 862, 'Biology|Strategies for Enhancement in Food Production': 52, 'Biology|Structural Organisation in Animals': 730, 'Biology|Sustainable Management of Natural': 37, 'Chemistry|Acids, Bases and Salts': 40, 'Chemistry|Biomolecules': 1137, 'Chemistry|Carbon and its Compounds': 39, 'Chemistry|Chemical Bonding': 1380, 'Chemistry|Chemical Kinetics': 1134, 'Chemistry|Chemical Reactions and Equations': 39, 'Chemistry|Chemical Thermodynamics': 1059, 'Chemistry|Chemical and Ionic Equilibrium': 1486, 'Chemistry|Chemistry in Everyday Life': 162, 'Chemistry|Classification of Elements and Periodicity': 1009, 'Chemistry|Coordination Compounds': 1381, 'Chemistry|Electrochemistry and Redox Reactions': 1978, 'Chemistry|Environmental Chemistry': 148, 'Chemistry|General Organic Chemistry': 2192, 'Chemistry|General Principles and Processes of Isolation of Metals': 217, 'Chemistry|Haloalkanes and Haloarenes': 1138, 'Chemistry|Heating Effects': 37, 'Chemistry|Hydrocarbons': 1516, 'Chemistry|Hydrogen': 119, 'Chemistry|Is Matter Around us Pure?': 49, 'Chemistry|Matter in Our Surroundings': 40, 'Chemistry|Metals and Non-metals': 40, 'Chemistry|Nitrogen-Containing Compounds': 1182, 'Chemistry|Nuclear Chemistry': 100, 'Chemistry|Oxygen-Containing Compounds': 2500, 'Chemistry|Polymers': 165, 'Chemistry|Principles Related to Practical Chemistry': 661, 'Chemistry|Purification and Characterisation': 268, 'Chemistry|S-block Elements': 197, 'Chemistry|Solutions': 1163, 'Chemistry|Some Basic Concepts of Chemistry': 906, 'Chemistry|States of Matter': 168, 'Chemistry|Structure of Atom': 1118, 'Chemistry|Surface Chemistry': 162, 'Chemistry|The Solid State': 177, 'Chemistry|d- and f-Block Elements': 1350, 'Chemistry|p-Block Elements': 1577, 'Physics|Alternating Current': 868, 'Physics|Atoms': 715, 'Physics|Basic Mathematics and Vectors': 677, 'Physics|Current Electricity': 1374, 'Physics|Dual Nature of Radiation and Matter': 997, 'Physics|Electric Charges and Fields': 872, 'Physics|Electromagnetic Induction': 738, 'Physics|Electromagnetic Waves': 707, 'Physics|Electrostatic Potential and Capacitance': 1125, 'Physics|Gravitation': 1025, 'Physics|Kinetic Theory of Gases': 661, 'Physics|Laws of Motion': 1163, 'Physics|Magnetism and Matter': 580, 'Physics|Mechanical Properties of Fluids': 855, 'Physics|Mechanical Properties of Solids': 611, 'Physics|Motion in a Plane': 1192, 'Physics|Motion in a Straight Line': 994, 'Physics|Moving Charges and Magnetism': 1040, 'Physics|Nuclei': 733, 'Physics|Oscillations': 832, 'Physics|Ray Optics and Optical Instruments': 1371, 'Physics|Rotational Motion': 1436, 'Physics|Semiconductor Electronics': 765, 'Physics|Thermal Properties of Matter': 770, 'Physics|Thermodynamics': 967, 'Physics|Units and Measurements': 1206, 'Physics|Wave Optics': 786, 'Physics|Waves': 946, 'Physics|Work, Energy and Power': 1010 }
 _pk_files=[x for x in historical['files'] if x.endswith('-pikachu.json')]
 assert len(_pk_files)==103
 for _f in _pk_files: historical['files'].remove(_f)
 for _ch,_d in _pk_delta.items():
  historical['chapterCounts'][_ch]-=_d
  if historical['chapterCounts'][_ch]==0:del historical['chapterCounts'][_ch]
 assert len(historical['files'])==546
 assert sha((json.dumps(historical,indent=2)+'\n').encode())==q['practice_bank_index_sha256_at_regeneration']
 names=['physics-wave-optics-allen-pdf-wave-optics-ex1z01.json','physics-wave-optics-allen-pdf-wave-optics-ex1z02.json','physics-wave-optics-allen-pdf-wave-optics-ex1z03.json','physics-wave-optics-allen-pdf-wave-optics-ex1z04.json','physics-wave-optics-allen-pdf-wave-optics-ex1z05.json','physics-wave-optics-allen-pdf-wave-optics-ex1z06.json']
 assert all(live['files'].count(name)==1 for name in names)
 assert live['chapterCounts']['Physics|Wave Optics']==1085
 thermname='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z01.json'
 assert live['files'].count(thermname)==1
 assert live['chapterCounts']['Physics|Thermal Properties of Matter']==1188
 assert live['chapterCounts']['Physics|Kinetic Theory of Gases']==1010
 assert live['chapterCounts']['Physics|Thermodynamics']==1374
 released={x['no']:(name,x) for name in names for x in json.loads((R/'data'/name).read_text())['questions']}
 wave=[r for r in rows if r['source_pdf']=='EXERCISE- WAVE OPTICS (1).pdf']
 assert len(wave)==100 and sum('canonical_release' in r for r in wave)==88
 assert sum('held_source_dispute' in r for r in wave)==12
 assert all(('canonical_release' in r)^('held_source_dispute' in r) for r in wave)
 for r in wave:
  n=r['printed_number_candidate']
  if n in released:
   name,qcard=released[n]
   review=('pdf-wave-optics-ex1-pages2-3-source-review.json' if n<28 else
           'pdf-wave-optics-ex1-page4-source-review.json' if n<43 else
           'pdf-wave-optics-ex1-pages5-6-source-review.json' if n<65 else
           'pdf-wave-optics-ex1-page7-source-review.json' if n<75 else
           'pdf-wave-optics-ex1-pages8-9-source-review.json' if n<101 else
           'pdf-wave-optics-ex1-pages10-11-source-review.json')
   assert r['canonical_release']=={'bank_file':name,'source_review_file':review,
    'question_id':qcard['id'],'local_published':True,'public_production_verified':False}
  elif n in (5,11,44,47,50,53,59,64,81,82,85,105):assert r['held_source_dispute']
  else:assert 'canonical_release' not in r and 'held_source_dispute' not in r
 thermnames=[thermname,'physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z02.json','physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z03.json','physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z04.json','physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z05.json','physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z06.json','physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z07.json','physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z08.json','physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z09.json','physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z10.json','physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z01.json','physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z02.json','physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z03.json','physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z04.json','physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z05.json','physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z06.json','physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z07.json','physics-thermodynamics-allen-pdf-thermal-ex1z01.json','physics-thermodynamics-allen-pdf-thermal-ex1z02.json','physics-thermodynamics-allen-pdf-thermal-ex1z03.json','physics-thermodynamics-allen-pdf-thermal-ex1z04.json','physics-thermodynamics-allen-pdf-thermal-ex1z05.json','physics-thermodynamics-allen-pdf-thermal-ex1z06.json']
 thermal_released={x['no']:(name,x) for name in thermnames for x in json.loads((R/'data'/name).read_text())['questions']}
 thermal=[r for r in rows if r['source_pdf']=='EXERCISE- THERMAL PHYSICS (1).pdf']
 assert len(thermal)==100 and sum('canonical_release' in r for r in thermal)==91
 assert sum('held_source_dispute' in r for r in thermal)==9
 for r in thermal:
  n=r['printed_number_candidate']
  if n in thermal_released:
   name,card=thermal_released[n]
   review=(f'pdf-thermal-physics-ex1-page{2 if n<=8 else 3 if n<=18 else 4 if n<=28 else 5}-source-review.json'
           if n<=36 else 'pdf-thermal-physics-ex1-pages6-7-source-review.json' if n<=57 else 'pdf-thermal-physics-ex1-page8-source-review.json' if n<=68 else 'pdf-thermal-physics-ex1-page9-source-review.json' if n<=80 else 'pdf-thermal-physics-ex1-page10-source-review.json' if n<=90 else 'pdf-thermal-physics-ex1-page11-source-review.json' if n<=102 else 'pdf-thermal-physics-ex1-page12-source-review.json' if n<=113 else 'pdf-thermal-physics-ex1-page13-source-review.json' if n<=125 else 'pdf-thermal-physics-ex1-page14-source-review.json' if n<=137 else 'pdf-thermal-physics-ex1-page15-source-review.json' if n<=151 else 'pdf-thermal-physics-ex1-page16-source-review.json' if n<=163 else 'pdf-thermal-physics-ex1-page17-source-review.json' if n<=177 else 'pdf-thermal-physics-ex1-page18-source-review.json' if n<=190 else 'pdf-thermal-physics-ex1-page19-source-review.json' if n<=199 else 'pdf-thermal-physics-ex1-page20-source-review.json' if n<=207 else 'pdf-thermal-physics-ex1-page21-source-review.json' if n<=218 else 'pdf-thermal-physics-ex1-page22-source-review.json')
   assert r['canonical_release']=={'bank_file':name,'source_review_file':review,
    'question_id':card['id'],'local_published':True,'public_production_verified':False}
  elif n in (14,41,42,43,48,68,70,111,125):assert r['held_source_dispute']
  else:assert 'canonical_release' not in r and 'held_source_dispute' not in r
 print('PASS 200 draft snapshots (never promoted); 179 linked canonical releases, 1903 other releases at queue regeneration, 21 selected cells held; live Practice totals are in the index; public production unverified')
if __name__=='__main__':main()
