# EduVibe Infinite Practice → EduPulse capture

The [Infinite Practice](https://pw.eduvibe.cc.cd/infinite-practice) page on
EduVibe (PW) loads its questions from an **authenticated API**:
`v3/batches/{batchId}/infinitePractice/*` (subjects → chapters →
`v2/start-test` → submit → `test-solution`). That API is not reachable from
this repo's build environment, so the payloads are captured in **your own
signed-in browser session** and imported with
[`scripts/import-eduvibe-infinite-practice.mjs`](../import-eduvibe-infinite-practice.mjs).

Target example (Botany, chapter 3, batch `678b4cf5a3a368218a2b16e7`):

```
https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7&epuidrive=1&epsubj=Botany&epch=3
```

## Route A (easiest, desktop): Tampermonkey userscript

1. Install the **Tampermonkey** extension (Chrome/Edge/Firefox).
2. Open the raw script and install it when Tampermonkey offers:
   `scripts/eduvibe-infinite-capture/eduvibe-infinite-capture.user.js`
   (from this repo — paste its contents into a new userscript if easier).
3. Open the infinite-practice deep link above (signed in).
4. Click the green **⬇ Auto-collect chapter** button (bottom-right).
   It reads `batchId`/`epsubj`/`epch` from the URL, fetches subjects →
   chapters → a practice set (up to 90 questions) → submits → pulls the
   solutions, recording everything.
5. **Tap the button again** for another set — each tap captures more of the
   chapter's pool (the importer deduplicates by questionId). The chapter shows
   its total (e.g. `questionCount: 250`); keep tapping until the captured
   count stops growing.
6. Click **⬇ Save capture** → downloads `eduvibe-infinite-capture.json`.
7. Drop that file into `scripts/eduvibe-infinite-capture/` in this repo and
   say the word — the import + index regeneration is one command.

## Route B (desktop, no extensions): DevTools console

1. Open the deep link, then DevTools (F12) → **Console**.
   Chrome may require typing `allow pasting` first.
2. Paste [`eduvibe-infinite-recorder.js`](./eduvibe-infinite-recorder.js) → Enter.
   You get "recorder ON" plus a small `⦿ EP capture: N` badge.
3. Use the page normally: open the chapter → **START** a practice set →
   answer (or skip) the questions → open the **SOLUTIONS** screen.
   The solutions step matters: it is where correct answers + explanations
   are revealed. Repeat sets for more coverage.
4. Run `__evSave()` in the console → downloads `eduvibe-infinite-capture.json`.
5. Drop the file here (same as Route A step 7).

## Route C (desktop Chrome only): bookmarklets

Create two bookmarks (⋮ → Bookmarks → Add), pasting each file's single line
into the URL field, then run them **on the EduVibe page**:

| File | Bookmark name | Purpose |
|---|---|---|
| [`eduvibe-infinite-recorder-bookmarklet.txt`](./eduvibe-infinite-recorder-bookmarklet.txt) | `EV-IP Rec` | Start recording |
| [`eduvibe-infinite-save-bookmarklet.txt`](./eduvibe-infinite-save-bookmarklet.txt) | `EV-IP Save` | Download the capture |

(Android Chrome cannot run `javascript:` bookmarklets — use Route A with
Firefox + Tampermonkey on Android, as documented in
[`scripts/books-export/README.md`](../books-export/README.md).)

## Route D (fallback): HAR export

No scripts needed: DevTools → **Network** tab → clear filter → do the
capture flow (Route B step 3) → right-click the request list →
**Save all as HAR**. The importer accepts `.har` files too:

```
node scripts/import-eduvibe-infinite-practice.mjs --from=eduvibe.har
```

## What the importer needs in the capture

- `…/infinitePractice/subjects` (subject names/ids)
- `…/infinitePractice/chapters?subjectId=…` (chapter names, totals)
- `POST …/infinitePractice/v2/start-test` (the questions)
- `GET …/test-solution` or `POST …/submit-question` / `submit-test`
  (correct options + solutions) — **answer/skip through a set and open the
  solutions screen so these calls fire**

If the capture lacks solutions, the importer imports only the questions it
can confirm answers for and lists the rest in
`EDUVIBE-INFINITE-IMPORT-REPORT.md` as "no confirmed correct answer" —
re-run the capture with the solutions screen open and import again.

## After the capture lands

```
node scripts/import-eduvibe-infinite-practice.mjs --from=scripts/eduvibe-infinite-capture/eduvibe-infinite-capture.json --write-index
node scripts/generate-practice-bank-index.mjs --check
```

That writes `data/biology-<chapter>-eduvibe.json` (figures under
`images/eduvibe/`), regenerates `data/practice-bank-index.json`, and the set
appears in the Practice section for the mapped chapter (e.g. Botany chapter
3 → "Plant Kingdom") under the "EduVibe Practice" source label.

Dry-run the whole pipeline any time (no real data needed):

```
node scripts/import-eduvibe-infinite-practice.mjs --self-test
```


## Android (no PC) quick start

Works in **Firefox for Android** (easiest — extensions are natively supported:
menu → **Add-ons** → install **Tampermonkey** from addons.mozilla.org) or in
**Kiwi/Lemur** (Chromium-based, install Tampermonkey from the Chrome Web
Store).

Route A — token → GitHub secret (everything automated afterwards):
1. Install Tampermonkey in Firefox for Android (menu → Add-ons).
2. Open the raw userscript URL in Firefox:
   `https://raw.githubusercontent.com/sakuniijiii-byte/Edupulse/refs/heads/arena/7a5611df-edupulse/scripts/eduvibe-infinite-capture/eduvibe-infinite-capture.user.js`
   → Tampermonkey offers "Install".
3. Open `https://pw.eduvibe.cc.cd` in Firefox, sign in, open the
   infinite-practice page. Tap the floating **🔑 Copy TOKEN** button → the
   session JWT is on the clipboard (Firefox asks for clipboard permission; if
   it is blocked the script shows a long-press dialog instead).
4. In github.com (mobile web): repo → Settings → Secrets and variables →
   Actions → **New repository secret** → name `EDUVIBE_TOKEN`, paste → save.
5. Say "done" in the chat — a CI push run then captures the chapter, imports
   it into the Practice banks and deploys.

Route B — full capture on the phone (no secret at all):
1. Same setup as above (Firefox/Tampermonkey + userscript).
2. Open the infinite-practice page, tap **⬇ Auto-collect chapter** (tap again
   for more sets), then **⬇ Save capture** — `eduvibe-infinite-capture.json`
   lands in your Downloads folder.
3. Attach that file in the chat (or upload it into
   `scripts/eduvibe-infinite-capture/` via github.com mobile web) — the
   importer consumes it directly.
