#!/usr/bin/env python3
"""Regression: hosted PDF asset failures identify the exact file without logs."""
import contextlib
import importlib.util
import io
import urllib.error
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('audit', ROOT / 'scripts/audit-pdf-site.py')
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
asset = ROOT / 'data/pdf-site-manifest.json'

class Response:
    status = 200
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def read(self): return b'older deployment'

for remote, error, title in [
    (Response(), AssertionError, 'PDF served asset mismatch'),
    (urllib.error.HTTPError('https://example.org', 404, 'Not Found', {}, None),
     urllib.error.HTTPError, 'PDF asset request failed'),
]:
    output = io.StringIO()
    with patch.object(audit.urllib.request, 'urlopen', return_value=remote if isinstance(remote, Response) else None,
                      side_effect=remote if isinstance(remote, Exception) else None):
        try:
            with contextlib.redirect_stdout(output):
                audit.verify_served_asset('https://example.org', asset)
        except error:
            pass
        else:
            raise AssertionError('The missing or stale asset must fail the audit')
    assert title in output.getvalue()
    assert '/data/pdf-site-manifest.json' in output.getvalue()
print('PASS hosted PDF audit annotates the offending asset for HTTP and byte mismatches')
