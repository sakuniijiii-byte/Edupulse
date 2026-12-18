#!/usr/bin/env python3
"""Independent transcription of rendered SHM Exercise III answer grid, PDF p.17."""
PDF='EXERCISE - SHM  (1).pdf'
GRID_ROWS=['3 3 3 1 4 4 3 1 3 1 4 4 1 4 2','1 3 3 3']
PRINTED_KEYS=[int(v) for row in GRID_ROWS for v in row.split()]
assert len(PRINTED_KEYS)==19
