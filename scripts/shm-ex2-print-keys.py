#!/usr/bin/env python3
"""Independent transcription of SHM Exercise II printed grid, rendered PDF p.14."""
PDF='EXERCISE - SHM  (1).pdf'
GRID_ROWS=['3 2 1 1 2 2 2 2 2 4 4 4 4 2 3','2 4 1 4 3 1 2 3 3']
PRINTED_KEYS=[int(v) for row in GRID_ROWS for v in row.split()]
assert len(PRINTED_KEYS)==24
