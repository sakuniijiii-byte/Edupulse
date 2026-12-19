#!/usr/bin/env python3
"""Temporary browser upload input for PDFs larger than the chat attachment limit.

Start: .venv/bin/python scripts/pdf-inbox-server.py --port 8889
The page uploads 4 MiB chunks to this sandbox; PDFs/text stay in ignored .cache/pdf-inbox.
The upload link is a capability: do not share it for sensitive documents.
"""
import argparse
import hashlib
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import secrets
import threading
from urllib.parse import parse_qs, urlparse

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
INBOX = ROOT / '.cache' / 'pdf-inbox'
PAGE = Path(__file__).with_name('pdf-inbox.html')
CHUNK = 4 * 1024 * 1024
MAX_SIZE = 500 * 1024 * 1024
MAX_FILES = 12


def serve(port: int) -> None:
    INBOX.mkdir(parents=True, exist_ok=True)
    token = secrets.token_urlsafe(32)
    uploads = {}
    lock = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            # Avoid logging the user's original filenames or request bodies.
            print('%s %s' % (self.address_string(), format % args), flush=True)

        def reply(self, code, body):
            raw = json.dumps(body, ensure_ascii=False).encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Length', str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if urlparse(self.path).path != '/':
                return self.reply(404, {'error': 'not found'})
            html = PAGE.read_text(encoding='utf-8').replace('__UPLOAD_TOKEN_JSON__', json.dumps(token))
            raw = html.encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; form-action 'none'; base-uri 'none'")
            self.send_header('Content-Length', str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_POST(self):
            if self.headers.get('X-PDF-Inbox-Token') != token:
                return self.reply(403, {'error': 'upload token missing'})
            try:
                size = int(self.headers.get('Content-Length', '-1'))
            except ValueError:
                return self.reply(411, {'error': 'Content-Length required'})
            if size < 0 or size > CHUNK + 4096:
                return self.reply(413, {'error': 'request too large; use 4 MiB chunks'})
            route = urlparse(self.path)
            if route.path not in ('/api/start', '/api/chunk', '/api/finish'):
                return self.reply(404, {'error': 'not found'})
            body = self.rfile.read(size)
            if len(body) != size:
                return self.reply(400, {'error': 'incomplete request body'})
            if route.path == '/api/start':
                if size > 4096:
                    return self.reply(413, {'error': 'metadata too large'})
                try:
                    metadata = json.loads(body)
                    filename = Path(metadata['name']).name
                    declared = metadata['size']
                    assert filename.lower().endswith('.pdf') and len(filename) <= 180
                    assert isinstance(declared, int) and 0 < declared <= MAX_SIZE
                except (ValueError, KeyError, TypeError, AssertionError):
                    return self.reply(400, {'error': 'provide a PDF filename and size (max 500 MiB)'})
                with lock:
                    if len(uploads) >= MAX_FILES:
                        return self.reply(429, {'error': 'inbox is full; ask the assistant to process existing uploads'})
                    uid = secrets.token_hex(16)
                    path = INBOX / (uid + '.part')
                    path.touch(exist_ok=False)
                    uploads[uid] = {'name': filename, 'size': declared, 'received': 0, 'path': path, 'done': False}
                return self.reply(200, {'id': uid, 'chunk_bytes': CHUNK})
            params = parse_qs(route.query)
            uid = params.get('id', [''])[0]
            with lock:
                row = uploads.get(uid)
                if row is None or row['done']:
                    return self.reply(404, {'error': 'upload ID not found'})
                if route.path == '/api/chunk':
                    if not 0 < size <= CHUNK or row['received'] + size > row['size']:
                        return self.reply(400, {'error': 'chunk exceeds declared PDF size'})
                    # Sequential writes: the browser awaits each response before sending the next.
                    with row['path'].open('ab') as output:
                        output.write(body)
                    row['received'] += size
                    return self.reply(200, {'received': row['received'], 'size': row['size']})
                if size or row['received'] != row['size']:
                    return self.reply(400, {'error': 'upload incomplete'})
                try:
                    with pymupdf.open(row['path']) as pdf:
                        if not pdf.is_pdf or not len(pdf):
                            raise ValueError('not a readable PDF')
                        pages = len(pdf)
                        embedded = sum(bool(page.get_text().strip()) for page in pdf)
                except (pymupdf.FileDataError, ValueError, RuntimeError):
                    row['path'].unlink(missing_ok=True)
                    del uploads[uid]
                    return self.reply(422, {'error': 'PDF could not be opened; try exporting or repairing it'})
                with row['path'].open('rb') as uploaded:
                    digest = hashlib.file_digest(uploaded, 'sha256').hexdigest()
                row['path'].rename(INBOX / (uid + '.pdf'))
                row['done'] = True
                summary = {'id': uid, 'name': row['name'], 'size': row['size'],
                           'pages': pages, 'pages_with_embedded_text': embedded, 'sha256': digest,
                           'saved_in': '.cache/pdf-inbox/',
                           'next': 'Tell the assistant the upload ID so it can split the PDF and extract/OCR it.'}
                (INBOX / (uid + '.json')).write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
                return self.reply(200, summary)

    httpd = ThreadingHTTPServer(('0.0.0.0', port), Handler)
    print(f'PDF inbox ready on port {port}; uploads remain in ignored {INBOX}', flush=True)
    httpd.serve_forever()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8889)
    args = parser.parse_args()
    serve(args.port)
