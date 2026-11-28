from pathlib import Path
from fractions import Fraction
import sympy as sp, json
D=Path(__file__).parent
x=sp.symbols('a b c d e f g h u v');a,b,c,d,e,f,g,h,u,v=x
r=d-c+h-g;l=r+b-v;i=l+2*(f-e);j=i+v-u;o=j+2*(u-a)+2*(h-g);z=1-b+v
E=[2*(b-a)+3*(d-c)+4*(f-e)+5*(h-g)-1,2*v-r-z,(i*i-l*l)/2-(f*f-e*e),(o*o-j*j)/2-(u*u-a*a)-2*(h*h-g*g),(z*z-o*o)/2-((3*v*v-3*u*u)/2-(j+u)*(v-u))-2*(d*d-c*c)-3*(f*f-e*e)-4*(h*h-g*g),(z**3-o**3-i**3+l**3-2*r**3)/3-(8*(d**3-c**3)+16*(f**3-e**3)+32*(h**3-g**3))/3-((3*v-j-u)**3-(2*u-j)**3)/9]
y=sp.symbols('m0:6');V=(*x,*y)
G=E+[( (-1 if k%2==0 else 1)-x[k]*sum(y[t]*sp.diff(E[t],x[k]) for t in range(6))) if k<8 else -sum(y[t]*sp.diff(E[t],x[k]) for t in range(6)) for k in range(10)]
def expr(t):
 if t.is_Integer:return f'({int(t)} : ℝ)'
 if t.is_Rational:return f'(({t.p} : ℝ) / {t.q})'
 if t.is_Symbol:return str(t)
 if t.is_Add:return '('+' + '.join(expr(e) for e in t.args)+')'
 if t.is_Mul:return '('+' * '.join(expr(e) for e in t.args)+')'
 if t.is_Pow:return f'({expr(t.base)} ^ {int(t.exp)})'
 raise ValueError(t)
root=json.load(open(D/'audit/v22/root.json'));centers=[Fraction(t) for t in root['x']+root['multipliers']]
S='''import IRDCS.Basic

/-! Exact 16-dimensional V19/V20 stationary system. This is a definition,
    not a proof of its existence or isolated-root uniqueness. -/
namespace IRDCS

noncomputable def stationarity (x : Fin 16 → ℝ) : Fin 16 → ℝ :=\n'''
S+='\n'.join(f'  let {t} := x {k}' for k,t in enumerate(V))+'\n'
S+='  ![\n'+',\n'.join('    '+expr(sp.factor(t)) for t in G)+'\n  ]\n\n'
S+='def rootCenter : Fin 16 → ℚ := ![\n'+',\n'.join(f'  ({q.numerator} : ℚ) / {q.denominator}' for q in centers)+'\n]\n\n'
S+='''def InRootBox (x : Fin 16 → ℝ) : Prop :=
  ∀ i, |x i-(rootCenter i : ℝ)| ≤ (1 : ℝ)/10^60

def IsCandidateRoot (x : Fin 16 → ℝ) : Prop :=
  InRootBox x ∧ ∀ i, stationarity x i = 0

noncomputable def candidate (x : Fin 16 → ℝ) : ℝ :=
  Real.log ((x 1*x 3*x 5*x 7)/(x 0*x 2*x 4*x 6))

/-- Exact root existence and isolation is a proof obligation, not an axiom. -/
def RootIsolationGoal : Prop := ∃! x : Fin 16 → ℝ, IsCandidateRoot x

/-- The extra rational endpoint identity (V21), derived directly from E1–E3.
    We state the simplified E3 identity, after cancellation of f-e. -/
theorem endpoint_relation (a b c d e f g h v : ℝ)
    (h1 : 2*(b-a)+3*(d-c)+4*(f-e)+5*(h-g)=1)
    (h2 : 2*v=(d-c+h-g)+(1-b+v))
    (h3 : 2*(d-c+h-g+b-v)+2*(f-e)=e+f) :
    4*a+6*c-6*d+5*e-7*f+10*g-10*h=0 := by linarith

end IRDCS
'''
(D/'IRDCS/Stationary.lean').write_text(S)
