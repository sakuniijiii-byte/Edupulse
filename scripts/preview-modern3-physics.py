#!/usr/bin/env python3
"""Serve an unpublished Physics/Atoms overlay without changing live banks."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
import os
ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / '.cache/new-physics-review/atoms-preview'

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT),**kwargs)
    def translate_path(self,path):
        request=unquote(urlsplit(path).path)
        if request=='/': request='/index.html'
        if request.startswith('/data/'):
            overlay=(PREVIEW/request.lstrip('/')).resolve()
            if overlay.is_relative_to(PREVIEW.resolve()) and overlay.is_file(): return str(overlay)
        return super().translate_path(request)
    def end_headers(self):
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Robots-Tag','noindex')
        super().end_headers()

if __name__=='__main__':
    port=int(os.environ.get('PORT','8792'))
    print(f'Unpublished Physics Atoms preview on 0.0.0.0:{port}',flush=True)
    ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
