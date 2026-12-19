#!/usr/bin/env python3
"""Independently transcribed from the rendered Thermal Physics Exercise II answer grid, PDF p.33.

The printed key alone cannot approve any question, choice, image or scientific answer.
"""
PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
GRID_ROWS=[
 '4 1 2 3 4 1 1 2 2 2 3 3 2 2 2', # Q1–15
 '3 4 4 2 2 3 4 4 2 4 4 4 1 3 1', # Q16–30
 '3 2 3 1 1 2 2 2 4 4 4 1 2 3 3', # Q31–45
 '2 3 3 2 1 3 3 4 2 3 4 1 2 1 1', # Q46–60
 '4 3 4 4 3 3 4 1 4 4 4']         # Q61–71
PRINTED_KEYS=[int(x) for row in GRID_ROWS for x in row.split()]
assert len(PRINTED_KEYS)==71 and all(1<=x<=4 for x in PRINTED_KEYS)
assert all(len(row.split())==15 for row in GRID_ROWS[:-1]) and len(GRID_ROWS[-1].split())==11
