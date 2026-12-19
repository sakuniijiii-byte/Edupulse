#!/usr/bin/env python3
"""Append an unreviewed PDF page-count report to its published GitHub release notes.

Only metadata and Git blob fingerprints are posted in the notes. The unreviewed
text is in an Actions artifact and unreferenced Git blobs, not Practice cards.
"""
import argparse
import json
import os
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

START = '<!-- PDF_EXTRACTION_REPORT_START -->'
END = '<!-- PDF_EXTRACTION_REPORT_END -->'


def github(path, method='GET', payload=None):
    token = os.environ['GH_TOKEN']
    repo = os.environ['GITHUB_REPOSITORY']
    url = f'https://api.github.com/repos/{repo}/{path}'
    body = None if payload is None else json.dumps(payload).encode('utf-8')
    request = Request(url, body, method=method, headers={
        'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json',
    })
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tag', required=True)
    parser.add_argument('--report', required=True, type=Path)
    args = parser.parse_args()
    report = json.loads(args.report.read_text(encoding='utf-8'))
    release = github('releases/tags/' + quote(args.tag, safe=''))
    if release['draft']:
        parser.error('release must be published before posting the report')
    previous = release.get('body') or ''
    if START in previous:
        previous = previous.split(START, 1)[0].rstrip()
    short = {key: value for key, value in report.items() if key != 'files'}
    short['files'] = []
    for item in report['files']:
        short['files'].append({k: v for k, v in item.items() if k not in
                               ('pages_requiring_ocr_ranges',)})
        short['files'][-1]['pages_requiring_ocr_ranges'] = item['pages_requiring_ocr_ranges'][:30]
        short['files'][-1]['range_list_truncated'] = len(item['pages_requiring_ocr_ranges']) > 30
    section = ('\n\n' + START + '\n### Unreviewed PDF extraction report\n'
               'The unreviewed text/OCR samples are also available as public Git blobs by SHA '
               '(because the source release is public); they are not Practice cards. '
               'A short-lived Actions artifact contains the same drafts.\n\n```json\n'
               + json.dumps(short, indent=2) + '\n```\n' + END)
    github(f'releases/{release["id"]}', 'PATCH', {'body': previous.rstrip() + section})
    print('Posted page-count/text-layer report to release notes (no full text published).')


if __name__ == '__main__':
    main()
