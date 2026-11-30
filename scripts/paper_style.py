# SPDX-License-Identifier: Apache-2.0
"""Shared deterministic Combo 01 fonts, page chrome, layout, and vector mathematics."""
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
PAPER, INK, BLUE, SLATE, LINE = map(colors.HexColor,
    ('#F9F9F7', '#141820', '#315FCD', '#64748B', '#D6DCE5'))
W, H = 612, 792
MARGIN, MEASURE = 82, 448
TOP, BOTTOM = 720, 61
FONT_SOURCES = [
    ('65db142942c21dd5c8267798615a36de858c99e1',
     {'STIXRegular':{'wght':400}, 'STIXSemiBold':{'wght':600}, 'STIXBold':{'wght':700}}),
    ('f7b444d116d5f00e678abb9f0b2e480869a31718', {'STIXItalic':{'wght':400}, 'STIXSemiBoldItalic':{'wght':600}}),
    ('351bfabef1444deb578b2e7c3257257962970f82', {'STIXMath':None}),
    ('047c92f6e2212473dc436020afed689527076d44',
     {'InterRegular':{'wght':400,'opsz':14}, 'InterMedium':{'wght':500,'opsz':14},
      'InterSemiBold':{'wght':600,'opsz':14}}),
    ('aa310be8b717fe3774f9444dd89d5f4101cc6d10', {'JetBrainsMono':{'wght':400}})
]

def prepare_fonts(cache, workdir):
    """Verify immutable font blobs, then derive fresh deterministic instances."""
    cache.mkdir(parents=True, exist_ok=True)
    for sha, instances in FONT_SOURCES:
        blob=cache/(sha+'.ttf')
        if not blob.exists():
            req=urllib.request.Request(
                'https://api.github.com/repos/google/fonts/git/blobs/'+sha,
                headers={'Accept':'application/vnd.github+json','User-Agent':'kop-paper-builder'})
            with urllib.request.urlopen(req,timeout=60) as response:
                raw=base64.b64decode(json.load(response)['content'])
            if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=sha:
                raise ValueError('Font download hash mismatch: '+sha)
            blob.write_bytes(raw)
        raw=blob.read_bytes()
        if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=sha:
            raise ValueError('Cached font hash mismatch: '+sha)
        for name,axes in instances.items():
            font=FTFont(io.BytesIO(raw),recalcTimestamp=False)
            if axes is not None:
                font=instantiateVariableFont(font,axes,inplace=False)
            font.recalcTimestamp=False
            font.save(workdir/(name+'.ttf'),reorderTables=True)
            # Distinct internal PostScript names prevent accidental face sharing.
            for rec in font['name'].names:
                if rec.nameID==6:
                    rec.string=('KOP-'+name).encode(rec.getEncoding())
            target=workdir/(name+'.pdf.ttf')
            font.save(target,reorderTables=True)
            pdfmetrics.registerFont(TTFont(name,str(target)))
    pdfmetrics.registerFontFamily('STIXRegular',normal='STIXRegular',
        bold='STIXBold',italic='STIXItalic',boldItalic='STIXBold')
    # Prevent installed system fonts and custom matplotlibrc settings from
    # influencing the choice of glyphs.
    mpl.rcdefaults()
    bundled=(Path(mpl.get_data_path())/'fonts'/'ttf').resolve()
    fm=font_manager.fontManager
    fm.ttflist=[entry for entry in fm.ttflist
                if Path(entry.fname).resolve().is_relative_to(bundled)]
    fm._findfont_cached.cache_clear()
    cache=workdir
    font_manager.fontManager.addfont(str(cache/'STIXMath.ttf'))
    font_manager.fontManager.addfont(str(cache/'STIXItalic.ttf'))
    mathfamily=font_manager.FontProperties(fname=str(cache/'STIXMath.ttf')).get_name()
    italfamily=font_manager.FontProperties(fname=str(cache/'STIXItalic.ttf')).get_name()
    mpl.rcParams.update({'mathtext.fontset':'custom','mathtext.rm':mathfamily,
        'mathtext.it':italfamily+':italic','mathtext.bf':mathfamily,
        'mathtext.cal':mathfamily,'mathtext.sf':mathfamily,'mathtext.tt':mathfamily,
        'mathtext.fallback':'stix','mathtext.default':'it'})
    return cache

def style(name, **kwargs):
    defaults=dict(fontName='STIXRegular', fontSize=11.6, leading=15.8,
        textColor=INK, alignment=TA_LEFT, spaceAfter=9,
        allowWidows=0, allowOrphans=0, splitLongWords=0)
    defaults.update(kwargs)
    return ParagraphStyle(name,**defaults)

BODY=style('Body')
BODY_EQ=style('Equation lead',spaceAfter=3.0,keepWithNext=True)
ABSTRACT=style('Abstract',fontSize=11.6,leading=15.8,spaceAfter=11)
SEC=style('Section',fontName='STIXBold',fontSize=15.0,leading=18,
          spaceBefore=15,spaceAfter=7,keepWithNext=True)
SUB=style('Subsection',fontName='STIXItalic',fontSize=12.4,leading=15.3,
          spaceBefore=12,spaceAfter=6,keepWithNext=True)
REF=style('Reference',fontSize=10.4,leading=14.2,leftIndent=23,firstLineIndent=-23,
          spaceAfter=11)
THEOREM=style('Theorem',fontName='STIXItalic',fontSize=12.0,leading=16.3,spaceAfter=0)
LABEL=style('Label',fontName='InterSemiBold',fontSize=8.5,leading=11,
            textColor=BLUE,spaceBefore=3,spaceAfter=7,keepWithNext=True)

def tracking(c, x,y,text,font='InterMedium',size=8,spacing=0.85,color=SLATE):
    c.setFillColor(color)
    t=c.beginText(x,y)
    t.setFont(font,size)
    t.setCharSpace(spacing)
    t.textOut(text)
    c.drawText(t)

def tracking_width(text,font='InterMedium',size=8,spacing=0.85):
    return pdfmetrics.stringWidth(text,font,size)+spacing*max(0,len(text)-1)

def page_chrome(c,doc,*,running_head,footer,category):
    c.saveState()
    c.setFillColor(PAPER)
    c.rect(0,0,W,H,stroke=0,fill=1)
    if doc.page==1:
        tracking(c,MARGIN,752,"KIMI’S OPEN PROBLEMS",size=8.2,spacing=1.0,color=INK)
        right=category
    else:
        tracking(c,MARGIN,752,"KIMI’S OPEN PROBLEMS",size=8.0,spacing=.85)
        right=running_head
    tracking(c,W-MARGIN-tracking_width(right,size=7.8,spacing=.65),752,right,
        size=7.8,spacing=.65)
    c.setStrokeColor(LINE); c.setLineWidth(.45)
    c.line(MARGIN,740,W-MARGIN,740)
    if doc.page==1:
        c.setStrokeColor(BLUE); c.setLineWidth(1.7)
        c.line(MARGIN,740,MARGIN+24,740)
    c.setStrokeColor(LINE); c.setLineWidth(.45)
    c.line(MARGIN,48,W-MARGIN,48)
    c.setFillColor(SLATE); c.setFont('InterRegular',7.9)
    c.drawString(MARGIN,32,footer)
    c.drawRightString(W-MARGIN,32,f'{doc.page:02d}')
    c.restoreState()

class Title(Flowable):
    def __init__(self,title,publication_date,metadata):
        super().__init__()
        self.title=title
        self.publication_date=publication_date
        self.metadata=metadata
    def wrap(self,availWidth,availHeight):
        self.width=availWidth
        self.title_lines=[]
        for word in self.title.split():
            proposal=(self.title_lines[-1]+" "+word) if self.title_lines else word
            if self.title_lines and pdfmetrics.stringWidth(proposal,'STIXSemiBoldItalic',27.5)<=self.width:
                self.title_lines[-1]=proposal
            else:
                self.title_lines.append(word)
        self.metadata_rows=[[]]
        used=0
        for txt,font,color,href in self.metadata:
            w=pdfmetrics.stringWidth(txt,font,9.3)
            if used+w>self.width and self.metadata_rows[-1]:
                self.metadata_rows.append([]); used=0
            self.metadata_rows[-1].append((txt,font,color,href)); used+=w
        self.height=100+32*max(0,len(self.title_lines)-2)+14*(len(self.metadata_rows)-1)
        return self.width,self.height
    def draw(self):
        c=self.canv
        # Fit the canonical source title to the existing measure without hardcoded wording.
        lines=self.title_lines
        c.setFillColor(INK)
        c.setFont('STIXSemiBoldItalic',27.5)
        for i,line in enumerate(lines):
            assert pdfmetrics.stringWidth(line,'STIXSemiBoldItalic',27.5)<=self.width
            c.drawString(0,self.height-26-32*i,line)
        baseline=11+14*(len(self.metadata_rows)-1)
        for row in self.metadata_rows:
            x=0
            for txt,font,color,href in row:
                c.setFillColor(color); c.setFont(font,9.3)
                c.drawString(x,baseline,txt)
                w=pdfmetrics.stringWidth(txt,font,9.3)
                if href: c.linkURL(href,(x,baseline-2,x+w,baseline+9),relative=1,thickness=0)
                x+=w
            baseline-=14
        c.setStrokeColor(LINE); c.setLineWidth(.55)
        c.line(0,5,self.width,5)

def display_fractions(expr):
    """Use display-sized fractions at the top level, smaller nested ones."""
    result=[]; depth=0; i=0
    while i<len(expr):
        if depth==0 and expr.startswith(r'\frac',i):
            result.append(r'\dfrac'); i+=5; continue
        ch=expr[i]
        if ch=='{' and (i==0 or expr[i-1]!='\\'): depth+=1
        elif ch=='}' and (i==0 or expr[i-1]!='\\'): depth-=1
        result.append(ch); i+=1
    return ''.join(result)

def draw_math(c,p,x,y,get_font):
    c.setFillColor(INK)
    for font,size,num,dx,dy in p.glyphs:
        f=get_font(font)
        assert num in pdfmetrics.getFont(f).face.charWidths,(f,num)
        c.setFont(f,float(size))
        c.drawString(x+float(dx),y+float(dy),chr(num))
    for dx,dy,w,h in p.rects:
        c.rect(x+float(dx),y+float(dy),float(w),float(h),fill=1,stroke=0)

class Equation(Flowable):
    parser=MathTextParser('path')
    registered={}
    def __init__(self,source,cache,size=13.4,*,above=9.5,below=9.5):
        super().__init__()
        self.source=source
        match=re.search(r'\\qquad\s*\(([123])\)\s*$',source)
        self.tag=match.group(1) if match else None
        expression=source[:match.start()].rstrip() if match else source
        expression=expression.replace(r'\big(',r'\left(').replace(r'\big)',r'\right)')
        expression=expression.replace(r'\bmod',r'\;\mathrm{mod}\;').replace(r'\mathbb{Z}','ℤ')
        # Display-size outer fractions (not nested fractions or subscripts).
        expression=display_fractions(expression)
        self.expression=expression
        self.cache=cache
        self.size=size
        self.above=above
        self.below=below
        self.parse()
    def parse(self):
        self.result=self.parser.parse('$'+self.expression+'$',dpi=72,
            prop=font_manager.FontProperties(size=self.size))
    def wrap(self,w,h):
        self.width=w
        limit=w-48 if self.tag else w-12
        if self.result.width>limit:
            self.size*=limit/self.result.width
            self.parse()
        assert self.result.width<=limit+1
        self.height=self.result.height+self.above+self.below
        return w,self.height
    def get_font(self,font):
        path=Path(font.fname)
        if path.name=='STIXMath.ttf': return 'STIXMath'
        if path.name=='STIXItalic.ttf': return 'STIXItalic'
        key=str(path)
        if key not in self.registered:
            name='MathAux'+str(len(self.registered))
            pdfmetrics.registerFont(TTFont(name,key))
            self.registered[key]=name
        return self.registered[key]
    def draw(self):
        c=self.canv
        p=self.result
        x=(self.width-p.width)/2
        y=p.depth+self.below
        draw_math(c,p,x,y,self.get_font)
        if self.tag:
            c.setFillColor(SLATE); c.setFont('InterRegular',9.2)
            c.drawRightString(self.width,y+1,'('+self.tag+')')
            c.bookmarkHorizontalAbsolute('eq'+self.tag,c.absolutePosition(0,self.height)[1])

class RuleBlock(Flowable):
    def __init__(self,paragraph):
        super().__init__()
        self.par=paragraph
    def wrap(self,w,h):
        self.width=w
        self.ph=self.par.wrap(w-19,h)[1]
        self.height=self.ph+22
        return w,self.height
    def draw(self):
        c=self.canv
        c.setStrokeColor(BLUE); c.setLineWidth(1.5)
        c.line(1,5,1,self.height-5)
        self.par.drawOn(c,16,11)

class Code(Flowable):
    def __init__(self,lines,script_base=None):
        super().__init__()
        self.lines=lines
        self.script_base=script_base
    def wrap(self,w,h):
        self.width=w
        self.height=15*len(self.lines)+22
        return w,self.height
    def draw(self):
        c=self.canv
        c.setStrokeColor(LINE); c.setLineWidth(1)
        c.line(1,5,1,self.height-5)
        c.setFont('JetBrainsMono',9.5); c.setFillColor(INK)
        for i,line in enumerate(self.lines):
            assert pdfmetrics.stringWidth(line,'JetBrainsMono',9.5)<self.width-18
            baseline=self.height-17-15*i
            if line.startswith('python '):
                c.drawString(15,baseline,'python ')
                c.setFillColor(BLUE)
                c.drawString(15+pdfmetrics.stringWidth('python ','JetBrainsMono',9.5),baseline,line[7:])
                c.setFillColor(INK)
            else:
                c.drawString(15,baseline,line)
            if self.script_base and line.startswith('python '):
                script_name=line[7:].split()[0]
                start=15+pdfmetrics.stringWidth('python ','JetBrainsMono',9.5)
                width=pdfmetrics.stringWidth(script_name,'JetBrainsMono',9.5)
                c.linkURL(self.script_base+script_name,
                    (start,baseline-2,start+width,baseline+9),relative=1,thickness=0)

class Heading(Paragraph):
    def __init__(self,text,level,slug):
        self.original=text; self.slug=slug; self.outline_level=level
        if re.match(r'\d',text):
            number,rest=text.split(' ',1)
            label=f'<font color="#315FCD">{escape(number)}</font> {escape(rest)}'
        else:
            label=escape(text)
        super().__init__(label,SEC if level==0 else SUB)
    def draw(self):
        c=self.canv
        c.bookmarkHorizontalAbsolute(self.slug,c.absolutePosition(0,self.height)[1])
        c.addOutlineEntry(self.original,self.slug,level=self.outline_level,closed=False)
        super().draw()

def ref_paragraph(text):
    number,rest=text.split('] ',1)
    idx=number[1:]
    citation,url=rest.rsplit(' https://',1)
    url='https://'+url
    # Full URLs remain link destinations; use a concise readable label if needed.
    display_url=url if pdfmetrics.stringWidth(url,'InterRegular',8.1)<=MEASURE-23 else 'Open source'
    return Paragraph(f'<a name="ref{idx}"/><font name="InterMedium" color="#315FCD" size="9">[{idx}]</font>'
        + '&nbsp;&nbsp;'+escape(citation)
        +f'<br/><font name="InterRegular" size="8.1"><link href="{escape(url)}" color="#315FCD">{escape(display_url)}</link></font>',REF)
