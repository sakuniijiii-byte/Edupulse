#!/usr/bin/env python3
"""Independent transcription of rendered Kinematics Exercise III answer grid, PDF p.30."""
PDF='EXERCISE - KINEMATICS (1).pdf'
GRID_ROWS=['2 1 2 3 3 2 2 2 2 1 1 1 2 3 1','3 4 1 4 1 3 3 2 4 4']
PRINTED_KEYS=[int(v) for row in GRID_ROWS for v in row.split()]
assert len(PRINTED_KEYS)==25
