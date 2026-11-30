#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic Combo 01 Markdown paper builder with native vector inline math.

Uses the same pinned fonts and design primitives as the approved IRDCS reference.
Supports semantic headings, paragraphs, inline math and displays, emphasis,
links, command fences, numbered references and an accented theorem statement.
Unsupported block syntax fails explicitly instead of silently losing content.
"""
import argparse
from dataclasses import dataclass
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote, urlsplit

from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Flowable, Paragraph
from paper_style import (PAPER, INK, BLUE, SLATE, W, H, MARGIN, MEASURE, TOP, BOTTOM,
    BODY, ABSTRACT, LABEL, Title, Heading, Code, Equation, RuleBlock,
    page_chrome, prepare_fonts, ref_paragraph, draw_math)
from navigation import BLOB
from paper_metadata import parse_metadata

ROOT=Path(__file__).resolve().parents[1]
LINK=r'\[([^\[\]\n]+)\]\(([^\s)]+)\)'
INLINE=re.compile(r'\$([^$\n]+)\$|\*\*([^*\n]+)\*\*|\*([^*\n]+)\*|'
                  +LINK+r'|`([^`\n]+)`|\[(\d+)\]')

def normalize_math(s):
    """Translate a small explicit set of standard LaTeX commands to MathText."""
    s=' '.join(s.split())
    s=re.sub(r'\\pmod\{([^{}]+)\}',r'\\; (\\mathrm{mod}\\;\1)',s)
    s=s.replace(r'\not\equiv','≢').replace(r'\bigl|','|').replace(r'\bigr|','|')
    s=s.replace(r'\mathbb{Z}','ℤ')
    s=re.sub(r'\\ge(?![A-Za-z])',r'\\geq',s)
    s=re.sub(r'\\le(?![A-Za-z])',r'\\leq',s)
    return s

def target_url(source,target):
    if urlsplit(target).scheme:
        if not target.startswith('https://'):
            raise ValueError('Non-HTTPS link: '+target)
        return target
    rel,_,fragment=target.partition('#')
    path=(source.parent/rel).resolve() if rel else source.resolve()
    name=path.relative_to(ROOT).as_posix()
    return BLOB+quote(name,safe='/-._~')+('#'+quote(fragment,safe='-._~') if fragment else '')

@dataclass
class Atom:
    text:str
    font:str
    size:float
    href:str|None=None
    math:object=None
    @property
    def width(self):
        return self.math.result.width if self.math else pdfmetrics.stringWidth(self.text,self.font,self.size)
    @property
    def metrics(self):
        if self.math:
            p=self.math.result
            return max(0,p.height-p.depth),max(0,p.depth)
        a,d=pdfmetrics.getAscentDescent(self.font,self.size)
        return a,-d

def atoms(text,source,fonts,size,font):
    """Return atoms preserving actual source spaces and punctuation."""
    pos=0
    def plain(s,f=font,href=None,sz=size):
        return [Atom(x,f,sz,href) for x in re.findall(r'\s+|\S+',s)]
    result=[]
    for m in INLINE.finditer(text):
        result.extend(plain(text[pos:m.start()]))
        expr,bold,italic,label,url,code,ref=m.groups()
        if expr is not None:
            result.append(Atom('',font,size,math=Equation(normalize_math(expr),fonts,size=size)))
        elif bold is not None:
            result.extend(plain(bold,'STIXBold'))
        elif italic is not None:
            result.extend(plain(italic,'STIXItalic'))
        elif label is not None:
            result.extend(plain(label,'STIXRegular',target_url(source,url)))
        elif code is not None:
            result.extend(plain(code,'JetBrainsMono',sz=size*.82))
        else:
            result.extend(plain('['+ref+']','STIXRegular','#ref'+ref))
        pos=m.end()
    result.extend(plain(text[pos:]))
    return result

class MathParagraph(Flowable):
    """Word-wrapped vector text and math; keep punctuation attached to each atom."""
    def __init__(self,text,source,fonts,*,size=11.6,leading=15.8,font='STIXRegular',
                 space_after=9,keep=False,lines=None):
        super().__init__()
        self.source=source
        self.fonts=fonts
        self.text=text
        self.font_size=size
        self.font=font
        self.leading=leading
        self.spaceAfter=space_after
        self.keepWithNext=keep
        self._given=lines
        self.lines=None

    def _layout(self,width):
        stream=atoms(self.text,self.source,self.fonts,self.font_size,self.font)
        groups=[]; chunk=[]
        for a in stream:
            if a.math is None and a.text.isspace():
                if chunk: groups.append(chunk); chunk=[]
            else:
                chunk.append(a)
        if chunk: groups.append(chunk)
        space=pdfmetrics.stringWidth(' ',self.font,self.font_size)
        lines=[]; line=[]; used=0
        for group in groups:
            w=sum(a.width for a in group)
            if w>width+.01:
                raise ValueError('Inline expression or word exceeds column measure: '+repr(self.text[:120]))
            if line and used+space+w>width:
                lines.append(line); line=[]; used=0
            if line:
                line.append(Atom(' ',self.font,self.font_size)); used+=space
            line.extend(group); used+=w
        if line: lines.append(line)
        if not lines: raise ValueError('Empty paragraph')
        return lines

    def wrap(self,w,h):
        self.width=w
        self.lines=self._given if self._given is not None else self._layout(w)
        self.heights=[]
        for line in self.lines:
            a=max(x.metrics[0] for x in line)
            d=max(x.metrics[1] for x in line)
            self.heights.append((max(self.leading,a+d+1.5),a,d))
        self.height=sum(x[0] for x in self.heights)
        return self.width,self.height

    def split(self,w,h):
        self.wrap(w,h)
        total=0; count=0
        for height,_,_ in self.heights:
            if total+height>h: break
            total+=height; count+=1
        # Avoid widows and orphans.
        if count<2: return []
        if count>=len(self.lines): return [self]
        if len(self.lines)-count==1: count-=1
        if count<2: return []
        def part(ls,after):
            return MathParagraph(self.text,self.source,self.fonts,size=self.font_size,
                leading=self.leading,font=self.font,space_after=after,lines=ls)
        return [part(self.lines[:count],0),part(self.lines[count:],self.spaceAfter)]

    def draw(self):
        c=self.canv
        y=self.height
        for line,(height,ascent,descent) in zip(self.lines,self.heights):
            baseline=y-ascent-(height-ascent-descent)/2
            x=0
            for a in line:
                if a.math:
                    draw_math(c,a.math.result,x,baseline,a.math.get_font)
                else:
                    c.setFont(a.font,a.size); c.setFillColor(BLUE if a.href else INK)
                    c.drawString(x,baseline,a.text)
                    if a.href:
                        rect=(x,baseline-2,x+a.width,baseline+a.size)
                        if a.href.startswith('#'):
                            c.linkRect('',a.href[1:],rect,relative=1,thickness=0)
                        else:
                            c.linkURL(a.href,rect,relative=1,thickness=0)
                x+=a.width
            y-=height

def parse_header(text):
    title, authors, date, category = parse_metadata(text)
    metadata=[]
    for i,(name,profiles) in enumerate(authors):
        if i:
            metadata.append(('  ;  ','InterRegular',SLATE,None))
        metadata.append((name,'InterSemiBold',INK,None))
        if profiles:
            metadata.append((' (','InterRegular',SLATE,None))
            for j,(label,url) in enumerate(profiles):
                if j:
                    metadata.append((' · ','InterRegular',SLATE,None))
                metadata.append((label,'InterRegular',BLUE,url))
            metadata.append((')','InterRegular',SLATE,None))
    metadata.extend([('   |   ','InterRegular',SLATE,None),
                     (date,'InterRegular',SLATE,None)])
    return title,[name for name,_ in authors],metadata,date,category


def split_blocks(body):
    """Delimit standalone display math, command fences, headings and paragraphs."""
    pattern=r'(^\$\$\s*\n[\s\S]*?^\$\$\s*$|^~~~sh\s*\n[\s\S]*?^~~~\s*$|^#{2,3} [^\n]+)'
    for token in re.split(pattern,body,flags=re.M):
        token=token.strip()
        if not token: continue
        if token.startswith(('$$','~~~','##')):
            yield token
        else:
            for par in re.split(r'\n\s*\n',token):
                if not par.strip(): continue
                lines=par.strip().splitlines()
                if all(re.match(r'^(?:- |\d+\. )',l.strip()) for l in lines):
                    yield from (l.strip() for l in lines)
                else:
                    yield ' '.join(x.strip() for x in lines)

def build_document(source,output,fonts,running_head=None):
    text=source.read_text(encoding='utf-8')
    title,authors,meta,date,category=parse_header(text)
    running_head=running_head or source.parent.name.replace('-',' ').upper()
    body=text[text.index('## Abstract'):]
    Equation.registered.clear()
    blocks=list(split_blocks(body))
    story=[Title(title,date,meta)]
    current=''
    for i,block in enumerate(blocks):
        if block.startswith('##'):
            current=block.split(' ',1)[1]
            if current=='Abstract':
                story.append(Paragraph('ABSTRACT',LABEL))
            else:
                level=1 if block.startswith('### ') else 0
                story.append(Heading(current,level,'section'+str(i)))
        elif block.startswith('$$'):
            adjacent_before=i>0 and blocks[i-1].startswith('$$')
            adjacent_after=i+1<len(blocks) and blocks[i+1].startswith('$$')
            eq=Equation(normalize_math(block[2:-2].strip()),fonts,
                        above=3.0 if adjacent_before else 9.5,
                        below=3.0 if adjacent_after else 9.5)
            eq.keepWithNext=adjacent_after
            story.append(eq)
        elif block.startswith('~~~'):
            story.append(Code(block.splitlines()[1:-1],
                              script_base=target_url(source,'./')+'/'))
        elif current=='References' and re.match(r'^\[\d+\] ',block):
            story.append(ref_paragraph(block))
        elif block.startswith('**Theorem '):
            story.append(RuleBlock(MathParagraph(block,source,fonts,size=12.0,
                            leading=16.3,font='STIXItalic',space_after=0)))
        else:
            if block.startswith(('|','```','<')) or '$$' in block:
                raise ValueError('Unsupported publication block: '+block[:100])
            if block.startswith('- '):
                block='• '+block[2:]
            next_eq=i+1<len(blocks) and blocks[i+1].startswith('$$')
            story.append(MathParagraph(block,source,fonts,
                            space_after=11 if current=='Abstract' else 3 if next_eq else 9,
                            keep=next_eq))
    frame=Frame(MARGIN,BOTTOM,MEASURE,TOP-BOTTOM,leftPadding=0,rightPadding=0,
                topPadding=0,bottomPadding=0,id='main')
    doc=BaseDocTemplate(str(output),pagesize=(W,H),pageCompression=1,invariant=1,
          title=title,author='; '.join(authors),subject=category,
          creator='Kimi’s Open Problems',allowSplitting=1)
    def chrome(c,d):
        page_chrome(c,d,running_head=running_head,footer=running_head+'  /  K.O.P.',category=category.upper())
    doc.addPageTemplates(PageTemplate(id='paper',frames=[frame],onPage=chrome))
    doc.build(story)

def build(source,output,cache,running_head=None):
    os.environ['SOURCE_DATE_EPOCH']='946684800'
    with tempfile.TemporaryDirectory(prefix='kop-fonts-') as tmp:
        fonts=prepare_fonts(cache,Path(tmp))
        build_document(source,output,fonts,running_head)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--fonts',type=Path,default=Path.home()/'.cache'/'kop-paper-fonts')
    p.add_argument('--running-head',help='Optional concise uppercase running title')
    p.add_argument('--check',action='store_true',help='Build twice, compare both PDFs and the reference')
    a=p.parse_args()
    if not a.check:
        build(a.source,a.output,a.fonts,a.running_head)
        return
    results=[]
    with tempfile.TemporaryDirectory(prefix='kop-repro-') as tmp:
        for seed in ('1','42'):
            output=Path(tmp)/('paper-'+seed+'.pdf')
            cmd=[sys.executable,str(Path(__file__).resolve()),'--source',str(a.source.resolve()),
                 '--output',str(output),'--fonts',str(a.fonts.resolve())]
            if a.running_head:
                cmd+=['--running-head',a.running_head]
            subprocess.run(cmd,env=dict(os.environ,PYTHONHASHSEED=seed),check=True)
            results.append(output.read_bytes())
    if results[0]!=results[1]:
        raise SystemExit('FAIL: independent builds are not byte-identical.')
    if results[0]!=a.output.read_bytes():
        raise SystemExit('FAIL: generated PDF does not match the reference.')
    print('PASS: both builds match the PDF. PDF SHA-256:',hashlib.sha256(results[0]).hexdigest())

if __name__=='__main__':
    main()
