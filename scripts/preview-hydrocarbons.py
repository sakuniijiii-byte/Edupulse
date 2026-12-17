#!/usr/bin/env python3
"""Serve an isolated Hydrocarbons Practice preview (overlay .cache only).

Requires prepare-hydrocarbons-preview.py. Public /data and /images remain unchanged.
"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
import os

ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/hydrocarbons-preview'

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
    def translate_path(self,path):
        request=unquote(urlsplit(path).path)
        if request=='/':request='/index.html'
        if request.startswith(('/data/','/images/pdf-figures/')):
            overlay=(PREVIEW/request.lstrip('/')).resolve()
            if overlay.is_relative_to(PREVIEW.resolve()) and overlay.is_file():return str(overlay)
        return super().translate_path(request)
    def end_headers(self):
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Robots-Tag','noindex')
        super().end_headers()

if __name__=='__main__':
    port=int(os.environ.get('PORT','8769'))
    print(f'Unpublished Hydrocarbons Practice preview on 0.0.0.0:{port}',flush=True)
    ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
