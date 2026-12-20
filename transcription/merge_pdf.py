# merge_pdf.py — v1.2 2026-12-20: same content as merge_v1.py, emitted as LaTeX-flavoured
# markdown and typeset with XeLaTeX (LibreOffice cannot render OMML, so the PDF is built from source).
import importlib, re, sys, subprocess, os
import mkdocx

def esc(t):
    return re.sub(r'([&%$#_{}~^\\])', lambda m: '\\'+m.group(1) if m.group(1) not in '~^\\' else {'~':'\\textasciitilde{}','^':'\\textasciicircum{}','\\':'\\textbackslash{}'}[m.group(1)], t)

# ---- LaTeX versions of the raw-openxml helpers ----
mkdocx.PB = '\n```{=latex}\n\\clearpage\n```\n'
def PAGE(label):
    return '\n```{=latex}\n\\clearpage\\hfill{\\footnotesize\\color{gray}[original page %s]}\\par\\vspace{1ex}\n```\n' % esc(label)
def C(text):
    return '\n```{=latex}\n\\begin{center}%s\\end{center}\n```\n' % (esc(text) if text.strip() else '\\vspace{1ex}')
def CB(text):
    return '\n```{=latex}\n\\begin{center}\\textbf{%s}\\end{center}\n```\n' % esc(text)
def FIG(path, caption, width_in=5.5):
    return f'\n![{caption}]({path}){{width={width_in}in}}\n'
def TOC(rows):
    out = ['```{=latex}']
    for lvl, text, page in rows:
        ind = '\\hspace*{%dem}' % (2*lvl) if lvl else ''
        t = esc(text); t = '\\textbf{%s}' % t if lvl == 0 else t
        out.append('\\noindent%s%s\\dotfill %s\\par' % (ind, t, esc(page)))
    out.append('```')
    return '\n'.join(out) + '\n'
for n, f in dict(PAGE=PAGE, C=C, CB=CB, FIG=FIG, TOC=TOC).items(): setattr(mkdocx, n, f)

captured = {}
mkdocx.build = lambda parts, name: captured.__setitem__(name, list(parts))
sys.argv = ['x']
for i in range(1, 8): importlib.import_module(f'batch{i}_src')
def get(prefix):
    return next(v for k, v in captured.items() if k.startswith(prefix))
b = [get(f'Thesis_Batch0{i}_') for i in range(1, 8)]
b6 = b[5]
idx = next(i for i, p in enumerate(b6) if 'original page 241' in p)
if idx > 0 and 'clearpage' in b6[idx-1] and len(b6[idx-1]) < 40: idx -= 1
parts = b[0] + b[1] + b[2] + b[3] + b[4] + b6[:idx] + b[6] + b6[idx:]

# ---- supplement: reuse the text from merge_v1.py by executing its supplement section ----
src = open('merge_v1.py').read()
sup_src = src[src.index('# ---- 2026 supplement ----'):src.index('mkdocx.build = importlib.reload')]
ns = dict(PB=mkdocx.PB, mkdocx=mkdocx, parts=[], open=open)
exec(sup_src, ns)
parts += ns['parts']

# Word-only constructs → LaTeX-safe
md = '\n'.join(parts)
md = md.replace('```{=openxml}', '```{=latex}')          # any stragglers (none expected)
md = re.sub(r'\{=latex\}\n<w:p>.*?</w:p>\n', '{=latex}\n\n', md, flags=re.S)
hdr = r'''
\usepackage{xcolor,etoolbox,fvextra,float}\floatplacement{figure}{H}\usepackage{caption}\captionsetup{labelformat=empty}
\usepackage{unicode-math}
\setmainfont{Liberation Serif}
\setmonofont{DejaVu Sans Mono}[Scale=0.78]
\setmathfont{Latin Modern Math}
\usepackage{newunicodechar}
\newunicodechar{⊕}{\ensuremath{\oplus}}\newunicodechar{⊖}{\ensuremath{\ominus}}
\newunicodechar{∞}{\ensuremath{\infty}}\newunicodechar{×}{\ensuremath{\times}}
\newunicodechar{→}{\ensuremath{\rightarrow}}\newunicodechar{≈}{\ensuremath{\approx}}
\newunicodechar{≤}{\ensuremath{\le}}\newunicodechar{≥}{\ensuremath{\ge}}
\newunicodechar{−}{\ensuremath{-}}\newunicodechar{°}{\ensuremath{^\circ}}
\newunicodechar{γ}{\ensuremath{\gamma}}\newunicodechar{α}{\ensuremath{\alpha}}
\newunicodechar{β}{\ensuremath{\beta}}\newunicodechar{θ}{\ensuremath{\theta}}
\newunicodechar{Δ}{\ensuremath{\Delta}}\newunicodechar{σ}{\ensuremath{\sigma}}
\newunicodechar{μ}{\ensuremath{\mu}}\newunicodechar{ϱ}{\ensuremath{\varrho}}
\newunicodechar{₀}{\ensuremath{_0}}\newunicodechar{₃}{\ensuremath{_3}}\newunicodechar{₆}{\ensuremath{_6}}
\newunicodechar{·}{\ensuremath{\cdot}}
\DefineVerbatimEnvironment{verbatim}{Verbatim}{fontsize=\scriptsize,breaklines=true}
\usepackage{sectsty}\allsectionsfont{\normalfont\bfseries}
\setlength{\emergencystretch}{3em}
'''
md = md.replace('| Tag | Location (listing line) | As printed | Restored | Evidence |\n|---|---|---|---|---|', '| Tag | Location (listing line) | As printed | Restored | Evidence |\n|--|--------|------------|------------|------------|')
open('header.tex', 'w').write(hdr)
open('thesis_pdf.md', 'w').write(md)
name = 'Modeling_Welding_Thesis_Sheng_1991_rewritten_v1.2'
r = subprocess.run(['pandoc', 'thesis_pdf.md', '-o', name + '.pdf', '--pdf-engine=xelatex',
                    '-H', 'header.tex', '-V', 'geometry:margin=1in', '-V', 'fontsize=12pt',
                    '-V', 'documentclass=article', '-V', 'secnumdepth=0',
                    '--resource-path', '.', '--top-level-division=section'],
                   capture_output=True, text=True)
print(r.returncode, r.stderr[-3000:])
