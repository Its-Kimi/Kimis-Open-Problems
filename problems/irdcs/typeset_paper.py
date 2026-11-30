#!/usr/bin/env python3
"""Build the K.O.P. IRDCS research-note PDF from the Markdown source.

Dependencies: reportlab, matplotlib, fonttools. Fonts are fetched from pinned
Google Fonts Git blobs when absent from the local cache. No font files are
stored in the repository. All equations are embedded vector text.
"""
from pathlib import Path
import argparse, base64, hashlib, io, json, os, re, subprocess, sys, tempfile, urllib.request
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont as FTFont
from fontTools.varLib.instancer import instantiateVariableFont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Flowable, Spacer,
    KeepTogether, PageBreak
)
import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.mathtext import MathTextParser
from reportlab.graphics import renderPDF
from paper_figures import make as make_figure, write_svg

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/'scripts'))
from paper_style import (PAPER, INK, BLUE, SLATE, LINE, W, H, MARGIN, MEASURE,
    TOP, BOTTOM, BODY, BODY_EQ, ABSTRACT, SEC, SUB, REF, THEOREM, LABEL,
    prepare_fonts, style, tracking, tracking_width, Equation, Heading,
    ref_paragraph, RuleBlock, Title as SharedTitle, Code as SharedCode,
    page_chrome as shared_page_chrome)
X='https://x.com/KimiKnowsNothin'

def page_chrome(c,doc):
    return shared_page_chrome(c,doc,running_head='IRDCS / HEFT BOUNDS',
        footer='IRDCS  /  K.O.P.',category='COMPUTATIONAL RESEARCH NOTE')

class Title(SharedTitle):
    def __init__(self,title,publication_date):
        super().__init__(title,publication_date,[
            ('Kimi','InterSemiBold',BLUE,X),('  ·  ','InterRegular',SLATE,None),
            ('@KimiKnowsNothin','InterRegular',BLUE,X),('   |   ','InterRegular',SLATE,None),
            (publication_date,'InterRegular',SLATE,None)])

def format_inline(text, links=True):
    # Publication links are semantic Markdown; render their labels as live links.
    # Split before applying inline mathematical styling to ordinary text.
    if links:
        matches=list(re.finditer(r'\[([^\[\]\n]+)\]\((https://[^\s)]+)\)',text))
        if matches:
            parts=[]; last=0
            for match in matches:
                parts.append(format_inline(text[last:match.start()],links=True))
                label,url=match.groups()
                parts.append('<link href="'+escape(url, {'"':'&quot;'})+'" color="#315FCD">'
                             +format_inline(label,links=False)+'</link>')
                last=match.end()
            parts.append(format_inline(text[last:],links=True))
            return ''.join(parts)
    # Keep textual content intact; apply math fonts, subscripts and cross-links.
    tokens=re.compile(
        r'(\[[123]\]|\([123]\)|(?<![A-Za-z_])(?:max|[A-Za-z]{1,2})_(?:\{[^}]+\}|[A-Za-z0-9]+)(?![A-Za-z_])'
        r'|(?<![A-Za-z_])(?:nI|nh|Cn|DL|LA)(?![A-Za-z_])'
        r'|(?<![A-Za-z_])[wpkdsnmxuIBCLDWPrjithbqE](?![A-Za-z_])|[≤≥])')
    def styled_atom(t):
        return ''.join('<i>'+escape(c)+'</i>' if c.isalpha() else escape(c) for c in t)
    out=[]
    last=0
    for m in tokens.finditer(text):
        out.append(escape(text[last:m.start()]))
        t=m.group(0)
        if re.fullmatch(r'\[[123]\]',t) and links:
            out.append(f'<link href="#ref{t[1]}" color="#315FCD">{t}</link>')
        elif re.fullmatch(r'\([123]\)',t) and links:
            out.append(f'<link href="#eq{t[1]}" color="#315FCD">{t}</link>')
        elif t in ('≤','≥'):
            out.append('<font name="STIXMath">'+t+'</font>')
        elif '_' in t:
            base,sub=t.split('_',1)
            sub=sub.strip('{}')
            out.append((escape(base) if base=='max' else styled_atom(base))+
                       '<sub>'+styled_atom(sub)+'</sub>')
        else:
            out.append(styled_atom(t))
        last=m.end()
    out.append(escape(text[last:]))
    result=''.join(out)
    # The variable a is italic only in these mathematical contexts.
    result=result.replace('residue a modulo','residue <i>a</i> modulo')
    result=result.replace('congruent to a modulo','congruent to <i>a</i> modulo')
    return result

class TheoremBlock(RuleBlock):
    def __init__(self,text):
        super().__init__(Paragraph('<font name="STIXBold">Theorem 1.</font> '+format_inline(text),THEOREM))

class FigureBlock(Flowable):
    def __init__(self,source,root,fonts,figdir):
        super().__init__()
        match=re.fullmatch(r'Figure (\d+)\. ([^\n]+)\n\[Vector figure\]\(figures/([a-z-]+)\.svg\)[^\n]*',source)
        if not match:
            raise ValueError('Malformed figure block: '+source)
        number,caption,name=match.groups()
        self.drawing=make_figure(name,root,fonts)
        write_svg(name,self.drawing,figdir/(name+'.svg'))
        self.caption=Paragraph(
            '<font name="STIXItalic" color="#315FCD">Figure '+number+'.</font>'
            +'&nbsp;&nbsp;'+format_inline(caption),
            style('Caption',fontName='STIXItalic',fontSize=10.4,leading=13.7,textColor=INK,spaceAfter=0))
    def wrap(self,w,h):
        self.width=w
        self.scale=min(1,w/self.drawing.width)
        self.dh=self.drawing.height*self.scale
        self.ch=self.caption.wrap(w,h)[1]
        self.height=self.dh+self.ch+23
        return w,self.height
    def draw(self):
        c=self.canv
        c.saveState()
        c.translate((self.width-self.drawing.width*self.scale)/2,self.ch+15)
        c.scale(self.scale,self.scale)
        renderPDF.draw(self.drawing,c,0,0)
        c.restoreState()
        self.caption.drawOn(c,0,6)

class Code(SharedCode):
    def __init__(self,lines):
        super().__init__(lines,script_base='https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/')

def build(source,output,cache):
    # A stable epoch is build metadata, not the paper's displayed date.
    os.environ['SOURCE_DATE_EPOCH']='946684800'
    with tempfile.TemporaryDirectory(prefix='kop-fonts-') as tmp:
        workdir=Path(tmp)
        prepare_fonts(cache,workdir)
        build_document(source,output,workdir)

def build_document(source,output,cache):
    figdir=output.resolve().parent/'figures'
    Equation.registered.clear()
    text=source.read_text(encoding='utf-8')
    lines=text.splitlines()
    title=lines[0][2:]
    body=text[text.index('## Abstract'):]
    # Tokenize fenced blocks and mathematical displays before reflowing paragraphs.
    tokens=re.split(r'(\$\$[\s\S]*?\$\$|~~~sh[\s\S]*?~~~|^Figure \d+\. [^\n]+\n\[Vector figure\]\(figures/[a-z-]+\.svg\)[^\n]*|^#{2,3} [^\n]+)',body,flags=re.M)
    blocks=[]
    for tok in tokens:
        tok=tok.strip()
        if not tok: continue
        if tok.startswith('$$') or tok.startswith('~~~') or re.match(r'^#{2,3} ',tok) or re.match(r'^Figure \d+\. ',tok):
            blocks.append(tok)
        else:
            blocks.extend(p.strip() for p in re.split(r'\n\s*\n',tok) if p.strip())
    publication_date=re.search(r'\|\s*(\d{1,2} [A-Za-z]+ \d{4})\s*\|',lines[2]).group(1)
    story=[Title(title,publication_date)]
    current=None
    for i,block in enumerate(blocks):
        if re.match(r'^#{2,3} ',block):
            current=block.split(' ',1)[1]
            if current.startswith(('6. Further results','7. Reproduction')):
                story.append(PageBreak())
            if current=='Abstract':
                story.append(Paragraph('ABSTRACT',LABEL))
            else:
                level=1 if block.startswith('### ') or re.match(r'\d+\.\d+\.',current) else 0
                story.append(Heading(current,level,'section'+str(i)))
        elif block.startswith('$$'):
            story.append(Equation(block[2:-2].strip(),cache))
        elif re.match(r'^Figure \d+\. ',block):
            story.append(FigureBlock(block,source.parent,cache,figdir))
        elif block.startswith('~~~'):
            story.append(Code(block.splitlines()[1:-1]))
        elif block.startswith('**Theorem 1.** '):
            story.append(TheoremBlock(block[len('**Theorem 1.** '):]))
        elif current=='References' and re.match(r'\[[123]\] ',block):
            story.append(ref_paragraph(block))
        else:
            paragraph=' '.join(block.splitlines())
            next_eq=i+1<len(blocks) and blocks[i+1].startswith('$$')
            st=ABSTRACT if current=='Abstract' else BODY_EQ if next_eq else BODY
            story.append(Paragraph(format_inline(paragraph),st))
    frame=Frame(MARGIN,BOTTOM,MEASURE,TOP-BOTTOM,leftPadding=0,rightPadding=0,
        topPadding=0,bottomPadding=0,id='main')
    doc=BaseDocTemplate(str(output),pagesize=(W,H),pageCompression=1,invariant=1,
        title=title,author='Kimi (@KimiKnowsNothin)',
        subject='IRDCS heft bounds — computational research note',
        creator='Kimi’s Open Problems',allowSplitting=1)
    doc.addPageTemplates(PageTemplate(id='paper',frames=[frame],onPage=page_chrome))
    doc.build(story)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=ROOT/'IRDCS-paper.md')
    p.add_argument('--output',type=Path,default=ROOT/'IRDCS-paper.pdf')
    p.add_argument('--fonts',type=Path,default=Path.home()/'.cache'/'kop-paper-fonts')
    p.add_argument('--check',action='store_true',
                   help='Build twice and compare the PDF and referenced SVGs without modifying them.')
    a=p.parse_args()
    if not a.check:
        build(a.source,a.output,a.fonts)
        return
    with tempfile.TemporaryDirectory(prefix='kop-repro-') as tmp:
        results=[]
        figure_names=re.findall(r'^\[Vector figure\]\(figures/([a-z-]+)\.svg\)',a.source.read_text(encoding='utf-8'),flags=re.M)
        for seed in ('1','42'):
            destination=Path(tmp)/seed/'paper.pdf'
            destination.parent.mkdir()
            subprocess.run([sys.executable,str(Path(__file__).resolve()),
                '--source',str(a.source.resolve()),'--output',str(destination),
                '--fonts',str(a.fonts.resolve())],
                env=dict(os.environ,PYTHONHASHSEED=seed),check=True)
            results.append(destination.read_bytes())
            for name in figure_names:
                relative=Path('figures')/(name+'.svg')
                if (destination.parent/relative).read_bytes()!=(a.output.resolve().parent/relative).read_bytes():
                    raise SystemExit('FAIL: generated figure does not match the reference: '+name)
        if results[0]!=results[1]:
            raise SystemExit('FAIL: independent builds are not byte-identical.')
        if results[0]!=a.output.read_bytes():
            raise SystemExit('FAIL: generated PDF does not match the reference. Review the build environment and inputs.')
        print('PASS: both builds match the PDF and',len(figure_names),'referenced SVGs. PDF SHA-256:',hashlib.sha256(results[0]).hexdigest())
if __name__=='__main__': main()
