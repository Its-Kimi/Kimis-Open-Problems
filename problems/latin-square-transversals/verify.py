#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Exact certificate verifier for Conjecture 3 of Ghafari--Wanless (2026).
Python 3 standard library only.  No optimizer, random search, or floating point.
The finite checks establish the affine identities for all t>=0, not just
transversals of finitely many orders. See latin-square-transversals-paper.md for the argument.
"""

from pathlib import Path
import json

_DATA = json.loads((Path(__file__).parent / "certificates.json").read_text())
PATCH = tuple(map(tuple, _DATA["F"]))
SMALL = tuple(map(tuple, _DATA["G"]))
FAMILIES = {
    int(n): (f["A"], f["B"], f["p"], tuple(map(tuple, f["core"])),
             tuple((tuple(c["C"]), tuple(c["h"]), tuple(c["P"]))
                   for c in f["certificates"]))
    for n, f in _DATA["families"].items()
}
P30 = tuple(map(tuple, _DATA["order30"]))

def check(ok, message):
    if not ok:
        raise AssertionError(message)

def permutation(x,n):
    return sorted(x)==list(range(n))

def gadget(j,b,size):
    if size==4:
        return PATCH[j][b] if b<11 else (2,2,-2,-2)[j]*(b%2)
    return SMALL[j][b-13] if 13<=b<=14 else (2,0,-2)[j]*(b%2)

def verify_gadgets():
    for size,patch,columns,baseline in (
        (4,PATCH,range(11),(2,2,-2,-2)),
        (3,SMALL,range(13,15),(2,0,-2)),
    ):
        for j in range(size):
            check(sorted(b+baseline[j]*(b%2) for b in columns)==
                  sorted(b+gadget(j,b,size) for b in columns), 'patch preserves row multiset')
        for b in columns:
            check(sorted(j+gadget(j,b,size) for j in range(size))==list(range(size)), 'patch preserves column multiset')
        # Patch plus both parity types outside patch give all possible values.
        values=[[gadget(j,b,size) for b in range(28)] for j in range(size)]
        expect_max=(3,2,1,0) if size==4 else (2,1,0)
        expect_min=(0,0,-2,-2) if size==4 else (0,-1,-2)
        check(tuple(map(max,values))==expect_max, 'gadget maxima')
        check(tuple(map(min,values))==expect_min, 'gadget minima')
        j=2 if size==4 else 1
        check([b for b,v in enumerate(values[j]) if v==1]==[3 if size==4 else 13], 'unique critical cell')
    print('Gadgets: row/column multiset identities and extrema verified.')

def core_delta(n,r,c,gadgets):
    for a,q,k in gadgets:
        if a<=r<a+k:
            return gadget(r-a,(c-q)%n,k)
    return 0

def delta(N,t,r,c):
    A,B,p,gadgets,_=FAMILIES[N]
    n=N+4*t
    if A<=r<A+4*t and r%2==A%2 and c%2==p:
        return 2 if (r-A)%4==0 else -2
    return core_delta(n,r,c,gadgets)

def delta30(r,c):
    for a,x in ((0,1),(4,8),(8,2)):
        if r==a:
            if x<=c<=x+2:return 1
            return 3 if c%3==x%3 else 0
        if r==a+1 and x<=c<=x+2:return 2 if c==x else -1
        if r==a+3 and c%3==x%3:return -3
    if c%2==0 and r in (12,14):return 2 if r==12 else -2
    return 0

def verify_30():
    n=30
    D=[[delta30(r,c) for c in range(n)] for r in range(n)]
    L=[[(r+c+D[r][c])%n for c in range(n)] for r in range(n)]
    check(all(permutation(row,n) for row in L),'30 rows')
    check(all(permutation(col,n) for col in zip(*L)),'30 columns')
    check(sum(map(max,D))==17 and sum(map(min,D))==-14,'30 extrema')
    for r,c in ((1,1),(5,8),(9,2)):
        check(D[r][c]==2 and all(v<=0 for j,v in enumerate(D[r]) if j!=c),'30 critical gap')
    for p in P30:
        check(permutation(p,n) and permutation([L[r][c] for r,c in enumerate(p)],n),'30 witness')
    check(all(len({p[r] for p in P30})>1 for r in range(n)),'30 empty common intersection')
    print('n=30: exact Latin-square and three-transversal certificate verified.')

def slope(x,thresholds):
    return 2*sum(x>=a for a in thresholds[x%2])

def row_slope(r,A,B):
    return 4*int(r >= (A if r%2==A%2 else B))

def common_possible(lines,tmin):
    """Whether all integer affine forms a+b*t coincide at integer t>=tmin."""
    a,b=lines[0]; candidate=None
    for c,d in lines[1:]:
        if b==d:
            if a!=c:return False
        else:
            num,den=c-a,b-d
            if num%den:return False
            t=num//den
            if t<tmin or (candidate is not None and candidate!=t):return False
            candidate=t
    return True

def verify_family(N):
    A,B,p,gadgets,certs=FAMILIES[N]
    R=(A,B,A+2,B+2); d=(2,0,0,0)
    check(A%2!=B%2 and all(a+k<=min(A,B) for a,q,k in gadgets),'disjoint row gadgets and padding')
    check(all(0<=x<=N+1 for x in (A,B)), 'row insertion thresholds')
    check(sum(6 if k==4 else 3 for a,q,k in gadgets)==N//2+1,'family maximum')
    check(sum(-4 if k==4 else -3 for a,q,k in gadgets)>-N//2,'family minimum')
    all_base=[]; all_bulk=[]
    for C,h,P in certs:
        check(permutation(P,N),'base column permutation')
        check(C[0]%2==p and C[2]%2!=p,'bulk delta conditions')
        S=tuple(R[j]+C[j]-2+d[j]-N*h[j] for j in range(4))
        ct=[[None,None],[None,None]];st=[[None,None],[None,None]]
        for j in range(4):
            check(h[j] in (0,1),'band index')
            check(ct[C[j]%2][h[j]] is None,'column band uniqueness')
            check(st[S[j]%2][1-h[j]] is None,'symbol band uniqueness')
            ct[C[j]%2][h[j]]=C[j];st[S[j]%2][1-h[j]]=S[j]
        for th in (ct,st):
            for parity,(a,b) in enumerate(th):
                check(a is not None and b is not None and a%2==b%2==parity and parity<=a<=b<=N+parity,'ordered parity thresholds')
        bs=[]; rows=[]; base_symbols=[]
        for r,c in enumerate(P):
            D=core_delta(N,r,c,gadgets)
            s=(r+c+D)%N
            base_symbols.append(s)
            q=(r+c+D-s)//N
            cr=slope(c,ct); sr=slope(s,st); rr=row_slope(r,A,B)
            check(rr+cr-sr==4*q,'symbol affine coefficient identity')
            # Exact all-parameter check of the core delta. For t>=N+20,
            # b(t)=(c+cr*t-shift) mod (N+4*t) is either constant, or
            # beyond every patch column; its parity is constant. The
            # quotient by N+4*t is fixed there. Thus checking through
            # N+20 suffices; this is a finite reduction, not sampling.
            for a,shift,k in gadgets:
                if a<=r<a+k:
                    check(-N<shift<=0 and cr in (0,2,4),'stability hypotheses')
                    for t in range(N+21):
                        check(core_delta(N+4*t,r,c+cr*t,gadgets)==D,'core delta stability')
                    break
            bs.append((c,cr)); rows.append((r,rr))
        check(permutation(base_symbols,N),'base symbol permutation')
        all_base.append(bs)
        # Common bulk column offsets; the -2*i term is common to all.
        all_bulk.append([(C[j]-2,2*(h[j]+1)) for j in range(4)])
    for r in range(N):
        check(not common_possible([x[r] for x in all_base],0),'base rows have no universal cell')
    for j in range(4):
        check(not common_possible([x[j] for x in all_bulk],1),'bulk rows have no universal cell')
    print(f'N={N}: {len(certs)} affine transversal certificates verified for every n={N}+4t, t>=0.')


def transversals(n):
    """Generate the explicit certificates for any even n>=28."""
    if n==30:return [list(p) for p in P30]
    N=28 if n%4==0 else 34
    if n<N or (n-N)%4:raise ValueError('even n>=28 required')
    t=(n-N)//4; A,B,p,gadgets,certs=FAMILIES[N];R=(A,B,A+2,B+2)
    out=[]
    for C,h,P in certs:
        ct=[[None,None],[None,None]]
        for j in range(4):ct[C[j]%2][h[j]]=C[j]
        perm=[None]*n
        for r,c in enumerate(P):perm[r+row_slope(r,A,B)*t]=c+slope(c,ct)*t
        for j in range(4):
            for i in range(t):perm[R[j]+4*i]=C[j]+2*t*(h[j]+1)-2-2*i
        out.append(perm)
    return out

def check_instance(n,full_latin=False):
    ps=transversals(n)
    D=delta30 if n==30 else lambda r,c:delta(28 if n%4==0 else 34,(n-(28 if n%4==0 else 34))//4,r,c)
    for p in ps:
        check(permutation(p,n),'instance columns')
        check(permutation([(r+c+D(r,c))%n for r,c in enumerate(p)],n),'instance symbols')
    check(all(len({p[r] for p in ps})>1 for r in range(n)),'instance empty common intersection')
    if full_latin:
        L=[[(r+c+D(r,c))%n for c in range(n)] for r in range(n)]
        check(all(permutation(row,n) for row in L) and all(permutation(col,n) for col in zip(*L)),'instance Latin square')


def certificate_appendix():
    """Render the canonical JSON certificates as readable mathematical tuples."""
    def vector(items):
        return '(' + ','.join(map(str, items)) + ')'

    def display(name, values):
        return f'$$\n{name}={vector(values)}.\n$$'

    def permutation_parts(P, i):
        # Split long tuples at a fixed semantic boundary so both PDF and GitHub
        # can present them legibly; concatenate the two consecutive blocks.
        half = (len(P) + 1) // 2
        return '\n\n'.join((display(f'P^{{({i})}}_{{0:{half-1}}}', P[:half]),
                            display(f'P^{{({i})}}_{{{half}:{len(P)-1}}}', P[half:])))

    out = ['The notation $P^{(i)}_{a:b}$ denotes the tuple of columns '
           'in rows $a$ through $b$, inclusive, of witness $i$. '
           'Concatenating the two displayed pieces gives the full permutation. '
           'The vectors $C$ and $h$ are in the order $j=0,1,2,3$ of Section 5.']
    for N, (_, _, _, _, certs) in sorted(FAMILIES.items()):
        out.append(f'### Base order {N}')
        for i, (C, h, P) in enumerate(certs, 1):
            out.append(f'**Witness {i}.** $C={vector(C)}$, $h={vector(h)}$.')
            out.append(permutation_parts(P, i))
    out.append('### Exceptional order 30')
    for i, P in enumerate(P30, 1):
        out.append(f'**Witness {i}.**')
        out.append(permutation_parts(P, i))
    return '\n\n'.join(out)

def synchronize_paper_appendix(write=False):
    """Check or update only the generated certificate appendix."""
    paper = Path(__file__).with_name('latin-square-transversals-paper.md')
    text = paper.read_text(encoding='utf-8')
    start = '## Appendix. Explicit certificates\n\n'
    check(text.count(start)==1, 'unique appendix heading')
    prefix, _ = text.split(start)
    expected = prefix + start + certificate_appendix() + '\n'
    if write:
        paper.write_text(expected, encoding='utf-8')
    else:
        check(text == expected, 'paper appendix differs from exact certificate data')
    print('PASS: manuscript certificate appendix matches canonical data.')

if __name__=='__main__':
    import sys
    if sys.argv[1:] in (['--check-paper-appendix'], ['--write-paper-appendix']):
        synchronize_paper_appendix(write=sys.argv[1]=='--write-paper-appendix')
        sys.exit(0)
    if sys.argv[1:]:
        sys.exit('Usage: python verify.py [--check-paper-appendix|--write-paper-appendix]')
    verify_gadgets();verify_30();verify_family(28);verify_family(34)
    for n in range(28,202,2):check_instance(n,True)
    for n in (10000,10002,10004,10006,100000,100002):check_instance(n)
    print('Expanded-instance sanity checks passed (even orders 28–200 and six selected larger orders, up to 100,002).')
    print('Conjecture 3: all even n>=28 covered.')
