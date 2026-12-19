#!/usr/bin/env python3
"""Local-only reviewer UI; renders source PDF pages on demand, never publishes banks."""
import json,os,re
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'review-assets/new-physics-200-batch'
SOURCE=ROOT/'source-pdfs'
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(OUT),**kwargs)
 def do_GET(self):
  path=urlsplit(self.path).path
  if path=='/':self.path='/review.html';return super().do_GET()
  hit=re.fullmatch(r'/source-page/(\d)/(\d{1,2})\.png',path)
  if hit:
   sources=json.loads((OUT/'queue.json').read_text())['sources']
   which,page=map(int,hit.groups())
   if which>=len(sources) or page not in sources[which]['question_pages']+[sources[which]['printed_key_pdf_page']]:
    self.send_error(404);return
   doc=pymupdf.open(SOURCE/sources[which]['pdf'])
   try:png=doc[page-1].get_pixmap(matrix=pymupdf.Matrix(1.8,1.8),alpha=False).tobytes('png')
   finally:doc.close()
   self.send_response(200);self.send_header('Content-Type','image/png');self.send_header('Content-Length',str(len(png)))
   self.send_header('Cache-Control','public, max-age=600');self.send_header('X-Robots-Tag','noindex');self.end_headers()
   try:self.wfile.write(png)
   except BrokenPipeError:pass  # Rapid navigation may cancel an in-flight page image.
   return
  super().do_GET()
if __name__=='__main__':
 port=int(os.environ.get('PORT','8875'))
 print(f'UNPUBLISHED 200-cell reviewer (not Practice) on 0.0.0.0:{port}',flush=True)
 ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
