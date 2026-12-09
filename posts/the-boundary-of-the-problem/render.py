from pathlib import Path
from html import escape
import re
root=Path(__file__).resolve().parents[2]
source=(Path(__file__).with_name('source.md')).read_text().split('---',2)[2].strip()
source=re.sub(r'<style>.*?</figure>', lambda m: re.sub(r'\n[ \t]*\n', '\n', m.group()), source, flags=re.S)
parts=source.split('\n\n')
title=parts.pop(0).removeprefix('# ')
def inline(text):
    text=escape(text)
    text=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', text)
    text=re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    return text.replace('[^boundaries]', '<sup id="fnref-boundaries"><a href="#fn-boundaries" role="doc-noteref" aria-label="Footnote 1: earlier posts on boundaries">1</a></sup>')
blocks=[]
for part in parts:
    if part.startswith('<style>'): blocks.append(part)
    elif part.startswith('>'):
        quote='\n'.join(line.removeprefix('>').removeprefix(' ') for line in part.splitlines())
        blocks.append('<blockquote>'+''.join('<p>'+inline(paragraph)+'</p>' for paragraph in quote.split('\n\n'))+'</blockquote>')
    elif part.startswith('[^boundaries]: '):
        blocks.append('<aside id="fn-boundaries" role="doc-footnote"><p><sup>1</sup> '+inline(part.removeprefix('[^boundaries]: '))+' <a href="#fnref-boundaries" aria-label="Return to footnote reference">↩</a></p></aside>')
    elif part.startswith('## '): blocks.append('<h2 id="'+re.sub(r'[^a-z0-9]+', '-', part[3:].lower()).strip('-')+'">'+escape(part[3:])+'</h2>')
    elif part.startswith('* '): blocks.append('<ul>'+''.join('<li>'+inline(line[2:])+'</li>' for line in part.splitlines())+'</ul>')
    else: blocks.append('<p>'+inline(part)+'</p>')

page=Path(__file__).with_name("index.html")
html=page.read_text()
start=html.index('<div class="content">')+len('<div class="content">')
end=html.index('<!-- article-content:end -->', start)
page.write_text(html[:start]+"\n"+"\n".join(blocks)+"\n</div>\n"+html[end:])
