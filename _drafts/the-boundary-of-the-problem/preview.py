"""Local-only draft preview. Run: python3 _drafts/the-boundary-of-the-problem/preview.py
Open http://127.0.0.1:8768/draft/the-boundary-of-the-problem/
"""
from pathlib import Path
from html import escape
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import re
root=Path(__file__).resolve().parents[2]
source=(root/'_drafts/the-boundary-of-the-problem.md').read_text().split('---',2)[2].strip()
parts=source.split('\n\n')
title=parts.pop(0).removeprefix('# ')
def inline(text):
    return re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', escape(text))
blocks=[]
for part in parts:
    if part.startswith('<style>'): blocks.append(part)
    elif part.startswith('>'):
        quote='\n'.join(line.removeprefix('>').removeprefix(' ') for line in part.splitlines())
        blocks.append('<blockquote>'+''.join('<p>'+inline(paragraph)+'</p>' for paragraph in quote.split('\n\n'))+'</blockquote>')
    elif part.startswith('## '): blocks.append('<h2>'+escape(part[3:])+'</h2>')
    elif part.startswith('* '): blocks.append('<ul>'+''.join('<li>'+inline(line[2:])+'</li>' for line in part.splitlines())+'</ul>')
    else: blocks.append('<p>'+escape(part)+'</p>')
template=(root/'posts/problems-at-the-boundary/index.html').read_text()
header=re.search(r'<header class="editorial-header">.*?</header>',template,re.S).group()
css=next((root/'css').glob('style.min.*.css')).name
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>{escape(title)} — Local draft</title><link rel="stylesheet" href="/css/{css}"><link rel="stylesheet" href="/css/editorial.css"><script src="/js/editorial-nav.js" defer></script></head><body id="page">{header}<main class="site-main section-inner" id="main-content" tabindex="-1"><article class="thin"><header class="post-header"><div class="post-meta">Unpublished draft · Local preview</div><h1>{escape(title)}</h1></header><div class="content">{''.join(blocks)}</div></article></main></body></html>'''.encode()
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(root),**kwargs)
    def do_GET(self):
        if self.path.split('?')[0]=='/draft/the-boundary-of-the-problem/':
            self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(page)));self.end_headers();self.wfile.write(page)
        else: super().do_GET()
ThreadingHTTPServer(('127.0.0.1',8768),Handler).serve_forever()
