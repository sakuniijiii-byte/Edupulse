#!/usr/bin/env python3
"""Build a staging JSONL for a NEETprep set, reusing already-imported questions.

Usage:
  python3 tools/neetprep-stage-reuse.py OUT.jsonl --order "111:0,222:3,333:1"

--order is the set's questions in order as id:correctOptionIndex pairs.
Questions already present in any data/*neetprep*.json bank are reconstructed
from their stored q/o fields. Others are written with question=null and must
be filled with tools/neetprep-fill-staging.py.
"""
import argparse, glob, json, sys

def bank_questions():
    out = {}
    for path in sorted(glob.glob("data/*neetprep*.json")):
        if any(k in path for k in ("catalog", "totals", "census")):
            continue
        try:
            d = json.load(open(path))
        except Exception:
            continue
        for q in d.get("questions", []):
            key = q.get("qKey") or q.get("id") or ""
            if key.startswith("neetprep-q") and key[10:].isdigit():
                out.setdefault(int(key[10:]), q)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--order", required=True)
    ap.add_argument("--banks", default="data/*neetprep*.json")
    args = ap.parse_args()
    known = bank_questions()
    pairs = []
    for tok in args.order.split(","):
        tok = tok.strip()
        if not tok: continue
        qid, coi = tok.split(":")
        pairs.append((int(qid), int(coi)))
    missing, warns = [], []
    with open(args.out, "w") as f:
        for qid, coi in pairs:
            q = known.get(qid)
            usable = q is not None and not any(
                str(o).startswith("(graph option") for o in q.get("o", []))
            if usable:
                if q.get("a") not in (None, coi + 1):
                    warns.append(f"{qid}: bank answer a={q.get('a')} != set coi+1={coi+1}")
                raw = (q["q"] + " 1." + q["o"][0] + "2." + q["o"][1]
                       + "3." + q["o"][2] + "4." + q["o"][3])
                f.write(json.dumps({"id": qid, "correctOptionIndex": coi,
                                    "question": raw}, ensure_ascii=False) + "\n")
            else:
                missing.append(qid)
                f.write(json.dumps({"id": qid, "correctOptionIndex": coi,
                                    "question": None}, ensure_ascii=False) + "\n")
    print(f"{args.out}: {len(pairs)-len(missing)}/{len(pairs)} reused; missing={missing}")
    for w in warns: print("WARN", w)
    return 0

if __name__ == "__main__":
    sys.exit(main())
