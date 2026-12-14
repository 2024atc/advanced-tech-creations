"""Synchronisiert gemeinsame Seitenelemente, auch für die Offline-Ansicht."""
from pathlib import Path
import re
root=Path(__file__).resolve().parent
for page in root.rglob('*.html'):
    if 'partials' in page.parts: continue
    text=page.read_text(encoding='utf8')
    path=page.relative_to(root)
    prefix='../'*(len(path.parts)-1)
    for name,tag in [('header','header'),('sidebar','dialog'),('footer','footer')]:
        block=(root/'partials'/(name+'.html')).read_text(encoding='utf8').strip()
        block=block.replace('href="'+path.as_posix()+'"','aria-current="page" href="'+path.as_posix()+'"')
        block=re.sub(r'((?:href|src)=")(?![a-z]+:|/|#)',lambda m:m[1]+prefix,block)
        text=re.sub('<'+tag+r'\b.*?</'+tag+'>',lambda m:block,text,flags=re.S)
    page.write_text(text,encoding='utf8')
