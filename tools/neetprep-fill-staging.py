#!/usr/bin/env python3
"""Fill null questions in a staging JSONL from a manual JSONL of {id, question}.

Usage:
  python3 tools/neetprep-fill-staging.py STAGING.jsonl MANUAL.jsonl
Exits non-zero if any nulls remain or manual ids don't match nulls exactly.
"""
import json, sys

staging_p, manual_p = sys.argv[1], sys.argv[2]
rows = [json.loads(l) for l in open(staging_p) if l.strip()]
manual = {}
for l in open(manual_p):
    if l.strip():
        r = json.loads(l)
        manual[r["id"]] = r["question"]
null_ids = [r["id"] for r in rows if r.get("question") is None]
extra = set(manual) - set(null_ids)
if extra:
    print("manual ids not needed:", sorted(extra)); sys.exit(1)
for r in rows:
    if r.get("question") is None:
        r["question"] = manual[r["id"]]
left = [r["id"] for r in rows if not r.get("question")]
if left:
    print("still missing:", left); sys.exit(1)
with open(staging_p, "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{staging_p}: filled {len(null_ids)}; total {len(rows)} complete")
