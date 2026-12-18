#!/usr/bin/env python3
"""Independently read from rendered Wave Optics Exercise III printed grid, PDF p.17."""
PDF='EXERCISE- WAVE OPTICS (1).pdf'
GRID_ROWS=['2 1 4 3 1 1 2 4 4 3 4 3 2 1 3','4']
PRINTED_KEYS=[int(v) for row in GRID_ROWS for v in row.split()]
assert len(PRINTED_KEYS)==16
