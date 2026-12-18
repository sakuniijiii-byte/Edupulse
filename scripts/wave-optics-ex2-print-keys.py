#!/usr/bin/env python3
"""Independently read from the rendered Exercise II answer grid, PDF p.15."""
PDF='EXERCISE- WAVE OPTICS (1).pdf'
GRID_ROWS=['3 4 4 4 4 2 4 4 4 2 3 2 2 2 3',
           '2 3 2 4 4 1 4 3 2 3 4 2 3 3 2','2']
PRINTED_KEYS=[int(v) for row in GRID_ROWS for v in row.split()]
assert len(PRINTED_KEYS)==31
