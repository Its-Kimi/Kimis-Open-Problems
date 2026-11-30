#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Exact rational interface checks for the all-length IRDCS proof.
Usage: python check_closure_interfaces.py path/to/extracted/v22
Checks the matching roots, density transport, zone separation, lattice bounds,
and fixed-width arithmetic envelope of the V18 density verifier.
Does not replace the original exact certificate programs.
"""
from fractions import Fraction as Q
from pathlib import Path
import json, sys, itertools
p=Path(sys.argv[1]); v20=p/'prior_v20'; v19=v20/'prior_v19'/'irdcs_v19'; v18=v19/'prior_v18'
roots=[q/'root.json' for q in (p,v20,v19,v18)]
assert all(f.read_bytes()==roots[0].read_bytes() for f in roots)
root=json.loads(roots[0].read_text()); x=list(map(Q,root['x'])); eps=Q(1,10**60)
class I:
    def __init__(self,l,h=None):self.l=Q(l);self.h=Q(l if h is None else h)
    def __add__(a,b):b=iv(b);return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):return a+-iv(b)
    def __rsub__(a,b):return iv(b)+-a
    def __mul__(a,b):
        b=iv(b);vs=[r*s for r in (a.l,a.h) for s in (b.l,b.h)];return I(min(vs),max(vs))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=iv(b);assert b.l*b.h>0;return a*I(1/b.h,1/b.l)
    def __rtruediv__(a,b):return iv(b)/a
    def absup(a):return max(abs(a.l),abs(a.h))
def iv(x):return x if isinstance(x,I) else I(x)
a,b,c,d,e,f,g,h,u,v=[I(t-eps,t+eps) for t in x]
r=d-c+h-g; l=r+b-v; i=l+2*(f-e); j=i+v-u; o=j+2*(u-a)+2*(h-g); z=1-b+v
kn=[I(0),r,l,i,j,o,z,I(1)];zones=[(I(0),r),(l,i),(j,o),(o,z),(a,u),(c,d),(e,f),(g,h)]
# Distinct-label rank-two pairs have a fixed physical labeling even under the shift.
eta=Q(1,10**6)
assert (o-j).l>8*eta and (z-l).l>8*eta
assert min((y-x).l for x,y in zip(kn,kn[1:]))>10*eta
assert min((b-v).l,(f-e).l)>Q(3,100)
# The two deterministic rank-two branches are genuinely ordered, positive s,
# and inside the full-class domain (the high end is an exact boundary).
for D,s in [(u,u-j),(v,2*v-j-u),(v,1-b)]:
    assert min(s.l,(1-D-s).l,(3*D-1-s).l)>0
assert (4*b-2).l>0
print('PASS common root, zone ordering, fixed-label separation and deterministic branches')
# Read the density proxy, verify every input coordinate and map break.
tokens=iter(map(int,(v18/'density_exact.txt').read_text().split()))
S0,V=next(tokens),next(tokens);assert S0==10**16 and V==10**15
jump=[Q(next(tokens),S0),Q(next(tokens),S0)]; truej=[2*u-j,3*v-j-u]
base=[next(tokens) for _ in range(4)]; assert all(0<t<40*V for t in base)
proxy=[];maxshift=Q(0);maxratio=Q(0);maxinput=0;maxkn=0
for q,(L,H) in enumerate(zones):
    l0,h0=[Q(next(tokens),S0) for _ in range(2)];proxy.append((l0,h0))
    A=[L,*truej,H] if q==3 else [L,H];B=[l0,*jump,h0] if q==3 else [l0,h0]
    for t,t0 in zip(A,B):maxshift=max(maxshift,(t-t0).absup())
    for s,t,s0,t0 in zip(A,A[1:],B,B[1:]):
        assert (t-s).l>0 and t0>s0
        maxratio=max(maxratio,((t-s)/(t0-s0)-1).absup())
    for mode in ('factor','correction'):
        m=next(tokens);assert m>1
        pairs=[(next(tokens),next(tokens)) for _ in range(m)]
        assert pairs[0][0]==l0*S0 and pairs[-1][0]==h0*S0
        assert all(0<=a0<=S0 for a0,b0 in pairs)
        assert all(s[0]<=t[0] for s,t in zip(pairs,pairs[1:]))
        if mode=='factor':assert min(y0 for x0,y0 in pairs)>0
        else:assert max(abs(y0) for x0,y0 in pairs)<V//10
        maxinput=max(maxinput,max(abs(b0) for a0,b0 in pairs));maxkn=max(maxkn,m)
        assert [Q(s[0],S0) for s,t in zip(pairs,pairs[1:]) if s[0]==t[0]]==(jump if q==3 else [])
assert next(tokens,None) is None
assert maxshift<Q(1,10**16) and maxratio<Q(1,10**12)
print('PASS exact density-proxy zone/jump displacement < 1e-16; all subinterval length ratios < 1e-12 from one')
# Validate the integer envelope of the fixed-width clipping code (64-bit long,
# signed 128-bit intermediates). Polygons start in [0,S]^2 and clipping keeps
# them there. Projection normals have p in [-6,6], q in [-1,1].
S=S0*120
# Bound all affine forms using rank-specific modulus upper bounds.
for k in range(2,6):
    Dmax=proxy[k+2][1]*S
    assert (k+1)*Dmax+2*S < 2**63
    # |diff| <= (k+1)Dmax + 2S, and both clipping products fit signed 128-bit.
    maxdiff=(k+1)*Dmax+2*S
    assert 2*S*maxdiff < 2**127
    # At most 4+5+2*(k)+2*(k+1) polygon sides after all halfplane/knot cuts.
    sides=4+5+2*k+2*(k+1)
    assert 2*sides*S*S < 2**127
assert S<2**63 and maxinput<2**63
print('PASS signed 64/128-bit clipping arithmetic envelope, max input knot count',maxkn)
# Check the constant margins used in the lattice inclusion, without any lattice search.
K=(-2,2,-3,3,-4,4,-5,5); A=(-1,1,-1,1,-2,2,-2,2); B=(-1,1,-2,2,-4,4,-6,6)
X=[I(t-eps,t+eps) for t in x[:8]]; q=sum(t*xx for t,xx in zip(A,X));gp=[bb*xx-(1-2*q)*aa for bb,xx,aa in zip(B,X,A)];gf=[(-1 if k%2==0 else 1)/xx for k,xx in enumerate(X)]
assert min(t.l for t in X)>Q('.198')+Q(13,10*4001)
assert max(t.absup() for t in gp)<8 and max(t.absup() for t in gf)<6
assert 3*14+Q(8,3)<46
assert 2*(1+Q(14,8)/(Q('.198')**2))<100
assert Q(8,5)<Q(5,3) and Q(8,3)<Q(5,3)**2
# Midpoint reciprocal sum bound, uniformly for n>=4001.
# l/n >= a-1.3/n, r/n <= b+1.3/n; correction <= C/n^2.
N=4001; E=Q(13,10*N); C=Q(0)
for L,U in zip(X[::2],X[1::2]):
    lower=L.l-E;upper=U.h+E
    minm=N*lower+Q(1,2)
    C+=(1/lower**2-1/upper**2)/(24*(1-1/(4*minm**2)))
assert C<1
print('PASS lattice gradient bounds and reciprocal quadrature constant < 1; outward constant',float(C))
print('PASS all closure interfaces')
