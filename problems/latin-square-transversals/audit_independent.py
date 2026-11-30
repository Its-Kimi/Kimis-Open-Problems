#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Independent all-parameter audit using parity-interval tilings and direct trades.

Does not import or call verify.py. Uses the published exact certificate data.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json

DATA = json.loads((Path(__file__).parent / "certificates.json").read_text())

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def latin(L):
    n = len(L)
    expected = set(range(n))
    require(all(set(row) == expected for row in L), "row permutation")
    require(all(set(col) == expected for col in zip(*L)), "column permutation")

def base_matrix(N, cfg):
    L = [[(r+c) % N for c in range(N)] for r in range(N)]
    for a, w, k in cfg["core"]:
        # Directly apply the cyclic row trades, then replace the patched columns.
        pairs = [(0,2),(1,3)] if k == 4 else [(0,2)]
        for b in range(1,N,2):
            c = (b+w) % N
            for i,j in pairs:
                L[a+i][c],L[a+j][c] = L[a+j][c],L[a+i][c]
        patch = DATA["F"] if k == 4 else DATA["G"]
        start = 0 if k == 4 else 13
        for j in range(k):
            for l,value in enumerate(patch[j]):
                c = (start+l+w) % N
                L[a+j][c] = (a+j+c+value) % N
    latin(L)
    return L

def centered(n, x):
    return (x+n//2)%n-n//2

def dev(N, cfg, r, c, t):
    n = N+4*t
    for a,w,k in cfg["core"]:
        if a <= r < a+k:
            b = (c-w)%n
            start = 0 if k == 4 else 13
            patch = DATA["F"] if k == 4 else DATA["G"]
            if start <= b < start+len(patch[0]):
                return patch[r-a][b-start]
            return ((2,2,-2,-2) if k == 4 else (2,0,-2))[r-a]*(b%2)
    return 0

def check_stability(N,cfg,r,c,k,d):
    # The residue is affine on intervals separated by wrapping and patch boundaries.
    # Since its slope is even, parity is fixed outside the patch.
    points={0}
    for a,w,size in cfg["core"]:
        if not a <= r < a+size:
            continue
        x=c-w
        require(0<=x<2*N and k in (0,2,4), "quotient range")
        for quotient,boundary in product((0,1),range(16)):
            rate=k-4*quotient
            if rate:
                root=Fraction(quotient*N+boundary-x,rate)
                floor=root.numerator//root.denominator
                points.update(t for t in (floor-1,floor,floor+1,floor+2) if t>=0)
        points.add(max(points)+1)
    for t in points:
        require(dev(N,cfg,r,c+k*t,t)==d,"piecewise-affine deviation stability")

def plus(a,b): return (a[0]+b[0],a[1]+b[1])
def at(a,t): return a[0]+a[1]*t
def positive(a,tmin=0): return a[1]>=0 and at(a,tmin)>=0

def partition(N,singletons,bands,name):
    # Divide each parity progression by two, then tile with adjacent integer intervals.
    for e in (0,1):
        intervals=[]
        for x in singletons:
            require(x[1]%2==0,"even singleton slope")
            if x[0]%2==e:
                lo=((x[0]-e)//2,x[1]//2)
                intervals.append((lo,plus(lo,(1,0))))
        for x in bands:
            require(x[1]%2==0,"even band slope")
            if x[0]%2==e:
                lo=((x[0]-e)//2,x[1]//2)
                intervals.append((lo,plus(lo,(0,1))))
        intervals.sort(key=lambda i:at(i[0],1))
        next_lo=(0,0)
        for lo,hi in intervals:
            require(lo==next_lo, name+" affine partition")
            require(at(hi,1)>at(lo,1),name+" positive interval")
            next_lo=hi
        require(next_lo==(N//2,2),name+" total extent")
        # At t=0 bands vanish; independently verify all singleton residues.
        require(sorted(x[0] for x in singletons if x[0]%2==e)==list(range(e,N,2)),name+" base partition")

def unpinned(lines,tmin):
    a=lines[0]
    # Any nonidentical affine pair is either parallel or has a unique rational root.
    for b in lines[1:]:
        if a==b: continue
        if a[1]==b[1]: return True
        t=Fraction(b[0]-a[0],a[1]-b[1])
        return t.denominator!=1 or t<tmin or any(at(x,t)!=at(a,t) for x in lines)
    return False

def verify_family(N,cfg):
    A,B,p=cfg["A"],cfg["B"],cfg["p"]
    require(A%2!=B%2 and 0<=A<B<=N+1,"row threshold")
    L=base_matrix(N,cfg)
    D=[[centered(N,L[r][c]-r-c) for c in range(N)] for r in range(N)]
    # Independently calculate extrema and gaps from the actual base square.
    maxs=[max(row) for row in D]; mins=[min(row) for row in D]
    require(sum(maxs)==N//2+1 and sum(mins)>-N//2,"base extremal sums")
    critical=[]
    for a,w,k in cfg["core"]:
        require(a+k<=A,"core before padding")
        j=2 if k==4 else 1
        b=3 if k==4 else 13
        r=a+j;c=(b+w)%N
        require(D[r][c]==maxs[r] and all(D[r][c]>v for c2,v in enumerate(D[r]) if c2!=c),"critical gap")
        critical.append(r)
        # Row multiset equalities of the finite patch before reduction modulo N.
        patch=DATA["F"] if k==4 else DATA["G"]
        base=(2,2,-2,-2) if k==4 else (2,0,-2)
        start=0 if k==4 else 13
        for j in range(k):
            bs=list(range(start,start+len(patch[j])))
            require(sorted(b+base[j]*(b%2) for b in bs)==sorted(b+patch[j][b-start] for b in bs),"integer row trade")
        for l in range(len(patch[0])):
            require(sorted(j+patch[j][l] for j in range(k))==list(range(k)),"integer column trade")
    require(len(set(critical))==3,"three different critical rows")
    # New swaps contribute +2 to the maxima sum and -2 to the minima sum per pair.
    # These are precisely the slopes of n/2+1 and -n/2+constant.
    R=(A,B,A+2,B+2)
    row_lines=[]; all_c=[]; all_bulk=[]
    for r in range(N):
        threshold=A if r%2==A%2 else B
        row_lines.append((r,4 if r>=threshold else 0))
    # New rows have step four; combine the two residue classes of each parity.
    # Use a direct parity partition for rows: the first inserted band starts
    # at each threshold and the second immediately after the first length-t band.
    partition(N,row_lines,[(A,0),(A,2),(B,0),(B,2)],"rows")
    for cert in cfg["certificates"]:
        C,h,P=(cert[x] for x in ("C","h","P"))
        require(sorted(P)==list(range(N)),"base column permutation")
        require(set(L[r][c] for r,c in enumerate(P))==set(range(N)),"base transversal")
        col_lines=[]; sym_lines=[]
        bulk_cols=[]; bulk_syms=[]
        for r,c in enumerate(P):
            slope=2*sum(c>=x for x in C if (x-c)%2==0)
            col_lines.append((c,slope))
            d=D[r][c]
            check_stability(N,cfg,r,c,slope,d)
            q=(r+c+d)//N
            s=(r+c+d-q*N,row_lines[r][1]+slope-4*q)
            require(positive(s) and positive((N-1-s[0],4-s[1])),"base symbol range")
            sym_lines.append(s)
        for j in range(4):
            # Minimum column occurs at i=t-1; maximum at i=0.
            bulk_cols.append((C[j],2*h[j]))
            # New rows from the A parity alternate the two swapped rows;
            # other rows are untouched. Column parity remains constant.
            d=(2 if j==0 else -2 if j==2 else 0) if C[j]%2==p else 0
            raw=(R[j]+C[j]-2+d,2*(h[j]+1))
            s=(raw[0]-h[j]*N,raw[1]-4*h[j])
            require(positive(s,1) and positive((N+1-s[0],2-s[1]),1),"new symbol band range")
            bulk_syms.append(s)
        partition(N,col_lines,bulk_cols,"columns")
        partition(N,sym_lines,bulk_syms,"symbols")
        all_c.append(col_lines)
        all_bulk.append([(C[j]-2,2*(h[j]+1)) for j in range(4)])
    require(all(unpinned([x[r] for x in all_c],0) for r in range(N)),"no pinned base row")
    require(all(unpinned([x[j] for x in all_bulk],1) for j in range(4)),"no pinned new row")
    print(f"N={N}: direct base trades, exact wrap breakpoints, parity interval tilings, and no-pinning roots PASS")

def verify30():
    n=30
    L=[[(r+c)%n for c in range(n)] for r in range(n)]
    for a,x in ((0,1),(4,8),(8,2)):
        for c in range(x%3,n,3):
            L[a][c],L[a+3][c]=L[a+3][c],L[a][c]
        for c in range(x,x+3):
            L[a][c],L[a+1][c]=L[a+1][c],L[a][c]
    for c in range(0,n,2):
        L[12][c],L[14][c]=L[14][c],L[12][c]
    latin(L)
    D=[[centered(n,L[r][c]-r-c) for c in range(n)] for r in range(n)]
    require(sum(map(max,D))==17 and sum(map(min,D))==-14,"order 30 extrema")
    for r,c in ((1,1),(5,8),(9,2)):
        require(D[r][c]==2 and all(v<=0 for j,v in enumerate(D[r]) if j!=c),"order 30 gap")
    Ts=[]
    for P in DATA["order30"]:
        require(sorted(P)==list(range(n)) and {L[r][c] for r,c in enumerate(P)}==set(range(n)),"order 30 transversal")
        Ts.append(set(enumerate(P)))
    require(not set.intersection(*Ts),"order 30 no pinned entry")
    print("n=30: directly executed trades, extrema, transversals, intersection PASS")

if __name__=="__main__":
    verify30()
    for N,cfg in sorted(DATA["families"].items()):
        verify_family(int(N),cfg)
    print("PASS: independent exact audit (unbounded integer parameter).")
