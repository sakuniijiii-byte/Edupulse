#!/usr/bin/env python3
"""Independent transcription of rendered Kinematics Exercise II answer grid, PDF p.27."""
PDF='EXERCISE - KINEMATICS (1).pdf'
GRID_ROWS=['1 4 1 1 2 3 2 2 2 1 3 4 1 2 1',
           '2 2 4 4 2 4 3 2 1 3 2 4 1 1 2','2 2 4 1 4']
PRINTED_KEYS=[int(v) for row in GRID_ROWS for v in row.split()]
assert len(PRINTED_KEYS)==35
