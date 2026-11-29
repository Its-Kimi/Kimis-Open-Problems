#!/usr/bin/env python3
"""Generate kernel-checkable polynomial certificates for the original IRDCS question.
Every identity and positivity claim is rechecked in Lean; this generator is not trusted.
Requires SymPy. All coefficients and subdivisions are exact rationals."""
import sympy as S
from fractions import Fraction as Q
from math import comb
from itertools import product
from pathlib import Path
import numpy as np

C=Q(1001,1000)
P=[0]*40
# The integer bin penalties, scaled by 10000.
for j,p in {9:29,10:85,11:51,12:63,13:86,14:77,16:179,17:198,18:176,19:27,20:179,21:303,22:336,23:332,24:238}.items():P[j]=p
assert sum(P)==2359
a,b,c,e=map(S.Rational,['1.8556','-4.4080','4.1500','-1.5934'])
u,d,z,x,y,t=S.symbols('u d z x y t')
F=u*(a+b*(z+(u**2-d**2)/3)+c*(z**2+2*z*(u**2-d**2)+(u**2-d**2)*(3*u**2-7*d**2)/15)+e*(z**3+5*z**2*(u**2-d**2)+z*(u**2-d**2)*(3*u**2-7*d**2)+(u**2-d**2)*(3*u**4-18*u**2*d**2+31*d**4)/21))
def bern(poly,vs):
    p=S.Poly(poly,*vs); deg=p.degree_list()
    arr=np.zeros(tuple(v+1 for v in deg),dtype=object)
    for idx,coeff in p.terms():arr[idx]=Q(int(coeff.p),int(coeff.q))
    for dim,n in enumerate(deg):
        old=arr.copy()
        for idx in np.ndindex(arr.shape):
            j=idx[dim]
            arr[idx]=sum(old[idx[:dim]+(l,)+idx[dim+1:]]*Q(comb(j,l),comb(n,l)) for l in range(j+1))
    return deg,arr

def split_arr(arr,dim):
    aa=np.moveaxis(arr,dim,0); N=aa.shape[0]
    ll=np.empty_like(aa); rr=np.empty_like(aa); work=aa.copy()
    ll[0]=work[0];rr[-1]=work[-1]
    for i in range(1,N):
        work=(work[:-1]+work[1:])*Q(1,2)
        ll[i]=work[0];rr[-1-i]=work[-1]
    return np.moveaxis(ll,0,dim),np.moveaxis(rr,0,dim)

def rat(v):
    v=Q(v)
    return f'({v.numerator} : ℚ)' if v.denominator==1 else f'({v.numerator}/{v.denominator} : ℚ)'

def bern_expr(arr,vars):
    # Include binomial factors in the innermost constants.
    deg=tuple(i-1 for i in arr.shape)
    def rec(pre):
        j=len(pre)
        if j==len(vars):
            return rat(arr[pre]*S.prod(comb(n,k) for k,n in zip(pre,deg)))
        n=deg[j];v=vars[j];terms=[]
        for i in range(n+1):
            factors=[]
            if i:factors.append(f'{v}^{i}')
            if n-i:factors.append(f'(1-{v})^{n-i}')
            expr=rec(pre+(i,))
            if factors:expr='*'.join(factors)+'*('+expr+')'
            terms.append(expr)
        return ' + '.join(terms)
    assert arr.min()>=0
    return rec(())

out=["import IRDCS.MainPolynomial\n\nnamespace IRDCS.Main98\nopen scoped BigOperators\nset_option maxHeartbeats 0\nset_option maxRecDepth 10000\n"]
out.append('def pNumer : ℕ → ℕ\n'+''.join(f'  | {j} => {p}\n' for j,p in enumerate(P) if p)+'  | _ => 0\n')
out.append("""def penalty (j : ℕ) : ℚ := (pNumer j : ℚ)/10000

theorem penalty_nonneg (j : ℕ) : 0 ≤ penalty j := by
  unfold penalty
  positivity

theorem squared_le_of_abs {s l : ℚ} (h : |s| ≤ l) : s^2 ≤ l^2 := by
  have hl : 0 ≤ l := (abs_nonneg s).trans h
  have hm := mul_nonneg (sub_nonneg.mpr h) (add_nonneg hl (abs_nonneg s))
  nlinarith [sq_abs s]
""")
# Global tail: u=1+(2x-1)d, s²=y d², d=t/14.
_,tail=bern(S.Rational(C)-F.subs({u:1+(2*x-1)*t/14,d:t/14,z:y*(t/14)**2},simultaneous=True),(x,y,t))
assert tail.min()>0
out.append(f"""private theorem tail_unit (x y t : ℚ) (hx0 : 0≤x) (hx1 : x≤1)
    (hy0 : 0≤y) (hy1 : y≤1) (ht0 : 0≤t) (ht1 : t≤1) :
    mass (1+(2*x-1)*(t/14)) (t/14) (y*(t/14)^2) ≤ C := by
  have hx : 0 ≤ 1-x := sub_nonneg.mpr hx1
  have hy : 0 ≤ 1-y := sub_nonneg.mpr hy1
  have ht : 0 ≤ 1-t := sub_nonneg.mpr ht1
  apply sub_nonneg.mp
  calc
    0 ≤ {bern_expr(tail,['x','y','t'])} := by positivity
    _ = C - mass (1+(2*x-1)*(t/14)) (t/14) (y*(t/14)^2) := by
      unfold C mass
      ring

theorem tail_bound (d u s : ℚ) (hd0 : 0≤d) (hd1 : d≤1/14)
    (hu0 : 1-d≤u) (hu1 : u≤1+d) (hs : |s|≤d) :
    mass u d (s^2) ≤ C := by
  obtain ⟨t,ht0,ht1,ht⟩ := unitCoord hd0 hd1
  obtain ⟨x,hx0,hx1,hx⟩ := unitCoord hu0 hu1
  obtain ⟨y,hy0,hy1,hy⟩ := unitCoord (sq_nonneg s) (squared_le_of_abs hs)
  have ht' : d=t/14 := by linarith
  have hx' : u=1+(2*x-1)*d := by rw [hx]; ring
  have hy' : s^2=y*d^2 := by rw [hy]; ring
  rw [hx',hy',ht']
  exact tail_unit x y t hx0 hx1 hy0 hy1 ht0 ht1

""")
cells=0
min_coeff=None
def limtext(k,side,ds="d"):
    return f"(({k+1}:ℚ)*({ds})-1)" if side==0 else f"(1-({k-1}:ℚ)*({ds}))"
def generate_cell(k,j,side,lo,hi,yl,yh,arr):
    global cells,min_coeff
    cells+=1;min_coeff=arr.min() if min_coeff is None else min(min_coeff,arr.min())
    name=f'cell_{cells}'
    ds=f'({rat(lo)}+({rat(hi)}-{rat(lo)})*x)'
    ys=f'({rat(yl)}+({rat(yh)}-{rat(yl)})*v)'
    lim=limtext(k,side,ds)
    out.append(f"""private theorem {name} (d y : ℚ) (hl : {rat(lo)}≤d) (hh : d≤{rat(hi)})
    (hy0 : {rat(yl)}≤y) (hy1 : y≤{rat(yh)}) :
    mass (({k}:ℚ)*d) d (y*{limtext(k,side)}^2) ≤ C+d*penalty {j} := by
  obtain ⟨x,hx0,hx1,rfl⟩ := unitCoord hl hh
  obtain ⟨v,hv0,hv1,rfl⟩ := unitCoord hy0 hy1
  have hx : 0 ≤ 1-x := sub_nonneg.mpr hx1
  have hv : 0 ≤ 1-v := sub_nonneg.mpr hv1
  apply sub_nonneg.mp
  calc
    0 ≤ {bern_expr(arr,['x','v'])} := by positivity
    _ = C+{ds}*penalty {j}-mass (({k}:ℚ)*{ds}) {ds} ({ys}*{lim}^2) := by
      norm_num [C,penalty,pNumer,mass] <;> ring

""")
    return ('leaf',name)
def recurse(k,j,side,lo,hi,yl,yh,arr,depth=0):
    if arr.min()>=0:return generate_cell(k,j,side,lo,hi,yl,yh,arr)
    assert depth<16,(k,j,side,lo,hi,yl,yh,arr.min())
    options=[split_arr(arr,i) for i in [0,1]]
    dim=max(range(2),key=lambda i:min(z.min() for z in options[i]))
    aa,bb=options[dim]
    if dim==0:
        mid=(lo+hi)/2
        return ('split',0,mid,recurse(k,j,side,lo,mid,yl,yh,aa,depth+1),recurse(k,j,side,mid,hi,yl,yh,bb,depth+1))
    mid=(yl+yh)/2
    return ('split',1,mid,recurse(k,j,side,lo,hi,yl,mid,aa,depth+1),recurse(k,j,side,lo,hi,mid,yh,bb,depth+1))
def tree_proof(node,bounds,indent):
    if node[0]=='leaf':
        return ' '*indent+f'exact {node[1]} d y '+ ' '.join(bounds)+'\n'
    _,dim,mid,a,b=node
    var=['d','y'][dim]
    nm=f'h{indent}'
    A=list(bounds);B=list(bounds)
    A[dim*2+1]=nm;B[dim*2]=f'(le_of_lt (lt_of_not_ge {nm}))'
    return (' '*indent+f'by_cases {nm} : {var}≤{rat(mid)}\n'+' '*indent+'· '+tree_proof(a,A,indent+2).lstrip()+' '*indent+'· '+tree_proof(b,B,indent+2).lstrip())
regions={}
for k in range(2,15):
    for j in range(40):
        for side in [0,1]:
            lo=max(Q(j,40),Q(1,k+1) if side==0 else Q(1,k))
            hi=min(Q(j+1,40),Q(1,k) if side==0 else Q(1,k-1))
            if hi<=lo:continue
            lim=(k+1)*d-1 if side==0 else 1-(k-1)*d
            expr=S.Rational(C)+d*S.Rational(P[j],10000)-F.subs({u:k*d,z:y*lim**2},simultaneous=True)
            _,arr=bern(expr.subs(d,S.Rational(lo)+S.Rational(hi-lo)*x),(x,y))
            node=recurse(k,j,side,lo,hi,Q(0),Q(1),arr)
            name=f'bound_{k}_{j}_{side}'
            regions[k,j,side]=(name,lo,hi)
            out.append(f"""private theorem {name} (d y : ℚ) (hl : {rat(lo)}≤d) (hh : d≤{rat(hi)})
    (hy0 : 0≤y) (hy1 : y≤1) :
    mass (({k}:ℚ)*d) d (y*{limtext(k,side)}^2) ≤ C+d*penalty {j} := by
"""+tree_proof(node,['hl','hh','hy0','hy1'],2)+'\n')
# Dispatch concrete ranks and modulus bins, treating impossible intersections by linear arithmetic.
for k in range(2,15):
    out.append(f"""private theorem rank_{k} (j : ℕ) (d s : ℚ)
    (hd : 0<d) (hlo : 1<({k+1}:ℚ)*d) (hhi : ({k-1}:ℚ)*d<1)
    (hs1 : |s|≤1-({k-1}:ℚ)*d) (hs2 : |s|≤({k+1}:ℚ)*d-1)
    (hj : j<40) (hjl : (j:ℚ)/40≤d) (hjh : d<((j:ℚ)+1)/40) :
    mass (({k}:ℚ)*d) d (s^2) ≤ C+d*penalty j := by
  interval_cases j
""")
    for j in range(40):
        out.append('  · norm_num at hjl hjh\n')
        if not any((k,j,s) in regions for s in [0,1]):
            out.append('    exfalso\n    linarith\n');continue
        out.append(f'    by_cases hside : d < {rat(Q(1,k))}\n')
        for side in [0,1]:
            if (k,j,side) not in regions:
                out.append('    · exfalso\n      linarith\n');continue
            name,lo,hi=regions[k,j,side]
            lim=limtext(k,side)
            hs='hs2' if side==0 else 'hs1'
            out.append(f"""    · have hdl : {rat(lo)}≤d := by linarith
      have hdh : d≤{rat(hi)} := by linarith
      obtain ⟨y,hy0,hy1,hy⟩ := unitCoord (sq_nonneg s) (squared_le_of_abs {hs})
      have hz : s^2=y*{lim}^2 := by rw [hy]; ring
      rw [hz]
      exact {name} d y hdl hdh hy0 hy1
""")
out.append("""theorem polynomial_row_bound (k j : ℕ) (d s : ℚ)
    (hk : 2≤k) (hd : 0<d) (hlo : 1<((k:ℚ)+1)*d)
    (hhi : ((k:ℚ)-1)*d<1)
    (hs1 : |s|≤1-((k:ℚ)-1)*d) (hs2 : |s|≤((k:ℚ)+1)*d-1)
    (hj : j<40) (hjl : (j:ℚ)/40≤d) (hjh : d<((j:ℚ)+1)/40) :
    mass ((k:ℚ)*d) d (s^2) ≤ C+d*penalty j := by
  by_cases h : 15≤k
  · have hkR : (15:ℚ)≤(k:ℚ) := by exact_mod_cast h
    have hm := mul_le_mul_of_nonneg_right (show (14:ℚ)≤(k:ℚ)-1 by linarith) hd.le
    have ht := tail_bound d ((k:ℚ)*d) s hd.le (by linarith)
      (by linarith) (by linarith) (by linarith)
    exact ht.trans (le_add_of_nonneg_right (mul_nonneg hd.le (penalty_nonneg j)))
  · have hk' : k≤14 := by omega
    interval_cases k
""")
for k in range(2,15):
    if k==2:
        out.append('    · norm_num at hlo hhi hs1 hs2 ⊢\n      exact rank_2 j d s hd hlo (by simpa only [one_mul] using hhi) (by simpa only [one_mul] using hs1) hs2 hj hjl hjh\n')
    else:
        out.append(f'    · norm_num at hlo hhi hs1 hs2 ⊢\n      exact rank_{k} j d s hd hlo hhi hs1 hs2 hj hjl hjh\n')
out.append('\nend IRDCS.Main98\n')
print('Exact certificates:',cells,'minimum coefficient',min_coeff,'tail minimum',tail.min())
def generate(path):
    full=''.join(out)
    dest=Path(path).parent
    dest.mkdir(parents=True,exist_ok=True)
    split_at=full.index('private theorem tail_unit')
    tail_end=full.index('private theorem cell_1')
    base=full[:split_at]+'\nend IRDCS.Main98\n'
    (dest/'MainCertificateBase.lean').write_text(base,encoding='utf8')
    pre='import IRDCS.MainCertificateBase\n\nnamespace IRDCS.Main98\nopen scoped BigOperators\nset_option maxHeartbeats 0\nset_option maxRecDepth 10000\n\n'
    (dest/'MainCertificateTail.lean').write_text(pre+full[split_at:tail_end]+'\nend IRDCS.Main98\n',encoding='utf8')
    bounds_end=full.index('private theorem rank_2')
    dispatcher_start=full.index('theorem polynomial_row_bound')
    cellblocks=re.split(r'(?=private theorem cell_\d+|private theorem bound_\d+_)',full[tail_end:bounds_end])
    rankblocks=re.split(r'(?=private theorem rank_\d+)',full[bounds_end:dispatcher_start])
    grouped={2:[],3:[],4:[]}
    pending=[]
    for block in cellblocks:
        if block.startswith('private theorem cell_'):pending.append(block)
        elif block.startswith('private theorem bound_'):
            k=int(re.match(r'private theorem bound_(\d+)_',block)[1])
            group=2 if k==2 else 3 if k<=5 else 4
            grouped[group].extend(pending+[block]);pending=[]
    assert not pending
    for block in rankblocks:
        if not block:continue
        k=int(re.match(r'private theorem rank_(\d+)',block)[1])
        group=2 if k==2 else 3 if k<=5 else 4
        grouped[group].append(block.replace('private theorem rank_','theorem rank_',1))
    names=['MainCertificateRanks2','MainCertificateRanks3to5','MainCertificateRanks6to14']
    for group,name in zip([2,3,4],names):
        (dest/(name+'.lean')).write_text(pre+''.join(grouped[group])+'\nend IRDCS.Main98\n',encoding='utf8')
    Path(path).write_text(''.join(f'import IRDCS.{n}\n' for n in ['MainCertificateTail']+names)+'\nnamespace IRDCS.Main98\n'+full[dispatcher_start:],encoding='utf8')

if __name__=='__main__':
    import sys,re
    generate(sys.argv[1] if len(sys.argv)>1 else 'MainCertificates.lean')
