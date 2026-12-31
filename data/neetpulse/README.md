# Local NEET Pulse snapshot

EduPulse can serve an imported NEET Pulse snapshot directly from this directory.
The importer itself never fetches a corpus. Imports use a ZIP, JSON file, or
directory that you provide and are authorized to use. This working copy also
contains a recovered snapshot of the previously saved NEET Pulse source corpus
so its Tests and Notes can be audited without the live service.

## Import

From the repository root:

```sh
python3 scripts/import-neetpulse.py /path/to/neetpulse-export.zip
```

A single JSON export or a directory of API responses is also accepted. Use
`--output /path/to/destination` to choose another destination and `--force` to
replace an existing imported manifest. The script makes no network requests and
uses only the Python standard library.

The importer recognizes the public response shapes used by NEET Pulse:

- `{"batches": [...]}` and `{"subjects": [...]}`
- `{"batch": {...}, "tests": [...]}`
- `{"test": {...}, "questions": [...], "page": ...}`
- `{"subject": {...}, "chapters": [...]}`
- `{"chapter": {...}, "materials": [...]}`

Files may be named after their API route, for example `tests/<batch>.json`,
`test/<batch>/<slug>.json`, `revision-chapters/<subject>.json`, and
`revision-chapter/<chapter>.json`. Paginated test responses are combined in page
order. UUID-named image files are copied to `media/`; other non-JSON assets are
copied to `assets/`.

The generated `manifest.json` maps the UI's catalog IDs to these static files.
Its `counts` and `warnings` fields report what was imported. An incomplete test
is marked with `exportComplete: false` and is not started as though it were a
complete question bank.

## Runtime behavior

When `manifest.json` exists, `Js/library.js` fetches catalogs, questions, note
materials, and media from `/data/neetpulse/` directly. It does not call the live
NEET Pulse proxy for those requests. Without a local manifest, the existing
same-origin proxy fallback remains available so the current Tests and Notes
navigation continues to work.

## Offline content and catalog audit

The API question documents are retained unchanged. Each `tests/<batch>.json`
contains one UI row per addressable `(batch, slug)` in `tests`; the original
catalog rows, including duplicate slugs, are retained in `sourceRows`.
`manifest.json` distinguishes:

- `tests`: unique addressable test documents (312 in this snapshot);
- `testCatalogRows`: source catalog rows (318);
- `questions`: questions in unique saved documents (51,982);
- `catalogSavedQuestionEntries`: the legacy count obtained by reading a saved
  document once for every source row (52,447);
- `sourceCatalogQuestionCount`: the sum of source `questionCount` fields
  (52,462). These are different audit measures, not missing-question counts.

Public relative content images are recovered into ZIP parts under
`assets/content-tests/` and, when needed, `assets/content-notes.zip`. Large test
archives are split below GitHub's per-file size limit; `testParts` maps a batch
to its ordered parts. The browser reads the ZIP directories centrally instead
of downloading every image separately. `content-assets.json` records part
hashes, entry counts, and every failed or unsupported download. Missing images
use `assets/content/unavailable.svg`; expired private-bucket URLs are never
used as a silent fallback while a local manifest is present. In this snapshot,
217 external note-image URLs remain and render through the unavailable-image
placeholder rather than making an unverified live request.

The CBT reader accepts indexed answers and boolean arrays with exactly one true
option. This snapshot has 51,709 indexed answers and 171 single-correct boolean
arrays, giving 51,880 launchable questions. It has 55 genuinely multi-answer
questions and 47 empty-answer records; those 102 records remain in the source
JSON and validation report but are skipped with a visible warning instead of
being guessed. The reader does not silently convert multi-answer questions to
single-select questions.

Run the offline checks from the repository root:

```sh
python3 scripts/validate-neetpulse.py --root data/neetpulse --report data/neetpulse/validation.json
node --check Js/library.js
npm run build
```

The validator checks local references, media, answer formats, count audits, and
(if present) content-archive CRCs and SHA-256 hashes. Source manifest/block
discrepancies and unavailable images are warnings with details, not reasons to
invent replacement content.
