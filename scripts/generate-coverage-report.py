#!/usr/bin/env python3
"""Regenerate NCERT-COVERAGE.md from ncert/ncert-catalogue.json."""
import json
cat = json.load(open('ncert/ncert-catalogue.json')); chs = cat['chapters']
rows = []
for c in chs:
    reader = 'Extracts (annotated)' if c['reader']['available'] else 'Import PDF'
    official = 'Direct PDF' if c['officialChapterUrl'] else 'Textbook index (legacy)'
    visual = 'AI flagship diagram' if (c['visual'] and c['visual'].get('flagship')) else 'Chapter map'
    model = 'Yes' if (c['visual'] and c['visual'].get('model')) else '-'
    rows.append(f"| {c['subject']} {c['classLevel']} - {c['chapterNo'] if c['chapterNo'] is not None else 'Legacy'} | {c['title'].replace('|','/')} | {reader} | {official} | {visual} | {model} | {c['practiceQuestions']:,} |")
flag = sum(1 for c in chs if c['visual'] and c['visual'].get('flagship'))
zeroq = [c['id'] for c in chs if c['practiceQuestions'] == 0]
doc = f"""# NCERT coverage - every single chapter

Generated from `ncert/ncert-catalogue.json` by `scripts/generate-coverage-report.py`.

Summary ({len(chs)} chapters):
- Reader extracts shipped in-app (annotated): {sum(1 for c in chs if c['reader']['available'])}
- Chapters readable via in-app PDF import (download official PDF, tap
  Import PDF in its hub - stored only on your device): {len(chs)}
- Direct official PDF link: {sum(1 for c in chs if c['officialChapterUrl'])} (legacy chapters link to the NCERT textbook index)
- AI flagship diagrams: {flag} - Chapter-map diagrams: {len(chs)-flag}
- 3D models: {sum(1 for c in chs if c['visual'] and c['visual'].get('model'))}
- With EduPulse practice questions: {sum(1 for c in chs if c['practiceQuestions']>0)}"""
doc += f" (zero-question chapters: {', '.join(zeroq) if zeroq else 'none'})\n\n"
doc += "| Book | Chapter | Reader | Official PDF | Visual | 3D model | Practice Qs |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n"
open('NCERT-COVERAGE.md','w').write(doc)
print("coverage:", len(chs), "chapters, flagship:", flag, "zero-Q:", zeroq or "none")
