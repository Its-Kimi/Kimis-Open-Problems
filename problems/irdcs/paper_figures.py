"""Deterministic vector figures for the IRDCS paper.

Data is read from the verifier source using literal AST extraction; no proof
scripts are executed, no synthetic observations are introduced. The same
ReportLab drawing is rendered to PDF and SVG. Glyph outlines use the exact
publication font instances, so SVG viewers cannot substitute fonts.
"""
import ast
from fractions import Fraction
from pathlib import Path
from functools import lru_cache

from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from reportlab.graphics.shapes import Drawing, Line, Circle, PolyLine, Polygon, Path as VPath
from reportlab.graphics import renderSVG
from reportlab.lib.colors import HexColor

INK=HexColor('#141820')
BLUE=HexColor('#315FCD')
SLATE=HexColor('#64748B')
GRID=HexColor('#D6DCE5')
AREA=HexColor('#E7ECF7')
LINK=HexColor('#A8B9DE')
PAPER=HexColor('#F9F9F7')

def literals(file,names):
    values={}
    for node in ast.parse(file.read_text(encoding='utf-8')).body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
            key=node.targets[0].id
            if key in names:
                if key in values: raise ValueError(f'Duplicate data field: {key}')
                values[key]=ast.literal_eval(node.value)
    if set(values)!=set(names): raise ValueError(f'Missing data: {set(names)-set(values)}')
    return values

@lru_cache(maxsize=24)
def face(path):
    f=TTFont(path)
    return f,f.getGlyphSet(),f.getBestCmap(),f['hmtx'].metrics,f['head'].unitsPerEm

class GlyphPen(BasePen):
    def __init__(self,glyphset,path,x,y,scale):
        super().__init__(glyphset)
        self.path,self.x,self.y,self.scale=path,x,y,scale
    def point(self,p):
        return self.x+p[0]*self.scale,self.y+p[1]*self.scale
    def _moveTo(self,p): self.path.moveTo(*self.point(p))
    def _lineTo(self,p): self.path.lineTo(*self.point(p))
    def _curveToOne(self,p1,p2,p3):
        self.path.curveTo(*self.point(p1),*self.point(p2),*self.point(p3))
    def _closePath(self): self.path.closePath()
    def _endPath(self): pass

def label(d,fonts,x,y,text,size=8.2,color=SLATE,font='InterRegular',align='left'):
    f,gs,cmap,metrics,upm=face(str(fonts/(font+'.ttf')))
    scale=size/upm
    names=[cmap[ord(c)] for c in text]
    width=sum(metrics[n][0] for n in names)*scale
    if align=='center': x-=width/2
    elif align=='right': x-=width
    for name in names:
        glyph=VPath(fillColor=color,strokeColor=None)
        gs[name].draw(GlyphPen(gs,glyph,x,y,scale))
        if glyph.operators: d.add(glyph)
        x+=metrics[name][0]*scale

def rule(d,x1,y1,x2,y2,color=GRID,width=.45):
    d.add(Line(x1,y1,x2,y2,strokeColor=color,strokeWidth=width))

def points_exact(vals):
    # Remove only exactly collinear interior knots; the represented function
    # is unchanged. The arithmetic test is on source integers.
    last=len(vals)-1
    return [(i,v) for i,v in enumerate(vals)
        if i in (0,last) or v-vals[i-1]!=vals[i+1]-v]

def function_panel(d,fonts,*,x,y,w,h,title,axis,vals,domain,denominator,yticks,xticks):
    xmin,xmax=domain
    ymax=yticks[-1][0]
    sx=lambda t: x+(t-xmin)/(xmax-xmin)*w
    sy=lambda t: y+t/ymax*h
    label(d,fonts,x,y+h+14,title,9.3,INK,'InterSemiBold')
    for v,t in yticks:
        yy=sy(v)
        rule(d,x,yy,x+w,yy,width=.4)
        label(d,fonts,x-7,yy-2.7,t,7.5,align='right')
    for v,t in xticks:
        xx=sx(v)
        rule(d,xx,y,xx,y-3,SLATE,.45)
        label(d,fonts,xx,y-13,t,7.5,align='center')
    xy=[]
    for i,v in points_exact(vals):
        xx=sx(xmin+(xmax-xmin)*i/(len(vals)-1))
        yy=sy(v/denominator)
        xy.extend((xx,yy))
    d.add(Polygon([x,y]+xy+[x+w,y],fillColor=AREA,strokeColor=None))
    # Gridlines remain visible below the curve even within the filled region.
    for v,_ in yticks[1:]:
        rule(d,x,sy(v),x+w,sy(v),GRID,.35)
    d.add(PolyLine(xy,strokeColor=BLUE,strokeWidth=1.2,strokeLineJoin=1))
    rule(d,x,y,x+w,y,SLATE,.6)
    rule(d,x,y,x,y+h,SLATE,.6)
    label(d,fonts,x+w/2,y-26,axis,9,INK,'STIXItalic',align='center')

def certificate_functions(root,fonts):
    data=literals(root/'verify_standalone.py',{'W','P','D'})
    W,P,D=data['W'],data['P'],data['D']
    assert len(W)==161 and len(P)==5121 and D==10**7
    assert min(W)>=0 and min(P)>=0 and W[-1]==P[0]==P[-1]==0
    d=Drawing(448,158)
    function_panel(d,fonts,x=31,y=33,w=172,h=102,title='A   Point weight w(t)',axis='t',
        vals=W[:0:-1]+W,domain=(-1,1),denominator=D,
        yticks=[(0,'0'),(.5,'0.5'),(1,'1.0'),(1.5,'1.5'),(2,'2.0')],
        xticks=[(-1,'−1'),(-.5,'−0.5'),(0,'0'),(.5,'0.5'),(1,'1')])
    function_panel(d,fonts,x=274,y=33,w=164,h=102,title='B   Modulus penalty p(d)',axis='d',
        vals=P,domain=(0,1),denominator=D,
        yticks=[(0,'0'),(.01,'0.01'),(.02,'0.02'),(.03,'0.03'),(.04,'0.04')],
        xticks=[(0,'0'),(.25,'0.25'),(.5,'0.5'),(.75,'0.75'),(1,'1')])
    rule(d,237,33,237,149,GRID,.5)
    return d

def finite_cover(root,fonts):
    data=literals(root/'verify_length146.py',{'N','PAIRS'})
    n,pairs=data['N'],data['PAIRS']
    assert n==146 and len(pairs)==55 and len({m for _,m in pairs})==55
    rows=[(m,list(range(a+1,n+1,m))) for a,m in sorted(pairs,key=lambda p:p[1])]
    assert all(0<=a<m<n for a,m in pairs)
    assert all(len(xs)>=2 for _,xs in rows)
    assert sorted(x for _,xs in rows for x in xs)==list(range(1,n+1))
    assert sum((Fraction(1,m) for m,_ in rows),Fraction())==Fraction(
        141815007225717785884648616779831710277,
        143753350989097891060894451413015058880)
    d=Drawing(448,240)
    x0,x1,y0,y1=35,436,37,206
    sx=lambda x:x0+(x-1)/(n-1)*(x1-x0)
    sy=lambda m:y1-(m-22)/(89-22)*(y1-y0)
    label(d,fonts,x0,226,'55 classes',10,INK,'InterSemiBold')
    label(d,fonts,x1,226,'146 points  ·  each covered once',8.4,SLATE,align='right')
    for m in [22,30,40,50,60,70,80,89]:
        yy=sy(m)
        rule(d,x0,yy,x1,yy,GRID,.35)
        label(d,fonts,x0-7,yy-2.7,str(m),7.6,align='right')
    for x in [1,25,50,75,100,125,146]:
        xx=sx(x)
        rule(d,xx,y0,xx,y1,GRID,.35)
        label(d,fonts,xx,y0-13,str(x),7.6,align='center')
    for m,xs in rows:
        yy=sy(m)
        rule(d,sx(xs[0]),yy,sx(xs[-1]),yy,LINK,.55)
        for x in xs:
            d.add(Circle(sx(x),yy,1.05,fillColor=BLUE,strokeColor=None))
    rule(d,x0,y0,x1,y0,SLATE,.55)
    rule(d,x0,y0,x0,y1,SLATE,.55)
    label(d,fonts,x0-16,y1+9,'m',9.4,INK,'STIXItalic',align='center')
    label(d,fonts,(x0+x1)/2,y0-27,'Point x',9,INK,'STIXRegular',align='center')
    return d

FIGURES={
    'certificate-functions':certificate_functions,
    'finite-cover':finite_cover,
}
DESCRIPTIONS={
    'certificate-functions':('Certificate functions','Left: even point-weight function on the interval from −1 to 1. Right: nonnegative modulus penalty on 0 to 1, with its own vertical scale. Both curves are exactly the piecewise-linear functions determined by the verifier’s nodal arrays.'),
    'finite-cover':('Verified 146-point covering system','Each horizontal row corresponds to a distinct modulus, ordered from 22 to 89. Blue dots indicate the members of each full residue class. Every integer from 1 to 146 appears exactly once.'),
}

def make(name,root,fonts):
    return FIGURES[name](root,fonts)

def write_svg(name,drawing,destination):
    from xml.sax.saxutils import escape
    destination.parent.mkdir(parents=True,exist_ok=True)
    svg=renderSVG.drawToString(drawing).replace('<title>...</title>','').replace('<desc>...</desc>','')
    # The PDF drawing is transparent; the standalone SVG has Soft Paper for theme-independent readability.
    title,description=DESCRIPTIONS[name]
    start=svg.index('>',svg.index('<svg'))+1
    svg=svg[:start]+f'\n<title>{escape(title)}</title>\n<desc>{escape(description)}</desc>\n<rect width="100%" height="100%" fill="#F9F9F7"/>'+svg[start:]
    destination.write_text(svg,encoding='utf-8',newline='\n')
