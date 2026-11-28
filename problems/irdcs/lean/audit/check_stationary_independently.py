import ast, itertools, json, re
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, localcontext
names=list('abcdefghuv')+[f'm{i}' for i in range(6)]
N=len(names)
Z=(0,)*N

class Poly(dict):
 def __new__(cls, *_): return dict.__new__(cls)
 def __init__(self, value=0):
  super().__init__(value if isinstance(value,dict) else ({Z:F(value)} if value else {}))
 def __add__(a,b):
  out=Poly(a)
  for x,c in Poly(b).items():
   out[x]=out.get(x,0)+c
   if not out[x]: del out[x]
  return out
 __radd__=__add__
 def __neg__(a): return Poly({x:-c for x,c in a.items()})
 def __sub__(a,b): return a+-Poly(b)
 def __rsub__(a,b): return Poly(b)+-a
 def __mul__(a,b):
  out={}
  for x,c in a.items():
   for y,d in Poly(b).items():
    k=tuple(i+j for i,j in zip(x,y))
    out[k]=out.get(k,0)+c*d
  return Poly({x:c for x,c in out.items() if c})
 __rmul__=__mul__
 def __truediv__(a,b): return a*F(1,b)
 def __pow__(a,n):
  out=Poly(1)
  for _ in range(n): out*=a
  return out
 def diff(a,k):
  return Poly({x[:k]+(x[k]-1,)+x[k+1:]:c*x[k] for x,c in a.items() if x[k]})

xs=[Poly({tuple(int(i==j) for i in range(N)):F(1)}) for j in range(N)]
a,b,c,d,e,f,g,h,u,v,*m=xs
r=d-c+h-g;l=r+b-v;i=l+2*(f-e);j=i+v-u;o=j+2*(u-a)+2*(h-g);z=1-b+v
E=[2*(b-a)+3*(d-c)+4*(f-e)+5*(h-g)-1,2*v-r-z,(i*i-l*l)/2-(f*f-e*e),(o*o-j*j)/2-(u*u-a*a)-2*(h*h-g*g),(z*z-o*o)/2-((3*v*v-3*u*u)/2-(j+u)*(v-u))-2*(d*d-c*c)-3*(f*f-e*e)-4*(h*h-g*g),(z**3-o**3-i**3+l**3-2*r**3)/3-(8*(d**3-c**3)+16*(f**3-e**3)+32*(h**3-g**3))/3-((3*v-j-u)**3-(2*u-j)**3)/9]
G=E+[((-1 if k%2==0 else 1)-xs[k]*sum(m[t]*E[t].diff(k) for t in range(6))) if k<8 else -sum(m[t]*E[t].diff(k) for t in range(6)) for k in range(10)]
lean=Path('IRDCS/Stationary.lean').read_text(encoding='utf8')
formulas=lean.split('![',1)[1].split(']',1)[0]
def parse(node):
 if isinstance(node,ast.Constant): return int(node.value)
 if isinstance(node,ast.Name): return xs[names.index(node.id)]
 if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub): return -parse(node.operand)
 assert isinstance(node,ast.BinOp),ast.dump(node)
 a,b=parse(node.left),parse(node.right)
 return {ast.Add:lambda:a+b,ast.Sub:lambda:a-b,ast.Mult:lambda:a*b,ast.Div:lambda:F(a,b) if isinstance(a,int) else a/b,ast.Pow:lambda:a**b}[type(node.op)]()
for k,(actual,expected) in enumerate(zip(formulas.split(','),G,strict=True)):
 expression=re.sub(r'\s*:\s*\u211d','',actual).replace('^','**').strip()
 assert parse(ast.parse(expression,mode='eval').body)==expected,k
print('PASS: all sixteen Lean stationary polynomials match the paper symbolically',flush=True)
data=json.loads(Path('audit/v22/root.json').read_text())
X=[F(t) for t in data['x']+data['multipliers']]
centers=lean.split('def rootCenter',1)[1].split('![',1)[1].split(']',1)[0]
assert [F(int(a),int(b)) for a,b in re.findall(r'\((-?\d+) : \u211a\) / (\d+)',centers)]==X
print('PASS: exact Lean root center matches the V22 data',flush=True)
R=F(1,10**60)
def mul(A,B):
 products=[a*b for a in A for b in B]
 return min(products),max(products)
pointpowers=[[x**e for e in range(5)] for x in X]
boxpowers=[]
for x in X:
 powers=[(F(1),F(1))]
 for e in range(4): powers.append(mul(powers[-1],(x-R,x+R)))
 boxpowers.append(powers)
def evaluate(p,interval=False):
 if interval:
  lo=hi=F(0)
  for es,c in p.items():
   term=(c,c)
   for k,e in enumerate(es):
    if e: term=mul(term,boxpowers[k][e])
   lo+=term[0]
   hi+=term[1]
  return lo,hi
 total=F(0)
 for es,c in p.items():
  for k,e in enumerate(es):
   if e: c*=pointpowers[k][e]
  total+=c
 return total
J=[[g.diff(k) for k in range(N)] for g in G]
with localcontext() as dc:
 dc.prec=85
 A=[[Decimal(q.numerator)/q.denominator for q in map(evaluate,row)]+[Decimal(i==j) for j in range(N)] for i,row in enumerate(J)]
 for i in range(N):
  k=max(range(i,N), key=lambda k:abs(A[k][i]))
  A[i],A[k]=A[k],A[i]
  a=A[i][i]; A[i]=[u/a for u in A[i]]
  for j in range(N):
   if j!=i:
    a=A[j][i]; A[j]=[u-a*v for u,v in zip(A[j],A[i])]
 M=[[F(v) for v in row[N:]] for row in A]
G0=list(map(evaluate,G))
D0=max(abs(sum(a*b for a,b in zip(row,G0))) for row in M)
IJ=[[evaluate(p,True) for p in row] for row in J]
Q=F(0)
for i in range(N):
 row=F(0)
 for j in range(N):
  lo=hi=F(i==j)
  for k in range(N):
   a,b=mul((-M[i][k],-M[i][k]),IJ[k][j]);lo+=a;hi+=b
  row+=max(abs(lo),abs(hi))
 Q=max(Q,row)
assert Q<F(1,2) and D0+Q*R<R
print('PASS: exact contraction in radius 1e-60', 'Q',float(Q), 'displacement',float(D0),flush=True)
def logbounds(q):
 t=(q-1)/(q+1); assert 0<t<1
 s=2*sum(t**(2*j+1)/F(2*j+1) for j in range(100))
 return s,s+2*t**201/(201*(1-t*t))
L=sum(logbounds((X[k+1]-R)/(X[k]+R))[0] for k in range(0,8,2))
U=sum(logbounds((X[k+1]+R)/(X[k]-R))[1] for k in range(0,8,2))
assert F('0.98626919248130224684213058411849')<L<U<F('0.98626919248130224684213058411850')
with localcontext() as dc:
 dc.prec=65
 for name,t in [('lower',L),('upper',U)]: print(name,Decimal(t.numerator)/t.denominator)
