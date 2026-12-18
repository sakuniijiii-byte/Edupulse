#!/usr/bin/env python3
"""Independently transcribed Wave Motion Exercise I 100-cell printed grid, PDF p.11."""
PDF='EXERCISE - WAVE MOTION (1).pdf'
GRID_ROWS=[
'3 3 4 2 2 1 1 4 1 4 1 3 4 1 4',
'3 2 3 1 1 1 4 2 2 4 2 2 3 3 3',
'2 1 2 1 2 2 3 3 3 2 3 3 1 2 4',
'3 1 1 3 3 2 4 3 4 2 2 3 2 1 2',
'3 1 3 4 3 3 2 1 1 3 3 3 4 3 3',
'4 3 1 4 3 1 2 4 4 1 1 3 2 3 2',
'1 2 2 3 1 1 3 3 1 3']
PRINTED_KEYS=[int(x) for row in GRID_ROWS for x in row.split()]
assert len(PRINTED_KEYS)==100
