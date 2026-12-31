#!/usr/bin/env python3
"""Convert a staged NEETprep test JSONL into an Edupulse Practice bank file.

Staging rows: {"id": <QuestionID int>, "correctOptionIndex": <0-based int>,
               "question": "<stem with options embedded as 1. ... 2. ... 3. ... 4. ...>"}
Output bank format mirrors data/physics-electric-charges-and-fields-neetprep-level05.json.
Every question gets the global key neetprep-q<QuestionID> so the same question
attempted in any bank shows attempted in every bank (index.html stats key on qKey;
normalizeQuestions no longer renames neetprep-q<id> keys).

Usage:
  python3 tools/neetprep-bank-convert.py STAGING.jsonl OUT.json \
      --subject Physics --chapter "Electric Charges and Fields" \
      --exercise recommended --exercise-label "Recommended MCQs (NEW NCERT Pattern)" \
      --test-id 2670446 --set-name "Recommended MCQs - (NEW NCERT PATTERN)" \
      --date 2026-12-31
"""
import argparse, json, re, sys

FIG_RE = re.compile(r"\bfigure\b|\bdiagram\b|\bgraph\b|as shown|shown below|sketches|sketched", re.I)

def find_marker(s, num, start, strict):
    """Find 'num.' at/after start. Marker must not be followed by a digit (kills decimals like 3.5).
    Strict: preceding char must not be alphanumeric. Loose: any preceding char."""
    needle = num + "."
    i = start
    while True:
        j = s.find(needle, i)
        if j < 0: return -1
        after = s[j+2] if j+2 < len(s) else ""
        before = s[j-1] if j > 0 else " "
        if after.isdigit():
            i = j + 1; continue
        if strict and (before.isalnum()):
            i = j + 1; continue
        return j

def split_options(s):
    """Return (stem, [o1..o4]) or None. Tries strict markers, then loose."""
    for strict in (True, False):
        i = 0
        while True:
            p1 = find_marker(s, "1", i, strict)
            if p1 < 0: break
            p2 = find_marker(s, "2", p1+2, strict)
            p3 = find_marker(s, "3", p2+2, strict) if p2 >= 0 else -1
            p4 = find_marker(s, "4", p3+2, strict) if p3 >= 0 else -1
            if p4 >= 0:
                stem = s[:p1].strip()
                opts = [s[p1+2:p2].strip(), s[p2+2:p3].strip(),
                        s[p3+2:p4].strip(), s[p4+2:].strip()]
                return stem, opts
            i = p1 + 2
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("staging"); ap.add_argument("out")
    ap.add_argument("--subject", required=True)
    ap.add_argument("--chapter", required=True)
    ap.add_argument("--exercise", required=True)
    ap.add_argument("--exercise-label", required=True)
    ap.add_argument("--test-id", required=True)
    ap.add_argument("--set-name", required=True)
    ap.add_argument("--date", default="2026-12-31")
    args = ap.parse_args()

    rows = [json.loads(l) for l in open(args.staging) if l.strip()]
    questions, failures, placeholders = [], [], []
    for idx, r in enumerate(rows, 1):
        qid, coi, raw = r["id"], r["correctOptionIndex"], r["question"]
        m = re.search(r"1\.2\.3\.4\.\s*$", raw)
        if m:  # graph-picture options: bare marker chain at end of stem
            res = (raw[:m.start()].strip(), ["", "", "", ""])
        else:
            res = split_options(raw)
        if not res:
            failures.append((idx, qid, "no 1.2.3.4. chain")); continue
        stem, opts = res
        note = f"{args.exercise_label} · Q{idx} · NEETprep Question:{qid}"
        conf = "high"
        if all(not o for o in opts):
            opts = [f"(graph option {k+1} in source)" for k in range(4)]
            placeholders.append(qid)
            note += " · options are graphs in source"
            conf = "low"
        elif any(not o for o in opts):
            failures.append((idx, qid, f"empty option(s): {opts!r}")); continue
        if FIG_RE.search(stem):
            note += " · figure in source (not reproduced)"
            if conf == "high": conf = "low"
        questions.append({
            "id": f"neetprep-q{qid}", "qKey": f"neetprep-q{qid}", "no": idx,
            "q": stem, "o": opts, "a": coi + 1, "acceptedCorrect": [coi],
            "s": "", "c": args.chapter, "topic": args.chapter,
            "source": "neetprep", "section": args.exercise,
            "difficulty": "Medium", "note": note, "conf": conf,
            "img": [], "optionImages": [[], [], [], []],
        })
    bank = {
        "sourceId": "neetprep", "sourceLabel": "NEETprep",
        "exercise": args.exercise, "exerciseLabel": args.exercise_label,
        "subject": args.subject, "chapter": args.chapter,
        "provenance": (f"Imported {args.date} from NEETprep GraphQL (course Target Batch Vital in CBT mode - NEET'27, "
                       f"Course:5931; {args.subject} > {args.chapter} > {args.set_name}, Test:{args.test_id}). "
                       f"All {len(rows)} questions imported; explanations not included in this import. "
                       f"Question IDs are global NEETprep Question IDs (qKey neetprep-q<id>) so attempts sync across banks."),
        "questions": questions,
    }
    json.dump(bank, open(args.out, "w"), indent=1, ensure_ascii=False)
    print(f"wrote {args.out}: {len(questions)}/{len(rows)} questions")
    if failures:
        print("FAILURES:")
        for f in failures: print("  ", f)
    if placeholders:
        print("graph-option placeholders:", placeholders)
    # sanity report
    bad = [q["id"] for q in questions if len(q["o"]) != 4 or any(not o for o in q["o"]) or not (0 <= q["a"]-1 < 4)]
    print("sanity bad:", bad if bad else "none")
    print("figure-flagged:", sum(1 for q in questions if "figure in source" in q["note"]))
    return 1 if failures or bad else 0

if __name__ == "__main__":
    sys.exit(main())
