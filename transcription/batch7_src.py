# Batch 7: Appendix C program listing, book pp. 155-240 (listing lines 1-4300). v0.2 2026-12-20
import re
from mkdocx import *
pages={}
for p in 'ABCD':
    cur=None
    for ln in open(f'prog/prog_{p}.md',encoding='utf-8'):
        ln=ln.rstrip('\n')
        m=re.match(r'<<<PAGE (\d+)>>>',ln)
        if m: cur=int(m.group(1)); pages[cur]=[]; continue
        if cur and ln.strip()!='': pages[cur].append(ln)
parts=[]
for n in sorted(pages):
    parts.append(PAGE(str(n)))
    parts.append('```\n'+'\n'.join(pages[n])+'\n```\n')
    if n!=240: parts.append(PB)
build(parts,'Thesis_Batch07_pp_155-240_v0.4')
