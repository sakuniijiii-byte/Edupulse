#!/usr/bin/env python3
"""Fetch SHA-checked, already-public Dr. Ali source renders from GitHub's JSON blob API.

The manifest SHA is printed in the public Dr.ali release's review-page notes.
All output stays in ignored source-pdfs/; fetched pages are *not* Practice cards.
Requires the existing authenticated gh CLI and does not read/export its token.
"""
import argparse
import base64
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    '1': ('DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf',
          'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'),
    '2': ('DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf',
          '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'),
}


def get_blob(sha):
    if not re.fullmatch(r'[a-f0-9]{40}', sha):
        raise ValueError('expected 40-hex Git blob SHA')
    result = subprocess.run(
        ['gh', 'api', f'repos/sakuniijiii-byte/Edupulse/git/blobs/{sha}', '--jq', '.content'],
        check=True, text=True, capture_output=True,
    )
    raw = base64.b64decode(''.join(result.stdout.split()), validate=True)
    got = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
    if got != sha:
        raise ValueError(f'Git blob fingerprint mismatch: {sha}')
    return raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--volume', choices=SOURCES, required=True)
    parser.add_argument('--manifest-sha', required=True)
    parser.add_argument('--pages', help='comma-separated PDF page numbers; default: all manifest pages')
    args = parser.parse_args()
    raw = get_blob(args.manifest_sha)
    manifest = json.loads(raw)
    name, digest = SOURCES[args.volume]
    if manifest['source_pdf'] != name or manifest['source_sha256'] != digest:
        parser.error('manifest does not match the approved release PDF')
    if manifest['status'] != 'unreviewed source-page renders; compare questions and printed keys visually':
        parser.error('unexpected manifest status')
    rows = manifest['pages']
    if [r['page'] for r in rows] != list(range(manifest['first_page'], manifest['last_page'] + 1)):
        parser.error('manifest page sequence mismatch')
    wanted = set(map(int, args.pages.split(','))) if args.pages else {r['page'] for r in rows}
    if wanted - {r['page'] for r in rows}:
        parser.error('requested page outside manifest range')
    dest = ROOT / 'source-pdfs/dr-ali-review' / f'volume-{args.volume}-review-{manifest["first_page"]}-{manifest["last_page"]}'
    dest.mkdir(parents=True, exist_ok=True)
    (dest / 'manifest.json').write_bytes(raw)
    for row in rows:
        if row['page'] not in wanted:
            continue
        page = row['page']
        if row['file'] != f'pdf-page-{page:04}.jpg':
            parser.error('unexpected source render filename')
        image = get_blob(row['git_blob_sha'])
        if len(image) != row['bytes'] or hashlib.sha256(image).hexdigest() != row['sha256']:
            parser.error(f'page {page} source fingerprint mismatch')
        (dest / row['file']).write_bytes(image)
        print(f'PDF {name} p.{page}: {len(image):,} SHA-256 {row["sha256"]}')
    print(f'Ignored source review renders: {dest}')


if __name__ == '__main__':
    main()
