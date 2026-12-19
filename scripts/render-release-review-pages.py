#!/usr/bin/env python3
"""Render source PDF pages for manual review, with optional GitHub blob export.

GitHub release assets are downloaded inside Actions. This script exports only
explicitly selected pages; an unreferenced Git blob in this public repository is
publicly readable by SHA. Use only for PDFs already approved for public release.
"""
import argparse
import base64
import hashlib
import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen

import pymupdf


def git_blob_sha(raw):
    return hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()


def github(path, data=None, method='POST'):
    token = os.environ['GH_TOKEN']
    repo = os.environ['GITHUB_REPOSITORY']
    request = Request(f'https://api.github.com/repos/{repo}/{path}', data,
                      method=method, headers={
                          'Authorization': f'Bearer {token}',
                          'Accept': 'application/vnd.github+json',
                          'X-GitHub-Api-Version': '2022-11-28',
                          'Content-Type': 'application/json',
                      })
    with urlopen(request, timeout=90) as response:
        return json.load(response)


def upload(raw):
    payload = json.dumps({'content': base64.b64encode(raw).decode('ascii'),
                          'encoding': 'base64'}).encode('utf-8')
    result = github('git/blobs', payload)
    digest = git_blob_sha(raw)
    if result['sha'] != digest:
        raise ValueError('Git blob fingerprint mismatch')
    return digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--start', type=int, required=True, help='1-based first PDF page')
    parser.add_argument('--end', type=int, required=True, help='1-based last PDF page')
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--dpi', type=int, default=144)
    parser.add_argument('--quality', type=int, default=78)
    parser.add_argument('--upload', action='store_true', help='store rendered JPEGs and manifest as Git blobs')
    parser.add_argument('--release-tag', help='append manifest SHA to this already-public release')
    args = parser.parse_args()
    if not args.pdf.is_file() or args.pdf.suffix.lower() != '.pdf':
        parser.error('provide a readable PDF')
    if not 72 <= args.dpi <= 180 or not 40 <= args.quality <= 92:
        parser.error('DPI must be 72–180 and JPEG quality 40–92')
    if args.release_tag and not args.upload:
        parser.error('release-tag requires --upload')
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with args.pdf.open('rb') as pdf_stream:
        source_sha = hashlib.file_digest(pdf_stream, 'sha256').hexdigest()
    with pymupdf.open(args.pdf) as pdf:
        if not pdf.is_pdf or pdf.needs_pass or not 1 <= args.start <= args.end <= len(pdf):
            parser.error(f'pages must be within 1..{len(pdf)} of an unlocked PDF')
        report = {'source_pdf': args.pdf.name, 'source_sha256': source_sha,
                  'total_pages': len(pdf), 'first_page': args.start,
                  'last_page': args.end, 'dpi': args.dpi,
                  'status': 'unreviewed source-page renders; compare questions and printed keys visually',
                  'pages': []}
        for number in range(args.start, args.end + 1):
            pix = pdf[number - 1].get_pixmap(matrix=pymupdf.Matrix(args.dpi / 72, args.dpi / 72),
                                              alpha=False, colorspace=pymupdf.csRGB)
            raw = pix.tobytes('jpeg', jpg_quality=args.quality)
            filename = f'pdf-page-{number:04}.jpg'
            (args.output_dir / filename).write_bytes(raw)
            row = {'page': number, 'file': filename, 'bytes': len(raw),
                   'sha256': hashlib.sha256(raw).hexdigest(),
                   'width': pix.width, 'height': pix.height}
            if args.upload:
                row['git_blob_sha'] = upload(raw)
            report['pages'].append(row)
            print(f'PDF page {number}: {len(raw):,} bytes', flush=True)
    path = args.output_dir / 'manifest.json'
    path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    if args.upload:
        digest = upload(path.read_bytes())
        print('Review image manifest Git blob SHA:', digest, flush=True)
        if args.release_tag:
            release = github('releases/tags/' + args.release_tag, method='GET')
            if release['draft']:
                parser.error('release must be public before adding public source renders')
            # Each volume/range has its own marker, so later review batches do
            # not erase the earlier Animal Kingdom manifest or other ranges.
            marker = f'<!-- DR_ALI_REVIEW_PAGE_RENDER_{source_sha[:12]}_{args.start}_{args.end} -->'
            line = (f'{marker} {args.pdf.name} pages {args.start}–{args.end}: '
                    f'Git blob manifest `{digest}`. Source pages are not Practice cards.')
            body = (release.get('body') or '').rstrip()
            body = (re.sub(re.escape(marker) + r'[^\n]*', line, body)
                    if marker in body else body + '\n\n' + line)
            github(f'releases/{release["id"]}',
                   json.dumps({'body': body}).encode('utf-8'), method='PATCH')
    print(f'Wrote page-order manifest to {path}')


if __name__ == '__main__':
    main()
