#!/usr/bin/env python3
"""Make unreviewed extracted text reachable via GitHub's JSON Git Blob API.

This creates *unreferenced* public Git objects, not a commit, release asset, or
Practice card. The PDFs are already in a public release. Do not use on private
source material; Git blobs in a public repository are publicly fetchable by SHA.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen


def git_blob_sha(raw):
    return hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()


def upload(path):
    raw = path.read_bytes()
    if len(raw) > 20_000_000:
        raise ValueError(f'text too large for a single review blob ({path.name})')
    text = raw.decode('utf-8')
    token = os.environ['GH_TOKEN']
    repo = os.environ['GITHUB_REPOSITORY']
    payload = json.dumps({'content': text, 'encoding': 'utf-8'}, ensure_ascii=False).encode('utf-8')
    request = Request(f'https://api.github.com/repos/{repo}/git/blobs', payload,
                      method='POST', headers={
                          'Authorization': f'Bearer {token}',
                          'Accept': 'application/vnd.github+json',
                          'X-GitHub-Api-Version': '2022-11-28',
                          'Content-Type': 'application/json',
                      })
    with urlopen(request, timeout=90) as response:
        blob = json.load(response)
    expected = git_blob_sha(raw)
    if blob['sha'] != expected:
        raise ValueError(f'Git blob fingerprint mismatch for {path.name}')
    return {'sha': expected, 'bytes': len(raw)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output_dir', type=Path)
    args = parser.parse_args()
    report_path = args.output_dir / 'report.json'
    report = json.loads(report_path.read_text(encoding='utf-8'))
    for record in report['files']:
        record['embedded_text_blob'] = upload(args.output_dir / record['embedded_text_file'])
        for kind in ('sample', 'full'):
            if f'ocr_{kind}_text_file' in record:
                record[f'ocr_{kind}_blob'] = upload(args.output_dir / record[f'ocr_{kind}_text_file'])
    report_path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('Uploaded text drafts as unreferenced Git blobs; no PDFs committed.')


if __name__ == '__main__':
    main()
