# EduVibe Infinite Practice intake — Botany chapter 3 (batch 678b4cf5a3a368218a2b16e7)

Request: run
`https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7&epuidrive=1&epsubj=Botany&epch=3`
and add all of its questions to the EduPulse **Practice** section.

## Status: pipeline built + self-tested; waiting on a browser capture

The questions are **not** in the page HTML. The page is a signed-in client
app; the practice data comes from an authenticated API that this build
environment cannot reach (outbound egress to `api.penpencil.*` /
`pw.eduvibe.cc.cd` is blocked, and the endpoints need the site's bypass
token + headers). Verified endpoints (cross-checked from three independent
client implementations of the same API):

| Purpose | Call |
|---|---|
| Subject list | `GET  /v3/batches/{batchId}/infinitePractice/subjects` |
| Chapter list (names + question totals) | `GET  /v3/batches/{batchId}/infinitePractice/chapters?subjectId=…` |
| Question payload | `POST /v3/test-service/{batchId}/infinitePractice/v2/start-test` |
| Correct options + solutions | `POST /v3/test-service/{testId}/infinitePractice/submit-test` / `submit-question`, then `GET …/test-solution` |

So the payloads must be captured in the user's own signed-in browser — the
same pattern this repo already uses for EduVibe Books
(`scripts/books-export/`) and Pikachu (`pikachu-export.json`).

## What is in place (all verified by `--self-test`)

- **Capture tools** in `scripts/eduvibe-infinite-capture/`:
  - `eduvibe-infinite-capture.user.js` — Tampermonkey userscript with an
    **Auto-collect chapter** button (drives subjects → chapters → start-test →
    submit → test-solution and records everything; one tap ≈ one 90-question
    set).
  - `eduvibe-infinite-recorder.js` — DevTools console recorder (+ floating
    call badge, `__evSave()` to download).
  - Bookmarklets (`EV-IP Rec` / `EV-IP Save`) for desktop Chrome.
  - A plain DevTools **HAR export** is accepted as a fallback input.
  - `README.md` with the exact click-path for each route.
- **Importer** `scripts/import-eduvibe-infinite-practice.mjs`:
  - parses capture JSON or HAR, deduplicates questions by `questionId`
    across sessions, merges correct answers + solutions,
  - converts PW content (HTML + **MathML** + delimited/double-escaped LaTeX)
    into the bank format the app renders (`$…$` KaTeX segments, plain text),
  - downloads figures to `images/eduvibe/<sha1>.<ext>` (remote URL kept when
    a download fails), including option images,
  - maps PW subject/chapter → EduPulse catalog (Botany ch. 3 of a NEET batch
    → "Plant Kingdom" per the catalog order in `index.html`; name matching
    is verified against the real catalog, with `--chapter=` override),
  - writes `data/biology-<chapter>-eduvibe.json` +
    `EDUVIBE-INFINITE-IMPORT-REPORT.md` and can regenerate
    `data/practice-bank-index.json` (`--write-index`).
- `fixture-capture.json` — synthetic capture covering MathML, LaTeX,
  multi-correct (`acceptedCorrect`), option images, image-only stems,
  duplicate sessions and unanswered questions. `--self-test` runs the whole
  import and then validates the produced bank through **the app's real
  `normalizeQuestions` and `practiceBankIndex` discovery** (18/18 assertions
  pass).

## To finish the task

1. Capture (any route above) while signed in on the deep link: start a set,
   answer/skip it, open the **solutions** screen (that is where correct
   answers are revealed), optionally repeat for more sets, save
   `eduvibe-infinite-capture.json` into `scripts/eduvibe-infinite-capture/`.
2. `node scripts/import-eduvibe-infinite-practice.mjs --from=scripts/eduvibe-infinite-capture/eduvibe-infinite-capture.json --write-index`
3. `node scripts/generate-practice-bank-index.mjs --check` (must stay green).
4. Deploy (Vercel connection is available in this session) and confirm the
   set appears under Practice → Biology → Plant Kingdom → "EduVibe Practice".

Known limits, recorded honestly:
- Only questions whose correct answer appears in the captured
  solution/submit payloads are imported; the report lists any others by
  questionId so the capture can be re-run with the solutions screen open.
- EduVibe caps a single set at ~90 questions; chapters with bigger pools
  need several "collect" taps (the importer merges them).
- EduPulse currently ships Biology/Chemistry/Physics chapter lists, so PW
  Mathematics captures are rejected with an explicit error.
