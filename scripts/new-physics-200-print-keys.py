#!/usr/bin/env python3
"""Independent reading of the two *rendered* Exercise I answer-grid images.

Wave Optics: PDF p.11 / printed p.97, grid rows Q1–120.
Thermal Physics: PDF p.25 / printed p.97, grid rows Q1–135.
These keys are only one part of review: stems, ordered choices, math, figures,
science and chapter assignment are still NOT approved for live Practice.
"""
GRID_ROWS={
 'EXERCISE- WAVE OPTICS (1).pdf':[
  '4 4 4 3 4 3 1 1 3 4 3 1 4 1 3',       # Q1–15
  '3 4 3 2 1 3 3 2 4 1 3 4 4 4 4',       # Q16–30
  '3 4 4 2 2 1 2 3 3 2 4 1 2 2 3',       # Q31–45
  '4 3 4 4 3 4 2 3 2 2 4 2 1 2 4',       # Q46–60
  '1 1 1 2 3 1 3 3 2 3 4 3 4 3 1',       # Q61–75
  '2 1 3 2 4 2 3 2 4 4 2 1 1 4 3',       # Q76–90
  '1 3 2 2 1 3 3 2 4 1 2 1 4 2 2',       # Q91–105
  '1 3 4 3 4 4 3 1 1 3 2 4 1 4 3'],      # Q106–120
 'EXERCISE- THERMAL PHYSICS (1).pdf':[
  '1 1 1 2 4 4 3 1 2 2 1 4 1 3 1',       # Q1–15
  '1 1 1 4 2 4 1 3 3 4 3 1 4 4 3',       # Q16–30
  '1 3 3 2 2 3 1 1 2 4 4 2 1 3 2',       # Q31–45
  '2 2 4 2 3 1 1 2 2 4 3 1 3 3 3',       # Q46–60
  '3 4 4 3 4 2 3 3 3 2 3 1 3 1 3',       # Q61–75
  '4 2 2 2 2 4 3 1 2 2 1 3 2 4 2',       # Q76–90
  '3 3 2 4 2 4 3 3 1 3 1 3 1 1 1',       # Q91–105
  '1 1 4 4 4 3 1 3 2 3 3 2 3 2 4',       # Q106–120
  '4 3 4 3 4 3 4 4 2 1 3 3 2 1 3'],      # Q121–135
}
PRINTED_KEYS={name:[int(x) for row in rows for x in row.split()] for name,rows in GRID_ROWS.items()}
for name,rows in GRID_ROWS.items():
 assert all(len(row.split())==15 for row in rows),name
 assert all(1<=k<=4 for k in PRINTED_KEYS[name]),name
