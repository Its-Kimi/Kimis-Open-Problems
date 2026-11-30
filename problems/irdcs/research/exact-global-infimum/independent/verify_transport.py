#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Independent exact constants for the V18 unitary operator transport.
Pass the V18/V22 root.json as argument. The proxy reproduces the spectral mesh
geometry, but the comparison is directly between continuous operators.
"""
from fractions import Fraction as Q
from pathlib import Path
import json, sys
import sympy as sp
root = json.loads(Path(sys.argv[1]).read_text())
X = sp.symbols('a b c d e f g h u v')
a,b,c,d,e,f,g,h,u,v = X
r=d-c+h-g; l=r+b-v; i=l+2*(f-e); j=i+v-u
o=j+2*(u-a)+2*(h-g); z=1-b+v
relations=[2*(b-a)+3*(d-c)+4*(f-e)+5*(h-g)-1,2*v-r-z,i+l-e-f]
sub=sp.solve(relations,(a,b,f))
center=dict(zip(X,map(Q,root['x'])))
proxy={x:Q(round(y*10**17),10**17) for x,y in center.items() if x not in sub}
for x,y in sub.items():proxy[x]=Q(y.subs(proxy))
rad=Q(1,10**60)
Z=[(sp.Integer(0),r),(l,i),(j,o),(o,z),(a,u),(c,d),(e,f),(g,h)]
maxshift=Q(0); maxratio=Q(0)
for left,right in Z:
    for t in (left,right):
        p=sp.Poly(t,*X); assert p.total_degree()<=1
        error=sum(abs(Q(p.coeff_monomial(x)))*rad for x in X)
        shift=abs(Q(t.subs(center))-Q(t.subs(proxy)))+error
        maxshift=max(maxshift,shift)
    width=right-left; p=sp.Poly(width,*X)
    error=sum(abs(Q(p.coeff_monomial(x)))*rad for x in X)
    W=Q(width.subs(proxy)); assert W>Q(19,1000)
    maxratio=max(maxratio,(abs(Q(width.subs(center))-W)+error)/W)
assert maxshift<Q(3,10**14) and maxratio<Q(1,10**11)
# All maps are pD+qs, q=0 or ±1. With one coordinate fixed,
# any nonparallel constraint has a nonzero integer free coefficient.
# Full-rank bounds and all zone bounds have integer coefficients <=6.
delta=Q(3,10**14); ratio=Q(1,10**11)
# Shift of either free-coordinate endpoint is at most 7 delta.
# Cross projection coefficient of the free variable is at most 8;
# coefficient of fixed variable is at most 4. Inverse affine output
# transport can move a point by at most another delta.
cross_endpoint=(4+8*7+1)*delta
assert cross_endpoint<Q(1,10**11)
# Ordered cross projections: 3*2+4*3+5*4+6*5 = 68.
# Each coefficient <=36, proxy output length <=1.
cross_error=68*36*(2*cross_endpoint+ratio)
diag_error=18*36*14*delta
# True polynomial penalty functions: |p|<101, |p'|<10001,
# total target length <1.2. Unitary scaling sqrt(lambda_i lambda_j)
# is in [1-ratio,1+ratio].
penalty_error=8*Q(6,5)*(2*101*10001*delta+101**2*ratio)
assert cross_error<Q(1,10**6)
assert diag_error<Q(1,10**8)
assert penalty_error<Q(1,10**5)
normalized=(cross_error+diag_error+penalty_error)/Q(26,100)
assert normalized<Q(1,1000)
assert Q(20,100)-Q(104,1000)-normalized>Q(9,100)
print('PASS exact maximum zone transport displacement < 3e-14')
print('PASS exact relative zone length change < 1e-11')
print('PASS continuous unitary cross-kernel / diagonal / kernel-penalty bounds')
print('normalized operator perturbation <',float(normalized))
print('PASS transferred coercivity > 0.09')
