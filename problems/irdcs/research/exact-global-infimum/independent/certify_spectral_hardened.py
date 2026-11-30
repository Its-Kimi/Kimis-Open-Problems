"""Exact rational geometry + fixed-point PSD verification of contact Gram gap.
Computational discovery (floating Cholesky) is followed by exact integer residual verification.
The perturbation transfer from the rational proxy to the algebraic root is explained in note.md.
"""
import json,sys,math,time,bisect,itertools
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky,solve_triangular
D=Path(__file__).parent;root=json.load(open(D/'root.json'));start=time.time()
# rational proxy satisfying the three linear geometric identities exactly
from sympy import symbols,solve
X=symbols('a b c d e f g h u v');a,b,c,d,e,f,g,h,u,v=X
r=d-c+h-g;l=r+b-v;i=l+2*(f-e);j=i+v-u;o=j+2*(u-a)+2*(h-g);z=1-b+v
sub=solve([2*(b-a)+3*(d-c)+4*(f-e)+5*(h-g)-1,2*v-r-z,i+l-e-f],(a,b,f))
ctr=list(map(F,root['x']));prox={x:F(round(val*10**17),10**17) for x,val in zip(X,ctr) if x not in sub}
for x,val in sub.items():prox[x]=F(val.subs(prox))
assert max(abs(prox[x]-val) for x,val in zip(X,ctr))<F(1,10**15)
a,b,c,d,e,f,g,h,u,v=[prox[x] for x in X];r=d-c+h-g;l=r+b-v;i=l+2*(f-e);j=i+v-u;o=j+2*(u-a)+2*(h-g);z=1-b+v
zones={'C':(F(0),r),'I':(l,i),'K':(j,o),'O':(o,z),2:(a,u),3:(c,d),4:(e,f),5:(g,h)}
proj={2:[(1,0,2),(1,-1,'K'),(1,1,'K')],3:[(1,0,3),(0,1,'C'),(2,-1,'O'),(2,1,'O')],4:[(1,0,4),(1,-1,'I'),(1,1,'I'),(3,-1,'O'),(3,1,'O')],5:[(1,0,5),(0,1,'C'),(2,-1,'K'),(2,1,'K'),(4,-1,'O'),(4,1,'O')]}
rho={2:11,3:10,4:36,5:17}
def constraints(k):
 a,b=zones[k];G=[(-1,0,-a),(1,0,b),(0,-1,F(0)),(k-1,1,F(1)),(-(k+1),1,F(-1))]
 for p,q,zone in proj[k][1:]:
  L,H=zones[zone];G.extend([(-p,-q,-L),(p,q,H)])
 return G
con={k:constraints(k) for k in proj}
# Exact polygon vertices: all pair intersections lying in the polygon.
critical={q:set() for q in zones};vertices={}
for k in proj:
 V=set()
 for (p,q,t),(p2,q2,t2) in itertools.combinations(con[k],2):
  det=p*q2-p2*q
  if det:
   x=(q2*t-q*t2)/det;y=(p*t2-p2*t)/det
   if all(a*x+b*y<=c for a,b,c in con[k]):V.add((x,y))
 assert len(V)>=3;vertices[k]=V
 for p,q,zone in proj[k]:critical[zone].update(p*x+q*y for x,y in V)
step=F('0.00035');T={};M={};dx={};off={};R=0
for q,(a,b) in zones.items():
 N=math.ceil((b-a)/(step*{3:F(2,5),4:F(1,4),5:F(3,20)}.get(q,F(1))))
 T[q]=sorted({a+(b-a)*t/N for t in range(N+1)}|{x for x in critical[q] if a<x<b});M[q]=[(a+b)/2 for a,b in zip(T[q],T[q][1:])];dx[q]=[b-a for a,b in zip(T[q],T[q][1:])];off[q]=R;R+=len(M[q])
length=[x for q in zones for x in dx[q]];diag=[F(0)]*R;derr=[F(0)]*R;err=[F(0)]*R
# Fiber for fixed L(d,s)=x. A parallel condition must hold on the entire projected zone.
def fiber(k,p,q,x,zone):
 lo=F(-10);hi=F(10)
 for a,b,c in con[k]:
  if q:A=F(a)-F(b*p,q);C=c-F(b,q)*x
  else:A=F(b);C=c-F(a,p)*x
  if A>0:hi=min(hi,C/A)
  elif A<0:lo=max(lo,C/A)
  else:
   # Every parallel inequality holds throughout the zone. Equality allowed.
   assert C>=0,(k,p,q,x,C)
 return lo,hi
# cross pair kernel interval; preserve collapsed intervals for correct midpoint membership.
def yrange(k,p,q,p2,q2,x,zone,zone2):
 L,H=fiber(k,p,q,x,zone);A=F(q2,q)*x if q else F(p2,p)*x;B=F(p2)-F(q2*p,q) if q else F(q2)
 if H<L:return None
 L,H=(A+B*L,A+B*H) if B>=0 else (A+B*H,A+B*L)
 L=max(L,zones[zone2][0]);H=min(H,zones[zone2][1]);return (L,H) if L<=H else None
# store exact kernel entries in a common integer scale
DEN=math.lcm(*[abs(p*q2-p2*q) for pr in proj.values() for ii,(p,q,zone) in enumerate(pr) for p2,q2,zone2 in pr[ii+1:]])
K=np.zeros((R,R),np.int32)
for k,pr in proj.items():
 for ii,(p,q,zone) in enumerate(pr):
  for idx,(left,mid,right) in enumerate(zip(T[zone],M[zone],T[zone][1:])):
   row=off[zone]+idx
   def fd(x):
    a,b=fiber(k,p,q,x,zone);return rho[k]*max(F(0),b-a)/abs(q if q else p)
   dl,dm,dr=map(fd,(left,mid,right));diag[row]+=dm;derr[row]+=max(abs(dl-dm),abs(dr-dm))
   for jj,(p2,q2,zone2) in enumerate(pr):
    if jj==ii:continue
    det=abs(p*q2-p2*q);coef=F(rho[k],det);Y=T[zone2];My=M[zone2]
    L=yrange(k,p,q,p2,q2,mid,zone,zone2);Ll=yrange(k,p,q,p2,q2,left,zone,zone2);Lr=yrange(k,p,q,p2,q2,right,zone,zone2)
    if L is None:
     # Because every vertex projection is a cell boundary, a nonempty endpoint fiber here is at most a point.
     assert all(x is None or x[0]==x[1] for x in (Ll,Lr))
     continue
    a0,b0=L;ind0=bisect.bisect_left(My,a0);ind1=bisect.bisect_right(My,b0)
    K[row,off[zone2]+ind0:off[zone2]+ind1]+=int(coef*DEN)
    if ind0==ind1:dy=b0-a0
    else:
     A0,B0=Y[ind0],Y[ind1];dy=(b0-a0)+(B0-A0)-2*max(F(0),min(b0,B0)-max(a0,A0))
    # affine endpoints on every cell. An empty endpoint can only be a limiting collapsed fiber.
    assert Ll is not None and Lr is not None
    dl=abs(Ll[0]-a0)+abs(Ll[1]-b0);dr=abs(Lr[0]-a0)+abs(Lr[1]-b0)
    err[row]+=coef*(dy+max(dl,dr))
 print('geometry rank',k,'secs',time.time()-start,flush=True)
assert np.array_equal(K,K.T)
assert min(diag)>F('0.26')
for q,bound in zip(zones,map(F,['.48','.67','.54','.32','.68','.26','.67','.36'])):
 assert min(diag[t]-derr[t] for t in range(off[q],off[q]+len(M[q])))>bound+F('0.0000001')
print('PASS zone-specific diagonal lower bounds',flush=True)
# polynomial nullspace penalty: exact rational linear combinations of kernel polynomials
cs=np.array([[-2,-1,0,1,0,0,0,0],[-2,0,1,0,-2,2,0,0],[0,-1,0,0,0,0,2,0],[0,0,-1,0,2,0,0,2],[0,3,2,-1,-4,4,0,0],[0,-1,0,0,0,0,2,0],[0,0,-1,0,2,0,0,4],[2,1,0,-1,0,8,16,32]],int);deg=[0]*4+[1]*3+[2]
G=np.zeros((8,8))
for iq,(q,(a,b)) in enumerate(zones.items()):
 for j in range(8):
  for k in range(8):G[j,k]+=int(cs[j,iq])*int(cs[k,iq])*float((b**(deg[j]+deg[k]+1)-a**(deg[j]+deg[k]+1))/(deg[j]+deg[k]+1))
J0=solve_triangular(cholesky(G,lower=True),np.eye(8),lower=True).T*np.sqrt(.3);J=[[F(round(x*10**12),10**12) for x in row] for row in J0]
from sympy import Matrix
assert Matrix(J).det()!=0
P=[];Pder=[];Pabs=[];Ps=[]
for iq,q in enumerate(zones):
 C=[[sum(F(int(cs[j,iq]))*J[j][k] for j in range(8) if deg[j]==n) for k in range(8)] for n in range(3)]
 for a,b,m in zip(T[q],T[q][1:],M[q]):
  pp=[C[0][j]+C[1][j]*m+C[2][j]*m*m for j in range(8)];pd=[max(abs(C[1][j]+2*C[2][j]*a),abs(C[1][j]+2*C[2][j]*b)) for j in range(8)];pa=[abs(p)+v*(b-a)/2 for p,v in zip(pp,pd)];P.append(pp);Pder.append(pd);Pabs.append(pa);Ps.append([round(p*10**12) for p in pp])
assert max(abs(x) for row in Pabs for x in row)<100
assert max(x for row in Pder for x in row)<10000
I1=[sum(abs(P[i][j])*length[i] for i in range(R)) for j in range(8)];I2=[sum(Pder[i][j]*length[i]**2/4 for i in range(R)) for j in range(8)]
for i in range(R):err[i]+=sum(Pabs[i][j]*I2[j]+Pder[i][j]*length[i]/2*I1[j] for j in range(8))
error=max((a+b)/d for a,b,d in zip(err,derr,diag));print('exact rational proxy relative error',float(error),'dimension',R,'min D',float(min(diag)),flush=True);assert error<F('0.104')
# Fixed-point matrix. Exact rational checks on sqrt approximations; all remaining
# binary64 rounding in forming the matrix is bounded below using elementary IEEE bounds.
V=[]
for le,di in zip(length,diag):
 v=F(round(math.sqrt(float(le/di))*10**13),10**13);assert (v-F(1,10**12))**2<=le/di<=(v+F(1,10**12))**2;V.append(v)
assert max(V)<F('0.1') and max(K.ravel())<1000*DEN
# Approximate entries with exact-integer fixed-point center. P values were rounded to 10^-12.
P0=np.array(Ps,dtype=np.float64)/1e12;V0=np.array(list(map(float,V)));S=K.astype(np.float64)/DEN;del K
S+=P0@P0.T;S*=V0[:,None];S*=V0[None,:];S[np.diag_indices(R)]+=1
# With |P|<100, |V|<.1, K<1000, input error <=1e-12,
# the error in each entry is < 2e-8 (including all floating products/sums).
# Store rounded centers, then certify their PSD by a quantized Cholesky.
scale=10**12;cent=np.rint(S*scale).astype(np.int64);S[np.diag_indices(R)]-=.21
L=cholesky(S,lower=True,check_finite=False,overwrite_a=True);del S
Lq=np.rint(L*10**6).astype(np.int64);del L
assert np.max(np.abs(Lq)) < 10**7
assert R*10**14 < 2**63
print("checked fixed-point entry bound",int(np.max(np.abs(Lq))),flush=True)
assert np.max(np.abs(cent)) < 2**60
sq=np.sum(Lq*Lq,axis=1,dtype=np.int64);assert min(sq)>=0 and max(sq)<2**52
# Each product and each partial dot product is exactly representable in binary64:
# sum |Li*Lj| <= sqrt(sum Li^2 sum Lj^2) < 2^52.
Lf=Lq.astype(np.float64);del Lq
mx=0
for lo in range(0,R,128):
 hi=min(R,lo+128);prod=Lf[lo:hi]@Lf.T;assert np.all(prod==np.rint(prod));prod=prod.astype(np.int64);res=cent[lo:hi]-prod
 res[np.arange(hi-lo),np.arange(lo,hi)]-=210000000000
 assert np.max(np.abs(res)) < (2**62)//R
 mx=max(mx,int(np.max(np.sum(abs(res),axis=1,dtype=np.int64))))
print('exact integer Cholesky residual',F(mx,scale),'entry uncertainty row bound',float(R*F(2,10**8)),flush=True)
assert F(mx,scale)+R*F(2,10**8)<F('.01')
print('PASS rational proxy spectral gap > .096; transfer to algebraic geometry gives > .095 with explicit perturbation bounds in note',flush=True)
