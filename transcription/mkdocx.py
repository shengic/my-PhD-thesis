#!/usr/bin/env python3
"""mkdocx.py v0.2 — shared helpers for thesis transcription batches.
Usage in a batch script:
    from mkdocx import *
    parts=[]; parts.append(PAGE('15')); parts.append(r'''markdown...'''); parts.append(PB)
    build(parts, 'Thesis_Batch02_pp_15-44_v0.1')
Figures:  FIG('figs/fig4_1.png', 'Figure 4.1: caption', width_in=5.5)
Figure extraction: python3 fig.py halves/s31L.png 0.10 0.12 0.92 0.60 figs/fig4_1.png
"""
import subprocess, os, hashlib
PB = '\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n'
def PAGE(label):
    return ('\n```{=openxml}\n<w:p><w:pPr><w:jc w:val="right"/></w:pPr><w:r><w:rPr><w:sz w:val="18"/><w:color w:val="808080"/></w:rPr>'
            f'<w:t>[original page {label}]</w:t></w:r></w:p>\n```\n')
def _esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def C(text):
    return f'\n```{{=openxml}}\n<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:t xml:space="preserve">{_esc(text)}</w:t></w:r></w:p>\n```\n'
def CB(text):
    return f'\n```{{=openxml}}\n<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{_esc(text)}</w:t></w:r></w:p>\n```\n'
def FIG(path, caption, width_in=5.5):
    """Centered image + italic caption (pandoc markdown)."""
    return f'\n![{caption}]({path}){{width={width_in}in}}\n'
def TOC(rows):
    out=[]
    for r in rows:
        indent={0:0,1:360,2:720,3:1080}[r[0]]
        bold='<w:b/>' if r[0]==0 else ''
        out.append('```{=openxml}\n<w:p><w:pPr><w:spacing w:before="0" w:after="60"/><w:ind w:left="%d"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9000"/></w:tabs></w:pPr>'
                   '<w:r><w:rPr>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r><w:r><w:tab/><w:t>%s</w:t></w:r></w:p>\n```\n' % (indent,bold,_esc(r[1]),r[2]))
    return '\n'.join(out)

HERE=os.path.dirname(os.path.abspath(__file__))
def build(parts, name):
    md=os.path.join(HERE,name+'.md'); docx=os.path.join(HERE,name+'.docx')
    open(md,'w').write('\n'.join(parts))
    subprocess.run(['pandoc',md,'-f','markdown','-t','docx','--reference-doc',os.path.join(HERE,'ref.docx'),
                    '--resource-path',HERE,'-o',docx],check=True,cwd=HERE)
    subprocess.run(['zip','-d',docx,'*/'],capture_output=True)
    # LaTeX check render (equations) — optional, ignore failure
    plain=os.path.join(HERE,name+'_plain.md')
    subprocess.run(f"sed -e '/```{{=openxml}}/,/```/d' '{md}' > '{plain}'",shell=True)
    r=subprocess.run(['pandoc',plain,'-o',os.path.join(HERE,name+'_check.pdf'),'--pdf-engine=pdflatex','-V','geometry:margin=1in','--resource-path',HERE],
                     capture_output=True,text=True,cwd=HERE)
    if r.returncode: print('LaTeX check failed:\n',r.stderr[-1500:])
    sha=hashlib.sha256(open(docx,'rb').read()).hexdigest()
    print('built',docx,os.path.getsize(docx),'bytes\nsha256:',sha)
    return docx,sha
