#!/usr/bin/env python3
"""Independently transcribed from rendered Thermal Exercise III answer grid, PDF p.36.

Keys alone never approve stems, ordered options, graphics, science or chapter route.
"""
PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
GRID_ROWS=['1 3 1 2 3 1 4 1 3 2 4 1 4 1 4', # Q1–15
           '4 2 4 1 1 3 3 3']                  # Q16–23
PRINTED_KEYS=[int(x) for row in GRID_ROWS for x in row.split()]
assert len(PRINTED_KEYS)==23 and all(1<=x<=4 for x in PRINTED_KEYS)
