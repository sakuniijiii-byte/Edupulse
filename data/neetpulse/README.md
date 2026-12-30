# Local NEET Pulse snapshot

EduPulse can serve an imported NEET Pulse snapshot directly from this directory.
No question or revision-note corpus is checked in by the importer itself; the
input must be a ZIP, JSON file, or directory that you provide and are authorized
to use.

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
