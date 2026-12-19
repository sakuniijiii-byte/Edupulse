#!/usr/bin/env python3
"""Independent transcription of SHM Exercise I printed grid, rendered PDF p.10.

Grid keys alone never approve ambiguous phase conventions, stems or ordered choices.
"""
PDF='EXERCISE - SHM  (1).pdf'
GRID_ROWS=[
 '4 1 1 4 2 1 2 1 1 4 3 3 1 3 1',
 '2 4 4 3 2 4 1 1 1 1 3 4 4 1 1',
 '3 1 4 3 4 3 2 1 2 1 1 4 2 1 1',
 '2 4 3 3 2 3 4 3 4 2 4 4 2 3 2',
 '1 3 4 3 3 3 1 3 1 3 3 1 3 2 4',
 '4 2 4 2 1 2 1 2 3 2 1 3 3 2 1',
 '1 1 1 4 3 2 4 4 2 2 2']
PRINTED_KEYS=[int(v) for row in GRID_ROWS for v in row.split()]
assert len(PRINTED_KEYS)==101
