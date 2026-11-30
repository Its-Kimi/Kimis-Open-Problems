# The exact global infimum of IRDCS heft

**Research:** Kimi ([GitHub](https://github.com/Its-Kimi) · [X/Twitter](https://x.com/KimiKnowsNothin))  
**Closure and verification addendum:** 30 November 2026  
**Scope:** computer-assisted mathematical proof, with fresh exact-arithmetic replay of the V22 dependency chain and a simplified upper-bound argument. No claim of independent specialist peer review or end-to-end Lean kernel verification.

This addendum consolidates and audits the exact-infimum investigation in [Kimi's Open Problems](https://github.com/Its-Kimi/Kimis-Open-Problems/tree/main/problems/irdcs). It preserves the original V22 archive and all inherited arguments. The repository preserves the [original archive](../archives/irdcs_v22_exact_global_infimum.zip), new verification source and fresh execution logs. It does not replace the independently formalized 0.98 theorem, and does not address the exact supremum or three-hit existence problem. The original research and V22 theorem are credited to Kimi; the present audit, simplifications and exposition were developed with AI assistance.

## 1. The theorem

Let an IRDCS on $[n]=\{1,\ldots,n\}$ be an exact partition into full restricted residue classes of distinct positive moduli, each containing at least two integers. Exclude the trivial modulus-one system when considering nontrivial existence; allowing it does not change the result. Write

$$
h(\mathcal R)=\sum_{R\in\mathcal R}\frac1{m_R},\qquad H_n=\inf_{\mathcal R\text{ on }[n]}h(\mathcal R),
$$

with $H_n=+\infty$ when no nontrivial system exists. Then

$$
\boxed{\inf_{n\ge1}H_n=\lim_{n\to\infty}H_n=H_* =\log\frac{bdfh}{aceg}.}
$$

The eight positive algebraic endpoints are defined by the isolated stationary solution in §2. The constant begins

$$
H_*=0.98626919248130224684213058411849244247914821529935213573\ldots.
$$

Every finite IRDCS has $h(\mathcal R)>H_*$. In particular, the infimum is transcendental and unattained. The proof also gives nontrivial systems at every sufficiently large integer length, of heft converging to $H_*$, with every modulus at least $c_0 n$ for some fixed $c_0>0$.

The proof consists of two independent branches: §§3–5 exclude every finite improvement; §§6–7 establish the approximation by genuine integer systems. No rounding assertion is used in the lower-bound branch.

## 2. Exact definition and isolation of the candidate

Let $X=(a,b,c,d,e,f,g,h,u,v)$ and set

$$
r=d-c+h-g,\quad l=r+b-v,\quad i=l+2(f-e),\quad j=i+v-u,
$$
$$
o=j+2(u-a)+2(h-g),\quad z=1-b+v.
$$

Define six polynomial expressions

$$
E_1=2(b-a)+3(d-c)+4(f-e)+5(h-g)-1,
$$
$$
E_2=2v-r-z,\qquad E_3=(i^2-l^2)/2-(f^2-e^2),
$$
$$
E_4=(o^2-j^2)/2-(u^2-a^2)-2(h^2-g^2),
$$
$$
E_5=(z^2-o^2)/2-(3v^2-3u^2)/2+(j+u)(v-u)-2(d^2-c^2)-3(f^2-e^2)-4(h^2-g^2),
$$
$$
\begin{aligned}E_6={}&(z^3-o^3-i^3+l^3-2r^3)/3\\&-[8(d^3-c^3)+16(f^3-e^3)+32(h^3-g^3)]/3\\&-[(3v-j-u)^3-(2u-j)^3]/9.\end{aligned}
$$

Write $F(X)=\log(b/a)+\log(d/c)+\log(f/e)+\log(h/g)$. The stationary equations are $E(X)=0$ and $\nabla F=J_E^\mathsf{T}\mu$, with six multipliers $\mu$. Multiplying the first eight stationarity equations by their corresponding positive coordinates clears all reciprocal denominators. These are sixteen polynomial equations over $\mathbb Q$ in sixteen unknowns.

Use the unique root in the closed box of radius $10^{-60}$ about the rational coordinates in `root.json` at the root of the V22 archive. The root files in V18, V19, V20 and V22 are byte-for-byte identical (SHA-256 `4321c8d0706078729bb2be9985344efc3bc23ab3edb941cf5fb59779f517d224`). `certify_root_tight.py` verifies an exact rational Banach contraction on the box. Specifically, for the polynomial map $G$ it constructs a rational matrix $M$ with $\|I-MJ_G\|_\infty<1/2$ throughout the box and verifies that the displacement of the center under $x\mapsto x-MG(x)$ is less than the radius times one minus the contraction bound. Invertibility of $M$ follows from the same bound at the center. The fixed point therefore solves the polynomial equations and is unique in the box. Numerical inverse discovery plays no role in the accepted inequalities.

The ordered-field formula specifying this unique point has rational parameters. The real algebraic numbers are a real closed field and the inclusion into $\mathbb R$ is elementary (quantifier elimination for real closed fields). Hence the formula has a solution in the real algebraic numbers; uniqueness in the real box identifies it with our root. This justifies algebraicity, not merely numerical isolation. The exact log-series certificate encloses $H_*=F(X)$ between

$$
0.98626919248130224684213058411849244247914821529935213573019289976833
$$

and

$$
0.98626919248130224684213058411849244247914821529935213573024760624856.
$$

The displayed interval is rounded outwards; the strict rational bounds used for profile exclusion are checked separately in `verify_profiles.py`. The proof uses the exact rational log-series intervals, not a decimal equality.

## 3. Exact dual and finite rigidity

### 3.1. Algebraic dual certificate

Set $K=-\mu_5>0$, $W=\mu_4$, $U=\mu_3$, $T=\mu_2$, $R=j+u=i+v$, $V=W-4KR$, and $S=(\mu_0-Wz+Kz^2)/(1-z)$. The folded weight $w$ has knots $(0,r,l,i,j,o,z,1)$, denoted $\kappa_0,\ldots,\kappa_7$, and polynomial pieces $w_q(t)=A_q+B_qt+C_qt^2$. Its even extension is used on $[-1,1]$ and its continuous zero extension outside that interval. The coefficients are

$$
B=(0,-S,-T,-V,-U,-W,-S),\qquad C=(-2K,0,-K,-3K,0,K,0).
$$

Set $A_5=\mu_0$, $A_6=S$ and determine the remaining constants backwards by continuity. The six envelope polynomials $Q$ have coefficients in constant, linear, quadratic order:

| Rank / branch | Modulus range | Coefficients |
| --- | --- | --- |
| 2 low | $[a,u]$ | $(2A_4,2B_4,0)$ |
| 2 middle | $[u,v]$ | $(A_3+A_5+(B_3-B_5)R+(C_3+C_5)R^2,-B_3+3B_5-(2C_3+6C_5)R,C_3+9C_5)$ |
| 2 high | $[v,b]$ | $(A_1+A_6,2B_1,0)$ |
| 3 | $[c,d]$ | $(A_0+2A_5,4B_5,8C_5)$ |
| 4 | $[e,f]$ | $(2A_2+2A_5,2B_2+6B_5,2C_2+18C_5)$ |
| 5 | $[g,h]$ | $(A_0+2A_4+2A_5,4B_4+8B_5,8C_4+32C_5)$ |

Write $p(D)=Q(D)-1/D$ in the four bands, zero elsewhere, with rank 2 split at $u,v$. `exact_dual_value.py` establishes continuity at switches and outer endpoints, $p\ge0$, and the identity

$$
I-\int_0^1p(D)\,dD=H_*,\qquad I=\int_0^1w(t)\,dt.
$$

For every full progression of rank $k\ge2$, normalized modulus $D$ and absolute midpoint $s$,

$$
1/(k+1)\le D\le1/(k-1),\qquad0\le s\le\min(1-(k-1)D,(k+1)D-1),
$$

one has

**Equation (1).**

$$
\sum_{j=0}^{k-1} w(s+(2j-k+1)D)\le1/D+p(D).
$$

Here the weight is even, so the folded and signed presentations are interchangeable. The rank 2–5 check uses all affine cuts at crossings of point arguments with weight knots or reflected knots, and includes band endpoints. On each cell the sum is quadratic in $(D,s)$; its maximum in $s$ is at an endpoint or a concave stationary line. The resulting univariate quadratic is checked against the active polynomial or, after multiplication by $D>0$, against 1 by cubic Bernstein bounds. Exact symbolic reductions justify zeros at the root; strict signs are rational interval comparisons. The rank 6–40 independent rational proxy check gives a strict $10^{-4}$ gap before an error less than $40\cdot2.03\cdot10^{-38}$. For rank at least 41, the composite midpoint estimate gives $D\sum w\le I+\mathrm{TV}(w')/(4\cdot40^2)<0.994306<1$. To obtain this estimate, integrate the hinge decomposition of the zero-extended weight over cells of width $2D$; a unit derivative jump contributes at most $(2D)^2/8$ to the cell error, then divide by two. This includes boundary cells since the weight is continuous and zero at the endpoints. All these certificate programs passed fresh replay.

The exact symbolic identity of the dual value in V20 is independent of primal feasibility: it verifies $I=\sum\int Q$ over the six branch ranges, so subtracting $\int p$ gives precisely the integral of $1/D$ over the four bands. No optimization-stationarity assumption is used as a substitute for dual feasibility.

### 3.2. The quadrature budget

For a finite cover of length $n$, put $D=m/n$ and send its point $x$ to $t_x(\theta)=-1+2(x-1+\theta)/n$ for $0<\theta<1$. Write an overbar for shift averaging. Define the nonnegative slack

$$
L=\sum_{R\text{ selected}}(1/D+p(D)-\overline{\sum_{x\in R}w(t_x)})+\sum_{m\text{ unused}}p(m/n).
$$

Since each point occurs once and each modulus at most once, averaging yields the exact identity

**Equation (2).**

$$
n(h-H_*)=L-n\left(\frac1n\sum_{m=1}^{n-1}p(m/n)-\int_0^1p\right).
$$

For $p$ continuous, piecewise smooth and zero near the endpoints, twice integrating by parts against the periodic Bernoulli polynomial $B_2(t)=t^2-t+1/6$ gives

$$
n^2\left(\frac1n\sum p(m/n)-\int p\right)=-\frac12\sum_i J_iB_2(\{nX_i\})-\frac12\int B_2(\{nt\})p''_{\rm ord}(t)\,dt,
$$

where $J_i$ are its positive derivative jumps. This formula follows distributionally since $B_2(\{nt\})''=2n^2-2n\sum_{m\in\mathbb Z}\delta_{m/n}$. Integrate the ordinary second-derivative term against the continuous periodic antiderivative $B_3(\{nt\})/(3n)$, with $|B_3|\le1/12$, to bound its absolute value by $\mathrm{TV}(p''_{\rm ord})/(72n)$. `band_gap1000.py` verifies $\sum J_i<9.308123$ and $\mathrm{TV}(p''_{\rm ord})<626$. Thus for $n\ge1001$,

**Equation (3).**

$$
h>H_*-\frac{2}{5n^2},\qquad h<H_*\Longrightarrow nL<\frac25.
$$

For $n\ge10^{20}$ this last bound improves to $nL<0.3879$.

### 3.3. Rigidity from the strengthened hinge

The band-gap verifier gives a strict $1/2500$ gap outside the $10^{-3}$ enlargement of each rank 2–5 band, penalty at least $1/2500$ in its interior away from endpoints, and inward endpoint derivative of $Q(D)-1/D$ greater than $1/2$ in magnitude. Together with the higher-rank gap (and the stronger tail estimate), (3) implies that for a hypothetical improvement with $n\ge4001$ all selected classes have rank 2–5 and their modulus belongs to its own enlarged band. For high ranks the margin exceeds $0.4/n$ at this threshold. All interior moduli must be used. The four enlarged bands are disjoint.

For $\phi(t)=(|t|-r)_+$ and $\lambda=3/10$, the exact `hinge1000.py` certificate proves on those enlarged bands

**Equation (4).**

$$
\sum_j w(t_j)+\lambda\sum_j\phi(t_j)\le Q_k(D)+\lambda(2\lfloor k^2/4\rfloor D-2\lfloor k/2\rfloor r).
$$

The continued outer polynomial is used just outside its band. For each symmetric pair $x\le y$ of signed points, $\phi(x)+\phi(y)\ge y-x-2r$ by the triangle inequality. The odd center contributes a nonnegative amount. Thus the defect of the hinge comparison is nonnegative class by class. A selected outside modulus or omitted inside modulus at distance $\delta$ from a band endpoint costs at least $\delta/2$, using the derivative certificate and (4). Since $nL<0.4$, every change lies within $0.8/n$ of an endpoint, and the two immediately adjacent integers cannot both change (their distances add to $1/n$). This proves the four integer modulus bands are contiguous. If $[L_k,U_k]$ is one band, its two half-cell boundaries differ from the true outer endpoints by less than $1.3/n$.

Put $Q_n=\sum_R\lfloor k_R/2\rfloor$, $M_n=\sum_R\lfloor k_R^2/4\rfloor m_R$ and $\Delta=Q_n(n-Q_n)-M_n$. Pair the first and last members of each class, the second and next-to-last, and so forth. The sum of upper positions minus lower positions is $M_n$. The largest possible difference for two disjoint $Q_n$-element sets is $Q_n(n-Q_n)$, so $\Delta$ is a nonnegative integer. The total hinge defect averaged over the shift is exactly

$$
\frac{2\Delta}{n}+\frac{(n-2Q_n-nr)^2}{2n},
$$

by expanding $n\int_0^1(t-r)_+dt=n(1-r)^2/2$. Consequently

$$
\frac35\Delta+\frac3{20}(n-2Q_n-nr)^2+\text{nonnegative edge costs}<2/5.
$$

Thus $\Delta=0$. Equality in the extremal difference of sums forces the lower paired positions to be exactly the first $Q_n$ integers, the upper paired positions exactly the last $Q_n$, and the odd centers to be exactly the central block. In particular every paired point lies on its prescribed side of the midpoint throughout the shift (up to null endpoints). This yields the folded rank forms used below.

## 4. All finite lengths through $10^{27}$

### 4.1. Small lengths

For $2\le n\le4000$, the inherited exact finite dual checks, cardinality dynamic programming and complete profile checks exclude every cover with $h<0.986269192481303$, which is strictly greater than $H_*$. These were replayed. A new independent C++ verifier in this package also excludes every one of the 3999 lengths. Its proof is purely discrete and does not require the continuum dual.

In detail, for any integer point weights $w_x$, choose the integer scale $S_0=10^{12}$. For each modulus $m$ and allowable rank $k$, enumerate every full residue class of that rank and compute its maximum weight $W_{m,k}$. A selected rank-$k$ class has integer cost $\lfloor S_0 n/m\rfloor$ at most its scaled reciprocal cost. Thus an arbitrary cover has

$$
S_0nh\ge\sum_x w_x+\sum_m\bigl(\lfloor S_0n/m\rfloor-W_{m,k(m)}\bigr),
$$

where unused moduli contribute zero. Subtract the minimum option at each modulus to form nonnegative slack options. If the total slack required to reach the rational target is nonpositive, all covers are excluded. Otherwise an improving cover must use only options strictly below that budget and satisfy exact rank cardinality $n$. An integer dynamic program excludes inconsistent cardinalities. The residual option combinations are completely enumerated; for each the positional inequality in §3.3, the exact GMP reciprocal sum, or the sum of maximal admissible row weights excludes it. The proposal weights can be chosen by floating arithmetic because all proof-critical comparisons are recomputed from the integer weights themselves. Stored discrete certificates are rechecked directly over all residues. No numerical LP optimum is trusted. The independent replay reports 111 stored certificates, 3682 direct bounds, 156 cardinality exclusions, and 50 complete profile exclusions. The case $n=1$ is vacuous.

### 4.2. The finite lattice reduction

For $4001\le n\le10^{27}$ define the eight odd integers $q=(2L_2-1,2U_2+1,\ldots,2L_5-1,2U_5+1)$, write $X_8=(a,b,c,d,e,f,g,h)$, and set $e=q-2nX_8$. Introduce integer rows

$$
\begin{aligned}\mathbf K&=(-2,2,-3,3,-4,4,-5,5),\\\mathbf A&=(-1,1,-1,1,-2,2,-2,2),\\\mathbf B&=(-1,1,-2,2,-4,4,-6,6).\end{aligned}
$$

Define $Q(x)=\mathbf A\cdot x$ and $P(x)=\tfrac12\sum_i\mathbf B_i x_i^2-Q(x)(1-Q(x))$. The endpoint equations imply $\mathbf K\cdot X_8=1$, $P(X_8)=0$, and $r=1-2Q(X_8)$. The nontrivial polynomial identity $P(X_8)=0$ was freshly replayed by importing the symbolic preamble of `lattice_scan.py`. Exact point cardinality and zero positional defect give

$$
\mathbf K\cdot q=2n,\qquad \sum_i\mathbf B_i q_i^2=8Q_n(n-Q_n),\qquad Q_n=\mathbf A\cdot q/2.
$$

Since the total edge-change cost is less than $2/5$, there are distances $d_i\ge0$ with $\sum d_i<4/5$ and $|e_i|\le1+2d_i$. Hence $\|e\|_1<9.6$, $\|e\|_2^2<13.76$, $|e_i|<2.6$ and the hinge residual gives $|\mathbf A\cdot e|^2<8/3$. The exact quadratic identity $P(q/(2n))=0$ implies

$$
|\nabla P(X_8)\cdot e|<23/n.
$$

The midpoint reciprocal-sum bound for a contiguous band is

$$
0<\log\frac{U+1/2}{L-1/2}-\sum_{m=L}^U\frac1m\le\frac{(L-1/2)^{-2}-(U+1/2)^{-2}}{24(1-1/(4L^2))}.
$$

It follows from the odd-power logarithm series and the midpoint bound for the convex function $t^{-3}$. Summing over the four bands gives a total error less than $1/n^2$ (new independent outward constant $<0.751$ at $n=4001$). The universal estimate (3) and the assumption $h<H_*$ then imply $|F(q/(2n))-F(X_8)|<1/n^2$. Taylor's theorem on the positive coordinates, all greater than $0.198$, gives

$$
|\nabla F(X_8)\cdot e|<100/n.
$$

For each certified block $[N,U]\subseteq[4001,10^{27}]$, let $X_0$ be the rational root center, $e_0=q-(\mathbf K\cdot q)X_0$, and embed $q$ by the rational linear map

$$
v(q)=\left(\frac{\mathbf K\cdot q}{2U},\frac{e_0}{4},\frac{N\nabla P(X_0)\cdot e_0}{24},\frac{N\nabla F(X_0)\cdot e_0}{101},\frac{\mathbf A\cdot e_0}{2}\right).
$$

Round each matrix entry at scale $S=10^{90}$ to an integer, giving row vectors $M_i$. The norm of $\sum_iq_iM_i$ is strictly less than $\sqrt5 S$ for every hypothetical improvement. Indeed the coordinate errors between exact root and center are at most $2U10^{-60}$, the two gradient-transfer errors before multiplication by $N$ are at most $(128U+600)10^{-60}$ and $(96U+300)10^{-60}$, and the rounding error per output coordinate is at most $8U/S$ after scaling back. The root bounds and gradient magnitudes are checked exactly. The squared norm is bounded by $(1.0001)^2+14/16+1+1+(5/6)^2<5$.

The eight coordinates of $q$ are odd, so this is a finite affine-lattice enumeration. `verify_lattice.py` checks the stored unimodular transforms and enumerates each ellipsoid using exact Schur complements, with integer square-root outer bounds and exact squared norm checks. All postfilters are outward relaxations of the necessary inequalities. The 79 contiguous blocks cover exactly $4001$ through $10^{27}$. Fresh replay enumerated 79,250 lattice points and only five surviving profiles at lengths 5069, 5139, 10699, 13712, 45999. The five match the separate profile-exclusion input exactly. `verify_profiles.py` excludes each using rigorous log and midpoint intervals: one has heft above $H_*$, four are below the universal quadrature lower bound and hence cannot be genuine covers. This proves that no finite length through $10^{27}$ has heft below $H_*$.

## 5. All remaining lengths: seven-zone parity obstruction

The proof below is valid for every $n\ge10^{20}$, so overlaps §4 by seven orders of magnitude. It does not require any Diophantine assertion about unbounded lattice scales. Assume a hypothetical cover with $h<H_*$. Write $T_x=|2x-n-1|$. Use $\eta=10^{-6}$ and the folded midpoint forms below, which follow from zero positional defect:

| Rank / branch | Folded arguments | Assigned zone labels |
| --- | --- | --- |
| 2 low | $D-s,D+s$ | 4,4 |
| 2 middle | $D-s,D+s$ | 3,5 |
| 2 high | $D-s,D+s$ | 1,6 |
| 3 | $s,2D-s,2D+s$ | 0,5,5 |
| 4 | $D-s,D+s,3D-s,3D+s$ | 2,2,5,5 |
| 5 | $s,2D-s,2D+s,4D-s,4D+s$ | 0,4,4,5,5 |

### 5.1. From small slack to fixed assignments

`verify_zones.py` and `verify_polygons.py` independently certify the same rational contact-neighborhood classification. Their domains are the full-progression polygons with the additional bound $s\le D$ (even ranks) or $s\le2D$ (odd ranks), restricted to the designated outer band enlarged by $10^{-12}$. The rational proxies for knots, coefficients and branch endpoints have error less than $10^{-29}$. On every closed cell outside all allowed branch neighborhoods of radius $10^{-7}$, the polynomial proxy gap $Q(D)-\sum w(t_x(1/2))$ exceeds $10^{-16}$. The first verifier uses vertical cells; the second clips polygons by all affine cuts, checks area conservation and checks the quadratic minimum on edges and interior stationary points. Any singular-Hessian interior minimum extends along a constant line to the boundary. All allowed neighborhoods are closed, so boundary points are covered by the same conclusion. Both verifiers passed.

The actual gap of a hypothetical improvement is at most $L$ after averaging, including just outside an endpoint since the continued envelope there is at most $1/D$. The midpoint-to-average change is less than $1500/n$ from the Lipschitz bound 300 and rank at most five. The total proxy and shift error is less than $2000/n+8000\cdot10^{-29}<10^{-16}$. Therefore each class admits the indicated assignment, with its $D$ and folded points within $\eta$ of the assigned ranges throughout the shift. Different labels in rank 2 are separated by a fixed positive gap (the middle pair by $o-j$, the high pair by $z-l$); the new exact interface checker verifies both gaps. If a midpoint changes sign under shifting, only equal-label pair members can swap order, or the unequal-label inner and outer points retain their magnitude order by this separation. Odd central points use the even polynomial $w_0$. Thus the same physical labels work throughout the average.

### 5.2. Nonnegative slack and exact sorting

For each class, the sum of the assigned extended polynomials equals its assigned envelope, except for rank 2 middle where it equals

$$
Q_{\rm ass}(D)-2K(t_{\rm in}-(R-D))^2.
$$

This follows by direct quadratic expansion, with cancellation of midpoint terms for ranks 3–5 and the stationary quadratic for rank 2 middle. All knot derivative jumps of $w$ are downward. On the full $4\eta$ neighborhoods the difference of derivatives of the left and right extended pieces exceeds

$$
(c_1,\ldots,c_6)=(.6742,.0773,.0687,.1942,.1942,.2464),
$$

as certified exactly. Thus each eligible assigned extension is at least the true weight. At the two branch switches the derivative of right minus left envelope exceeds $.3884$ and $.8644$, respectively; the active envelope dominates any eligible continuation. Outside an outer endpoint the assigned continuation has $Q-1/D\le0$. These facts give the nonnegative decomposition

**Equation (5).**

$$
L\ge\text{branch-choice costs}+\sum_x\overline{w_{\ell(x)}(|t_x|)-w(|t_x|)}+\frac{2K}{n^2}\sum_{\rm middle}\delta_x^2,
$$

where $\delta_x=T_x-(nR-m)$ for the inner point of each middle class. Jensen's inequality applies because that point's signed coordinate is affine under shifting and its sign cannot change. The classification and strict slope bounds ensure every term is nonnegative.

Any inversion of adjacent branch assignments (a smaller modulus assigned middle and larger assigned low, or smaller high and larger middle) costs at least $.3884/n$ or $.8644/n$, because the wrong-branch distances add to at least $1/n$. This exceeds $L<.3879/n$. Nonadjacent low/high inversions are forbidden by separated branch ranges. Thus the rank-2 low, middle, high branches are three consecutive nonempty integer intervals; denote their counts $N_l,N_m,N_h$ and their half-cell split boundaries $u',v'$. Their shifts from $u,v$ are less than $2\eta$. The outer band boundaries are within $1.3/n$, and the certificates give $N_h>.09n$ and $N_4>.03n$.

For $1\le q\le6$, let $S_q$ be the points assigned label less than $q$, let $b_q=|S_q|$, and choose nested prefixes $P_q$ of the $b_q$ smallest folded coordinates. Put $b_0=0,b_7=n$. Then

$$
d_q=\sum_{x\in S_q}T_x-\sum_{x\in P_q}T_x\in2\mathbb Z_{\ge0}.
$$

The classification bounds imply $|b_q/n-\kappa_q|<2\eta$. Indeed all points of $S_q$ lie below the knot plus $\eta$, and all points outside it lie above the knot minus $\eta$, with at most two points of grid rounding. The prefix-sorted assignment therefore remains within $3\eta$ of its intended pieces throughout the shift. Zone zero contains exactly the central unpaired points, so $d_1=0$ by positional equality. Subtract the sum of sorted extended polynomials from the actual assigned sum and telescope in the label index. At each boundary pair the equal-cardinality sets $S_q\setminus P_q$ and $P_q\setminus S_q$. Their folded coordinates are ordered and within $4\eta$ of the knot. The average of each quadratic is its midpoint value plus its quadratic coefficient divided by $3n^2$; the added constants cancel in the paired difference. The slope bound and (5) yield

$$
nL\ge\sum_{q=1}^6c_qd_q.
$$

Because nonzero defects are at least two, $d_4=d_5=d_6=0$ and $d_2,d_3\in\{0,2,4\}$.

Set $C_*=N_3+N_5$ (the number of odd centers), with $C_*\equiv n\pmod2$. The zone counts are

$$
b_1=C_*,\ b_2=C_*+N_h,\ b_3=b_2+2N_4,\ b_4=b_3+N_m,\ b_5=b_4+2(N_l+N_5),\ b_6=n-N_h.
$$

Write $\chi(B)=1$ when $B\not\equiv n\pmod2$, otherwise zero, and $\epsilon=n\bmod2$. Direct summation of the folded integer grid gives the exact prefix moments

**Equation (6).**

$$
P_1(B)=\frac12B^2+\frac12(\chi(B)-\epsilon),\qquad P_2(B)=\frac13B^3+(\chi(B)-1/3)B.
$$

For even $n$ the sorted grid is $1,1,3,3,\ldots$; for odd $n$ it is $0,2,2,4,4,\ldots$. Summing the arithmetic and square sequences proves (6) for every prefix, not merely the tested small grids.

Each high rank-2 pair has folded sum $2m$. Let $L_h$ be the smallest high modulus. Using $d_1=d_6=0$ and the first formula in (6),

$$
N_h(L_h+U_2)=P_1(b_2)-P_1(b_1)+P_1(n)-P_1(b_6)+d_2=N_h(n+C_*)+d_2.
$$

As $N_h>4$, divisibility forces $d_2=0$ and $L_h+U_2=n+C_*$. Thus $N_h$ is odd, and $\chi(b_2)=\chi(b_3)=\chi(b_6)=1$. Rank-four inner pairs also have folded sum $2m$, so

$$
N_4(L_4+U_4)=P_1(b_3)-P_1(b_2)+d_3=2N_4(b_2+N_4)+d_3.
$$

Since $N_4>4$, $d_3=0$. All six defects vanish. Exact sorting means zones consist of consecutive folded positions, with possible ties only at their boundaries. A boundary $B$ with $\chi(B)=1$ splits the signed pair $\pm B$; no other signed pair is split there. The central block is symmetric.

### 5.3. Odd middle count

Suppose $N_m$ is odd. Then $\chi(b_4)=\chi(b_5)=0$ and only $b_2,b_3,b_6$ split. Let $\sigma\in\{-1,1\}$ be the sign of the middle inner point at $b_3$. Rank-four inner pairs have one positive and one negative member by positional equality; consequently the sign of their point at $b_2$ must be $\sigma$, opposite their point at $b_3$. The high inner zone thus receives sign $-\sigma$ at $b_2$, and the high outer zone receives $\sigma$ at $b_6$. The shared outer zone gets $-\sigma$ at $b_6$. Every unsplit pair contributes zero to signed count and first moment. Therefore the middle inner signed sum and count are $\sigma b_3$ and $\sigma$. The rank-four inner signed sum is $\sigma(b_2-b_3)$, while the shared outer signed sum is $-\sigma b_6$.

Odd centers constitute the symmetric central block, so their total signed sum is zero; the sum of their rank-three and rank-five outer pairs is twice that, zero. A rank-four outer pair has the same signed sum as its inner pair. Subtracting these contributions from the shared outer sum, the middle outer signed sum is $-\sigma(b_6+b_2-b_3)$.

For a middle class write $T$ for its raw inner magnitude, $\varepsilon$ for its sign and $\delta'=T-(nR'-m)$, with $R'=b_3/n+v'$. Its signed outer point equals $-\varepsilon(2m-T)$. Summing gives

$$
-\sigma(b_6+b_2-b_3)=3\sigma b_3-2nR'\sigma-2\sum\varepsilon\delta',
$$

hence

$$
2\sum\varepsilon\delta'=\sigma(b_6+b_2-2nv')=\sigma N_h.
$$

The last identity uses $b_6+b_2=n+C_*=L_h+U_2$ and $2nv'=2L_h-1$. The actual deviation $\delta=\delta'+n(R'-R)$ changes the signed sum by at most $n|R'-R|$ since the signed count is $\sigma$. The boundary estimates give $|R'-R|<4\eta$, $N_h/n>b-v-4\eta$ and $N_m/n<v-u+4\eta$. Cauchy–Schwarz in (5) yields

$$
nL\ge\frac{2K}{n}\sum\delta^2\ge\frac{2K((b-v)/2-10\eta)^2}{v-u+10\eta}>0.4514.
$$

The final strict rational interval comparison was certified (lower estimate $0.45145092879061494$). This contradicts $nL<0.3879$.

### 5.4. Even middle count

Suppose $N_m$ is even. The split vector is now $(0,1,1,1,1,1)$ at $b_1,\ldots,b_6$. The exact point polynomial identity at the midpoint gives

$$
nh=\sum_xw_{\ell(x)}(T_x/n)-\sum_{m\text{ selected}}p_{\rm ass}(m/n)+\frac{2K}{n^2}\sum_{\rm middle}\delta^2,
$$

where $p_{\rm ass}=Q_{\rm ass}-1/D$ uses the assigned branch polynomial. Set

$$
W'=\sum_{q=0}^6\int_{b_q/n}^{b_{q+1}/n}w_q(t)\,dt,
$$

and let $P'$ be the integral of the assigned penalties over the six shifted subbands with normalized half-cell boundaries. Every shifted point boundary is within $2\eta$ of the true knot. The downward derivative jumps imply $W'\ge I$ because the assigned continuation is at least the true piece on every shifted strip. The switch and endpoint derivative inequalities give $P'\le\int p$: a wrong continuation near an internal switch is dominated by the true active envelope, an outside continuation is nonpositive, and any omitted part of the true band is nonnegative. The shifted outer bands remain disjoint. Thus, defining

$$
E_w=n(\sum_xw_{\ell(x)}(T_x/n)-nW'),\qquad E_p=n(\sum_mp_{\rm ass}(m/n)-nP'),
$$

we have $n^2(h-H_*)\ge E_w-E_p$. Summing the exact prefix formulas (6) zone by zone gives

$$
E_w=\sum_{q=1}^6\left[\tfrac12(B_{q-1}-B_q)\chi(b_q)+(C_{q-1}-C_q)(\chi(b_q)-1/3)b_q/n\right].
$$

The endpoints vanish since $B_0=C_6=0$, $b_0=0$, and $\chi(n)=0$. Substituting the split vector and boundary intervals gives $E_w>0.4192$ by exact rational interval arithmetic.

Each normalized modulus cell lies above $0.19$, so $|p_{\rm ass}'''(D)|=6/D^4<5000$. Taylor's theorem on each midpoint cell of width $1/n$ and a Riemann-sum bound for $p_{\rm ass}''$ give

$$
E_p\le-\frac1{24}\sum_{\rm subbands}[p_{\rm ass}'(U')-p_{\rm ass}'(L')]+\frac{5000}{n}.
$$

In detail the cell integral remainder after the quadratic term is at most $5000/(192n^4)$, and the normalized sum of second derivatives differs from its integral by at most $5000/(2n)$. Summing at most $n$ cells, multiplying by $n^2$, and taking the above conservative bound yields the displayed inequality. Evaluate $p'_{\rm ass}=Q'_{\rm ass}+1/D^2$ at intervals of radius $2\eta$ about the branch endpoints. The exact verifier gives $E_p<0.3880$ (outward estimate $0.3879519167492649$). Hence

$$
n^2(h-H_*)>0.0312,
$$

contradicting $h<H_*$. Both parities are impossible. Combining with §4 proves the unconditional all-length lower bound $h\ge H_*$.

## 6. Exact positive continuum feasibility

The upper bound is not obtained by treating a fractional solution as an integer cover. First construct a genuine feasible measure on the full-progression polygons. Then prove a rounding and exact-completion theorem (§7) for this measure. This section uses the contact data of V18 with its now-completed density verification.

### 6.1. Contact measure

Use normalized coordinates $[0,1]$ for points and $D$ for normalized modulus. Full rank-$k$ progressions have parameters $(a_0,D)$ in

$$
P_k=\{(a_0,D):0\le a_0\le D,\ a_0+(k-1)D\le1\le a_0+kD\},
$$

with signed centered midpoint $s$ in the equivalent reflected coordinate system. In the folded coordinates $t=|2x-1|$, use the four contact polygons obtained by imposing the indicated zone bounds on all projections, in addition to the full-progression inequalities in §3.1. The target zones, in order, are

$$
C=[0,r],\ I=[l,i],\ K_0=[j,o],\ O=[o,z],\ M_2=[a,u],\ M_3=[c,d],\ M_4=[e,f],\ M_5=[g,h].
$$

The projection lists for the four remaining pieces are:

| Rank | Modulus projection | Point projections |
| --- | --- | --- |
| 2 low | $D\to M_2$ | $D\pm s\to K_0$ |
| 3 | $D\to M_3$ | $s\to C$, $2D\pm s\to O$ |
| 4 | $D\to M_4$ | $D\pm s\to I$, $3D\pm s\to O$ |
| 5 | $D\to M_5$ | $s\to C$, $2D\pm s\to K_0$, $4D\pm s\to O$ |

Use the two remaining rank-two branches deterministically, with Lebesgue modulus marginal: $s=2D-R$ for $D\in[u,v]$ and $s=1-b$ for $D\in[v,b]$. The first branch maps its inner point to $[i,j]$ with density one and its outer point to $[2u-j,3v-j-u]$ with density $1/3$. The high branch maps its two points to $[r,l]$ and $[z,1]$, each with density one, by $E_2=0$. These progressions satisfy the full-progression inequalities: they are affine in $D$, so endpoint checks suffice; at $D=b$, $s=1-b$ meets the last-point boundary. The exact geometric checks passed. The target density vector $b_0$ on the eight remaining zones is one except on $[2u-j,3v-j-u]\subset O$, where it is $2/3$.

### 6.2. A useful simplification of the adjoint-kernel argument

Write $\rho=(11,10,36,17)$. Let the source Hilbert space be the direct sum of $L^2(P_k,\rho_k\,dD\,ds)$ on the four contact polygons, and the target be the direct sum of the eight ordinary zone $L^2$ spaces. Let $A$ send ratio densities $f$ to the sum of their point and modulus projection densities, so the projected measure is $\rho_k f_k\,dD\,ds$. Every fiber has a bounded length, and the projection coefficients allow a free coordinate with Jacobian one. Cauchy–Schwarz on these fibers proves that $A$ is bounded. Its adjoint $A^*$ sums the corresponding zone functions along each list of projections.

The eight polynomial vectors below, multiplied componentwise by $t^j$ for the indicated degree, satisfy $A^*p=0$ identically:

| Degree | Coefficient vectors in zone order |
| --- | --- |
| 0 | $(-2,-1,0,1,0,0,0,0)$; $(-2,0,1,0,-2,2,0,0)$; $(0,-1,0,0,0,0,2,0)$; $(0,0,-1,0,2,0,0,2)$ |
| 1 | $(0,3,2,-1,-4,4,0,0)$; $(0,-1,0,0,0,0,2,0)$; $(0,0,-1,0,2,0,0,4)$ |
| 2 | $(2,1,0,-1,0,8,16,32)$ |

For instance the degree-two vector on rank 4 gives $(D-s)^2+(D+s)^2-(3D-s)^2-(3D+s)^2+16D^2=0$. The finite symbolic identities for all four lists and all eight vectors were replayed. Their inner products with $b_0$ vanish by polynomial reduction of the integrated constant, linear and quadratic target moments using $E_1,\ldots,E_6$. The verifier divides $E_3$ by the strictly positive $f-e$ and uses the equivalent linear identity $i+l=e+f$. Thus the target is exactly orthogonal to these eight kernel vectors. The precise proof here does **not** need the converse claim that they span the whole adjoint kernel, nor any distributional classification of univariate functions.

Let $R_0=\sum_{j=1}^8 p_j\otimes p_j$ for the rational nonsingular linear combination of these vectors used by the spectral certificate. In particular $AA^*p_j=0$. The exact spectral certificate proves that $G+R_0$, where $G=AA^*$, is coercive. For any residual $e_0=b_0-Af$, we have $e_0\perp p_j$. Solve

$$
v=(G+R_0)^{-1}e_0.
$$

Taking the inner product of $(G+R_0)v=e_0$ with each $p_j$ gives $\langle R_0v,p_j\rangle=0$. Since $R_0v$ belongs to their span, it is zero. Consequently $Gv=e_0$ and

$$
A(f+A^*v)=b_0.
$$

This implication uses only the explicitly checked kernel vectors, target compatibility and coercivity. It bypasses the inherited proof of adjoint-kernel exhaustiveness.

### 6.3. Verified spectral gap and transport

On the target space, $G=D_0+K_1$ with $D_0$ the multiplication operator given by the sum of weighted fiber lengths. The off-diagonal terms $K_1$ have bounded symmetric cross-kernels: a pair of distinct linear projection maps $L,L'$ in rank $k$ contributes $\rho_k/|\det(L,L')|$ times the indicator of the image of the polygon under $(L,L')$. This is the change-of-variables formula, since the maps are distinct nonparallel directions. The diagonal terms are exactly the fibers. No discretization is used in this operator identity.

The certificate builds a rational proxy for the zones and polygons by rounding the free coordinates to $10^{-17}$ and solving the three linear geometric equations exactly. It partitions the eight zones at all projected polygon vertices and a rational mesh, making 4068 cells. Let $D_s$ be the exact fiber-length diagonal evaluated at cell midpoints; let $K_s$ be the exact step kernel at pairs of midpoints, and $R_s$ the analogous rank penalty. On each cell all fiber endpoints are affine (or the fiber is empty). The exact rowwise symmetric-difference, diagonal and polynomial-variation estimates give

$$
\sup_x\frac{|D_0(x)-D_s(x)|+\int|K_1(x,y)+R_0(x,y)-K_s(x,y)-R_s(x,y)|\,dy}{D_s(x)}<0.104
$$

on the proxy geometry. The normalized operator error is therefore less than $0.104$ by the weighted Schur test with weight $\sqrt{D_s}$. On cell-constant functions the normalized step operator is represented by

$$
I+\operatorname{diag}\sqrt{\ell/D_s}\,(K_s+R_s)\,\operatorname{diag}\sqrt{\ell/D_s},
$$

where $\ell$ is the cell length, and it is the identity on the orthogonal complement. The numerical Cholesky factor is only a proposal; rational square-root enclosures, fixed-point polynomial enclosures and the exact fixed-point factor residual prove the matrix is at least $0.20 I$. In the hardened replay the integer Cholesky residual maximum row sum divided by scale is $493871537/500000000000$; the uncertainty row sum is at most $4068\cdot2\cdot10^{-8}$; their sum is less than $0.01$. The comparison is to a factorization of the center minus $0.21I$, proving the claimed $0.20$ lower bound. The hardened checker adds explicit signed-integer overflow guards. Its binary64 dot products of integer factors are exact because the integer row squared norms are below $2^{52}$; Cauchy–Schwarz bounds the sum of absolute products for any pair of rows by $2^{52}$. No rounding order changes this exactness under ordinary binary64 arithmetic.

For clarity, the following independent continuous transport bound replaces any need to compare two differently sampled spectral meshes. Identify each true zone with its rational proxy by an increasing affine map, and use the corresponding unitary change of $L^2$ coordinates (including the square root of the length ratio). The displacement is less than $3\cdot10^{-14}$ and all relative length changes less than $10^{-11}$, verified exactly. Denote these bounds by $\delta$ and $\tau$. For a fixed projection, every nonparallel constraint in its free coordinate has integer coefficient of magnitude at least one, so its fiber endpoints move by at most $7\delta$. Parallel constraints hold throughout the zone: they are its own endpoint constraints, the nonnegative central coordinate, or the outermost full-progression bound already implied by the zone lying in $[0,1]$. Thus the bound applies also to empty/collapsed fibers by taking the positive part of their lengths.

A cross-projection interval endpoint, transported back to the proxy output coordinate, moves by at most $(4+8\cdot7+1)\delta<10^{-11}$. There are 68 ordered cross terms and every kernel coefficient is at most 36. Accounting for the unitary length factors, their row integral error is at most $68\cdot36(2\cdot61\delta+\tau)<10^{-6}$. The diagonal error is at most $18\cdot36\cdot14\delta<10^{-8}$. The eight polynomial penalty vectors have absolute value below 101 and derivative below 10001, so their additional row error is at most $8(1.2)(2\cdot101\cdot10001\delta+101^2\tau)<10^{-5}$. The exact new script `verify_transport.py` checks these inequalities, including $D_s>0.26$, and bounds the normalized additional operator error by less than $6.134\cdot10^{-6}$. It follows that on the true algebraic geometry

$$
D_s^{-1/2}(G+R_0)D_s^{-1/2}\succeq 0.09 I.
$$

The zone-specific lower bounds for both $D_s$ and $D_0$ are $(.48,.67,.54,.32,.68,.26,.67,.36)$. The rational proxy margin $10^{-7}$ and the transport diagonal error justify the same bounds on the true geometry. Coercivity proves bounded invertibility; for example the range is closed by the lower bound and dense since the operator is self-adjoint with zero kernel.

### 6.4. Positive exact correction

For a residual satisfying $\|e_0\|_\infty\le\delta_0$ and $\|e_0\|_2\le\epsilon_0$, the spectral gap gives $\|D_s^{1/2}v\|_2\le(2/.09)\epsilon_0$. Since $R_0v=0$, the equation $D_0v+K_1v=e_0$ holds. The kernel row integral from a given zone is at most $N_iD_0(x)$, where $N_i$ is the maximum number of other projections in any contributing rank. If $K_{ij}^{\max}$ bounds the cross-kernel between the zones, Cauchy–Schwarz with the weight $D_s$ bounds its contribution to $|v_i(x)|$ by $c_i(2/.09)\epsilon_0$ after division by the diagonal. Here $c_i^2\ge N_i\max_j(K_{ij}^{\max}/d_j)/d_i$, with $d_i$ the zone lower bounds above. The exact `verify_transfer.py` checks $c=(25,32,30,42,11,27,37,39)$ and, by summing along each rank projection list, obtains

**Equation (7).**

$$
\|A^*v\|_\infty\le15\delta_0+210(2/.09)\epsilon_0.
$$

The approximate ratio density is supplied by the rational input `density_exact.txt`. On each contact polygon it is

$$
f_k(D,s)=\frac{\mathrm{base}_k}{\rho_k}\left(\frac15+\prod_{L} F_{z(L)}(\phi_{z(L)}(L(D,s)))\right)+\sum_L H_{z(L)}(\phi_{z(L)}(L(D,s))),
$$

where $F_i,H_i$ are the supplied piecewise-affine functions, $L$ runs over the rank's projection list, and $\phi_i$ maps the algebraic zone to its density proxy, piecewise affine in $O$ to match the two target jumps. The exact C++ verifier checks the ratio lower bound $>0.12$ and upper bound $<150$ using a rational rectangular cover of enlarged proxy domains and exact min/max bounds on all piecewise-affine factors. This covers the true polygons and mapped projection arguments because the proxy displacement is less than $10^{-16}$ and the enlargement is $10^{-12}$. The independent interface checker also verifies the signed 64/128-bit clipping arithmetic envelope and the exact displacements and length ratios of every density-zone subinterval, including the two jumps.

The density verifier then integrates all proxy polynomial pieces along every projection. It uses exact polygon clipping, affine fiber limits, GMP rational coefficients, and exact polynomial integration. Each resulting projected polynomial is of degree at most seven. Coefficient rounding at scale $10^{40}$ is downward with absolute error bounded by eight times the number of contributions divided by $10^{40}$; Bernstein coefficients bound the absolute residual on entire intervals, not just sampled points. The completed fresh run checked 997,152 intervals. Its certified proxy sup norm is below $1/30000$ (reported about $1.24326\cdot10^{-5}$) and integrated squared norm below $10^{-10}$ (reported $L^2$ norm bound about $1.00437\cdot10^{-6}$). Coefficient rounding is below $2.203\cdot10^{-33}$.

To transfer this residual to the algebraic geometry, the exact checker bounds every factor's log-Lipschitz constant by 2000 between jumps, the additive functions by 0.1 and their slopes by 500, and all base coefficients by 40. At a corresponding fixed output coordinate, match the free coordinate between the two fibers; the eliminated coordinate moves by at most $E=10^{-16}$, and the other mapped projection arguments by at most $5E$. Away from jumps the relative product change is at most $2(6\cdot2000\cdot5E)$, since the exponent is small. The weighted product term is bounded by 5500; the additive difference is at most $6\cdot36\cdot500\cdot5E$. Each fiber's endpoints move by at most $7E$. There are at most 12 crossings of the other factors' jumps, each affecting free-coordinate length at most $10E$ because the other projection has nonzero integer free coefficient. On these boundary strips the verifier uses the crude density bound 5500 (or twice for differences). At most six fibers contribute to any output, each of length at most one. These explicit exact bounds give residual transfer below $10^{-6}$; the new checker verifies the relative length changes of all mapped subintervals are below $10^{-12}$. Therefore the true residual satisfies

$$
\delta_0=1/25000,\qquad\epsilon_0=1/80000.
$$

Substituting in (7) gives $\|A^*v\|_\infty<0.06$. Since $f>0.12$ almost everywhere, $f+A^*v>0.06$ almost everywhere. By §6.2 the corrected ratio density has **exact** target marginals. Add the two deterministic branches. Reflection in the signed midpoint with equal mass on each orientation converts the folded point marginal of density one into ordinary Lebesgue measure on $[0,1]$. The modulus marginal is exactly Lebesgue measure on the four saturated disjoint bands. All measures are supported on full-progression domains and moduli are bounded away from zero. The resulting continuum measure has exact cost

$$
\sum_k\int D^{-1}\,d\mu_k=\log(b/a)+\log(d/c)+\log(f/e)+\log(h/g)=H_*.
$$

This is genuine positive continuum feasibility, not merely an approximate LP solution. It remains to produce actual integer IRDCS from this measure.

## 7. A rounding theorem for the required finite-rank measures

We give the rounding argument explicitly, specializing V11–V13 to finite-rank measures bounded away from zero modulus. The full infinite-rank compactness theorem is unnecessary for the upper inequality. We also replace the artificial objective-budget vertices by the two-statistic version of Kahn's weighted matching theorem.

**Rounding lemma.** Suppose finitely many nonnegative measures $\mu_k$ on the closed full-progression polygons have point marginal Lebesgue measure on $[0,1]$, modulus marginal dominated by Lebesgue measure, and support on $D\ge a_0>0$. Let $C=\sum_k\int D^{-1}d\mu_k$. For every $\xi>0$, all sufficiently large integers $n$ admit a nontrivial IRDCS with heft at most $C+\xi$ and every modulus at least $c n$, where $c>0$ depends only on the support lower bound (and can be fixed independently of $\xi$).

### 7.1. Discretization of a smooth approximation

For each rank contract its compact polygon affinely toward a fixed interior point by a factor $1-\epsilon$, then convolve in the plane with a nonnegative smooth probability kernel supported in a sufficiently small ball. The resulting densities have compact support inside the corresponding open polygons, still a fixed positive distance from $D=0$. All original point and modulus projected measures have individual densities bounded by one, as they are nonnegative summands of dominated measures. Each projected density after the contraction is a one-dimensional translated/dilated density and converges in $L^1$ to the original; convolution preserves this convergence. The projected densities are also uniformly bounded, since the dilation multiplies the bound by at most $1/(1-\epsilon)$ and convolution is averaging. Summing finitely many projections shows the new point and modulus densities $q_s,p_s$ approach the original marginals in $L^1$. The cost approaches $C$ by continuity of $1/D$ on the fixed compact support. This works even for the singular deterministic branches.

For discrete $n$, use zero-based points and residues. For each full class $R_{a,m}$ give weight

$$
y_{a,m}=\frac1n\int_0^1 f((a+t)/n,m/n)\,dt,
$$

where $f$ sums the smoothed rank densities. For $0<t<1$, the discrete hit condition $a+jm<n$ is equivalent to $a+t+jm<n$, so positive weights correspond to actual full classes of the right rank. All ranks are bounded by a fixed $k_0$, all used moduli are at least $c n$, and weights are $O(1/n)$ with the smoothing fixed. The modulus degree is exactly $p_s(m/n)$ by summing over residues. The degree at each point is the cell average of $q_s$ plus $o(1)$ uniformly, by uniform continuity of the finitely many smooth densities and the Riemann sum over moduli. The fractional heft converges to the smoothed cost. Hence the average degree excess above one on points and moduli and the mean missing point degree can be made arbitrarily small. Individual raw degrees are bounded by a constant depending only on the finite ranks.

Fix a small $\alpha>0$. Declare a point or modulus bad when its raw degree exceeds $1+\alpha$. Their fractions are bounded by the average excess divided by $\alpha$. Scale the weights by $1/(1+\alpha)$ and remove all rows incident with bad points or bad moduli. The resulting weights have all degrees at most one. The lost total point coverage, divided by $n$, is $O(\alpha)$ plus a constant times the bad fraction, since ranks and raw degrees are uniformly bounded. The cost cannot increase. The bad fraction can be made arbitrarily small after fixing $\alpha$ by the smooth approximation above.

### 7.2. Robust repair of fractional deficits

Here is the analytic repair lemma needed before matching. For $M_n=\{m:n/3<m<n/2\}$ and $s_n=|M_n|\sim n/6$, set

$$
G_n=\frac1{s_n}\sum_{m\in M_n}\sum_{a=0}^{m-1}v_{a,m}v_{a,m}^{\mathsf T},
$$

where $v_{a,m}$ is the incidence vector of the full class, of rank two or three. The diagonal is 1. For distinct points $x,y$ its entry is

$$
\frac1{s_n}\left(\mathbf1_{|x-y|\in M_n}+\mathbf1_{|x-y|\text{ even},\ |x-y|/2\in M_n}\right).
$$

There is an absolute $c_1>0$ such that $G_n\succeq c_1I$ for every sufficiently large $n$. To prove it for even $n$, embed vectors as pairs of parity step functions on $[0,1]$, with measure $dt/2$ on each copy. The off-diagonal kernel converges in $L^2$ to the bounded symmetric kernel

$$
6(\mathbf1_{1/3<|x-y|<1/2}+\mathbf1_{r=t}\mathbf1_{2/3<|x-y|<1}).
$$

Indeed the cell coordinate errors are $O(1/n)$, parity is retained exactly, and the only exceptional sets in pointwise convergence are interval boundaries of measure zero. Hilbert–Schmidt convergence implies operator norm convergence. The limit operator is $G=I+K_2$ with $K_2$ compact and self-adjoint. Expanding its quadratic form, including the Jacobian 2 for pairs two steps apart, gives

$$
\langle f,Gf\rangle=\frac64\sum_{r,s=0}^1\int_{1/3}^{1/2}\int_0^D\left(\sum_{j:a+jD<1}f_{r+js\pmod2}(a+jD)\right)^2\,da\,dD.
$$

Thus $G$ is positive. If this vanishes, every two- and three-hit row sum vanishes almost everywhere for all parity choices. In particular both parity functions on the lower half obey $f_r(x)+f_t(y)=0$ for both $r,t$ and almost all pairs with

$$
0<x<1/2,\quad\max(x+1/3,2x,(1+x)/2)<y<x+1/2.
$$

The interval on the right is nonempty for every interior $x$ and its endpoints are continuous. In each sufficiently small neighborhood of $x$ there is a fixed open interval of admissible $y$. Fubini implies the lower-half functions are almost everywhere equal to a common constant there. Overlapping such neighborhoods and connectedness give a single constant $A_0$ on the lower half. For every $y$ in the open upper half an interval of admissible $x$ exists (take $x$ just above $y-1/2$), so both upper-half functions equal $-A_0$ almost everywhere. Three-hit rows with $D\in(1/3,1/2)$ and $0<a<1-2D$ have first point below the midpoint and last above it, so their sum is $\pm A_0$; thus $A_0=0$. The kernel is zero. A positive operator of the form identity plus compact with zero kernel has a strict positive spectral gap: otherwise unit approximate zero vectors would have $Gf_i\to0$ and a convergent subsequence of $K_2f_i$, yielding a norm-one kernel vector. The uniform lower bound follows by operator convergence.

For odd $n$, compare the first $n-1$ rows and columns with $G_{n-1}$. Band membership changes by only $O(1)$ moduli, whose absolute row sums are $O(1/n)$ after normalization, and the normalization change is likewise $O(1/n)$. The last coordinate has diagonal one and off-diagonal Euclidean norm $O(n^{-1/2})$. Comparing with $G_{n-1}\oplus[1]$ proves the same uniform gap.

If at most $\rho n$ points are deleted and at most $\rho n$ moduli forbidden, use the surviving point set $U$ and retain only band rows fully disjoint from the deleted points and forbidden moduli; define $G'_U$ by the same normalized sum. Each surviving point loses at most one row per forbidden modulus and at most two rows per deleted point by the entry formula. Since rows have at most three points, the absolute row sums of the difference from the principal submatrix of $G_n$ are $O(\rho)$, and hence so is the operator norm. For sufficiently small fixed $\rho$ the spectral gap remains at least $c_1/2$, the diagonal is at least $1/2$, and the off-diagonal entries are $O(1/n)$.

Mix the truncated smoothed weights from §7.1 with the auxiliary uniform fractional cover in proportions $1-\beta,\beta$, where $\beta>0$ is small and fixed. The auxiliary cover assigns every residue for moduli $m\in[\lceil n/10\rceil,\lfloor n/2\rfloor]$ weight $\theta_n/m$, where $\theta_n=(\sum_m1/m)^{-1}\to1/\log5<1$. Every such class has at least two points and bounded rank. Every point has exact total degree one, each modulus degree at most $\theta_n$, and the cost is exactly one. This supplies baseline $\Omega(\beta/n)$ on every row in $M_n$ and modulus slack $\beta(1-\theta_n)$.

Delete the small reservoir sets from §7.3 and all bad points/moduli, now including auxiliary rows meeting them. Let $U$ denote the surviving points. All degrees remain at most one, so the deficits $b_x=1-\sum_{R\ni x}y_R$ satisfy $0\le b_x\le1$. Their normalized mean $\bar b=n^{-1}\sum_{x\in U}b_x$ is bounded by the mean deficit and losses in §7.1 plus $O_{k_0}(\rho)$: before deletion, each point and modulus has degree at most one, and deleting any row loses at most its rank times its weight in total point degree. Thus no uniform bound on the planar smoothing density is needed for this mean estimate.

Solve $G'_Uv=b$. The gap gives $\|v\|_2\le C\|b\|_2\le C\sqrt{n\bar b}$. By the diagonal lower bound and off-diagonal bound, coordinatewise

$$
v_x=(b_x-\sum_{z\ne x}(G'_U)_{xz}v_z)/(G'_U)_{xx},\qquad v_x^-\le C'\sqrt{\bar b},\qquad |v_x|\le C'(1+\sqrt{\bar b}).
$$

For each surviving band row add $\Delta y_R=s_n^{-1}\sum_{x\in R}v_x$. Its effect on the point degree is exactly $G'_Uv=b$. Each negative row correction has magnitude at most $O(\sqrt{\bar b}/n)$, hence positivity is preserved if $\bar b$ is sufficiently small relative to $\beta^2$. The total absolute correction at any one modulus is at most $\|v\|_1/s_n=O(\sqrt{\bar b})$, since its classes are disjoint. The modulus capacity remains valid by the auxiliary slack. The total absolute heft change is $O(\sqrt{\bar b})$, because all correction moduli are $\Omega(n)$. The repaired fractional cover has exact point degree one on $U$, modulus degree at most one, and each row weight still $O(1/n)$. This establishes the required mean-deficit repair; a concentrated positive deficit does not cause a large negative repair elsewhere.

### 7.3. An exact-completion reservoir

Use normalized coordinates, rounding interval endpoints to integers. Fix sufficiently small positive $\epsilon,\sigma$. Select the central block $C_0$ of points with $|x/n-1/2|\le\epsilon$. Choose sets $Y_+,Y_-$ of size $\lfloor\epsilon n/10\rfloor$ in the band $[1-\epsilon/2,1-\epsilon/4]n$ and its reflection $x\mapsto n-1-x$, respectively. There exists an external modulus set $F_0\subset(n/2,n)$ of size at most $2\sigma n$ such that for every left point outside the central block, at least $\sigma |Y_+|/2$ choices $y\in Y_+$ have $y-x\in F_0$, and symmetrically for right points and $Y_-$. Include each modulus in this range independently with probability $\sigma$; for each fixed point these distances are distinct and in the range, so Chernoff bounds and a union bound over at most $n$ points prove existence for sufficiently large $n$. Pairs of distance greater than $n/2$ are full two-hit classes.

Precover each central point $x$ by a triple $\{x-d,x,x+d\}$ with $d\in[.36,.37]n$. For small $\epsilon$ these triples are full classes: the two outer endpoints lie inside $[0,n-1]$, the next points outside, and neither outer endpoint lies in the central or $Y_\pm$ sets. Choose the moduli and endpoints greedily, avoiding all earlier vertices and moduli. Each choice has $\Theta(n)$ possibilities and each used vertex/modulus excludes at most a constant number; the number used is $O(\epsilon n)$. The central triples are disjoint.

For each high reservoir point $y\in Y_+$ choose the gadget $A_y=\{y,c,c-d,c+d\}$ with $c\in[.38,.40]n$, $d\in[.34,.36]n$. Its base partition is by the two full pairs $\{c,y\}$ and $\{c-d,c+d\}$ (moduli $y-c$ and $2d$ both exceed $n/2$). Its alternative partition of $A_y\setminus\{y\}$ is the full triple $\{c-d,c,c+d\}$ of modulus $d$, because $c-2d<0$ and $c+2d\ge n$ while the triple itself lies inside. Use reflected gadgets for $Y_-$. Choose the gadgets one by one so that all their points and all three internal moduli are distinct from earlier ones and central triples; avoid the entire preselected $Y_\pm$ in selecting other points and avoid $F_0$ for all internal moduli. First select $c$, whose point and modulus $y-c$ each exclude at most one option per forbidden item. Then select $d$, whose two endpoints and two moduli $d,2d$ each exclude at most a constant number. The choice intervals have fixed positive length times $n$; only $O((\epsilon+\sigma)n)$ items are forbidden. Taking $\epsilon,\sigma$ sufficiently small proves the greedy construction succeeds. The three internal moduli of each gadget lie in disjoint bands and are all reserved, even those not used in its base partition.

Reserve every gadget point, every central-triple point, every internal and central modulus, and the external set $F_0$. Their sizes are $O((\epsilon+\sigma)n)$, so §7.2 applies. The base partitions and central triples have total cost $O(\epsilon)$, since their moduli are $\Omega(n)$. For any uncovered left point $x$ outside the reservoir, choose a high gadget with $y-x\in F_0$ and replace its base pairs by its alternative triple and the full pair $\{x,y\}$ of modulus $y-x$. This inserts exactly the one missing point and uses only reserved moduli. Symmetrically insert a right point into a low gadget. For each $x$ there were at least $\sigma\lfloor\epsilon n/10\rfloor/2=\Omega(n)$ candidates. Each prior insertion excludes at most two candidates (one used gadget and one external modulus), because for fixed $x$ the differences $y-x$ are distinct. Hence all bad points not already precovered and all $o(n)$ unmatched survivors can be inserted greedily provided the bad fraction was made smaller than a quarter of the minimum candidate fraction. Central points were precovered, so no leftover point lacks a side. The additional cost per insertion is $O(1/n)$, regardless of its sign.

### 7.4. Weighted matching without budget slots

Form a hypergraph with one vertex per surviving point and one vertex per available modulus. Each admissible full class gives an edge consisting of all its points and its modulus vertex; give the edge the repaired fractional weight. This is a bounded-rank hypergraph with all weighted degrees at most one and every surviving point degree exactly one. Two point vertices can occur together in at most $k_0-1$ rows, since their difference must equal $jm$ for one of finitely many $j$. A point and a modulus determine a unique row, and two distinct modulus vertices share no edge. Since each row weight is $O(1/n)$, the maximum weighted codegree tends to zero.

Apply Kahn's Theorem 1.5, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem* (1996), DOI [10.1002/(SICI)1098-2418(199603)8:2<149::AID-RSA5>3.0.CO;2-Y](https://doi.org/10.1002/%28SICI%291098-2418%28199603%298%3A2%3C149%3A%3AAID-RSA5%3E3.0.CO%3B2-Y). This is the simultaneous weighted matching theorem: for bounded edge size, fractional matching weights with maximum weighted codegree tending to zero, and finitely many positive edge statistics $c_i$ satisfying $\sum_e c_i(e)^2y_e=o((\sum_e c_i(e)y_e)^2)$, there is a matching whose sums of each statistic are asymptotic to their fractional sums. The published abstract explicitly states this form; the conditions in our application can be checked directly.

Take the two statistics

$$
c_1(R)=|R|,\qquad c_2(R)=n/m_R.
$$

Both are bounded above and below by positive constants, because ranks are bounded and moduli at least $cn$. Each fractional sum is $\Theta(n)$, since the point degree is exactly one on $|U|=n-O(\rho n)$ points and $\sum_R y_R\ge |U|/k_0$. Each second-moment sum is $O(n)$ because $\sum_Ry_R\le |U|/2$. Therefore both Kahn hypotheses hold with ratio $O(1/n)$. The matching covers $|U|-o(n)$ point vertices and has heft equal to the repaired fractional heft plus $o(1)$, by the second statistic divided by $n$. Its edges are disjoint in points and use distinct moduli. This proves objective preservation directly, without introducing any artificial slot vertices. Complete the cover using §7.3. Every final row is a full residue class on the original interval, not merely on the remaining subset, and all moduli are distinct because all possible internal and external moduli were forbidden in the matching.

### 7.5. Parameter order and conclusion

For the desired error $\xi$, first choose $\beta$ small so the mixing error is small compared with $\xi$. Choose $\alpha$ and the reservoir fractions $\epsilon,\sigma$ sufficiently small for the mean-deficit bound to ensure $O(\sqrt{\bar b})$ is small compared with both $\beta$ and $\xi$, and for the base reservoir cost to be small compared with $\xi$. The rank bound is fixed throughout. Next choose the smoothing approximation sufficiently accurate so that its cost error and bad fraction are small compared with the remaining repair error budget and the fixed gadget capacity. The fraction of bad points is less than a quarter of the candidate fraction. Finally let $n$ be sufficiently large for all Riemann-sum errors, repair estimates, reservoir existence and matching errors. This is a valid order of limits: no later parameter forces a previously fixed parameter to zero. The resulting covers have heft at most $C+\xi$. All moduli are at least a fixed positive multiple of $n$ (the smoothed support lower bound, $1/10$ from the auxiliary cover, and the constant reservoir/repair ranges). For the contact measure in §6 the constant can be taken as $1/10$ for sufficiently large $n$, since its smallest normalized modulus is above $0.19$ and the smoothing can preserve that lower bound. This completes the rounding lemma for both parities. The same absolute cost estimates also yield bidirectional approximation and the small-deficit extension, as detailed in the [supremum transfer proof](../supremum/ASYMPTOTIC_SUPREMUM.md).

Apply it to §6 with $C=H_*$. For every $\xi>0$ and all sufficiently large integer $n$ there is a genuine IRDCS with heft at most $H_*+\xi$. Therefore $\limsup H_n\le H_*$. Together with the universal lower bound, $\liminf H_n\ge H_*$ and

$$
\lim_{n\to\infty}H_n=\inf_{n\ge1}H_n=H_*.
$$

No finite system of exactly the optimal heft has been assumed or constructed. As a direct corollary, for every positive integer $M$ there exists a nontrivial IRDCS all of whose moduli exceed $M$: take $n>10M$ sufficiently large. This follows from the same rounding proof, not from scaling a finite residue system and assuming coverage is preserved.

## 8. Transcendence and nonattainment

By §2 the eight band endpoints are positive algebraic numbers and the root intervals give $H_*>0$. Thus $\exp(H_*)=bdfh/(aceg)$ is algebraic and different from one. Hermite–Lindemann asserts that the exponential of any nonzero algebraic number is transcendental. If $H_*$ were algebraic this would contradict its algebraic exponential. Hence $H_*$ is transcendental. Every finite heft is a rational sum of integer reciprocals, so no finite cover can have heft equal to $H_*$. Combining with the lower bound gives strict inequality for every finite cover. This completes the stated computer-assisted theorem.

## 9. Evidence, limitations, and reproducibility

This proof uses the previously proposed V22 all-length argument and inherited exact certificates, now freshly replayed, plus the explicit upper-bound argument above. The primary mathematical changes in this closure are (i) replacing adjoint-kernel exhaustiveness by coercivity and the eight explicit compatibility identities, (ii) giving an independent continuous operator transport estimate, (iii) using two weighted statistics in Kahn's theorem directly, and (iv) checking the full small-length discrete exclusion independently of the continuous dual. The new interface checks connect the same root, density and lattice inputs and check conservative arithmetic ranges. No more digits or extended finite lattice ranges are required. The exact lower branch is independent of every upper-bound construction.

| Essential check | Fresh result |
| --- | --- |
| Isolated algebraic root, exact dual identity, ranks 2–5, high-rank gap and tail | PASS |
| Band gaps, derivative bounds, strengthened hinge, quadrature budget | PASS |
| Small lengths 2–4000, inherited and independent discrete check | PASS |
| Lattice through $10^{27}$, five residual profiles, symbolic positional identity | PASS |
| Seven-zone classification, two independent implementations, parity constants | PASS |
| Eight target compatibility identities and exact rank geometry | PASS |
| Spectral gap, hardened fixed-point verification, independent operator transport | PASS |
| Positive density, full exact polynomial marginal residual | PASS; 997,152 intervals |
| Closure interface checks | PASS |

See [reproduction instructions](REPRODUCE.md), the [full replay logs](logs/) and [additional checks](fresh/). The original archive is preserved byte for byte and is the Git blob `5daffd4bf1b8f67c4b401589cc0fc34542c260d8` of the repository's V22 archive. The new scripts do not overwrite its historical evidence. The proof uses established external results (Kahn, real closed field quantifier elimination, Hermite–Lindemann), standard functional analysis, exact rational/integer computations and the stated fixed-width/IEEE arithmetic bounds. It is not an end-to-end Lean proof. In particular the conditional theorem in the current repository remains conditional in Lean. No explicit finite threshold from Kahn's asymptotic theorem is computed, and no near-optimal finite system is claimed to have been explicitly exhibited by this proof. No priority claim or independent specialist acceptance is made. Research and formal verification are recorded separately in the [status inventory](../../status.json).

## References

- G. Myerson, J. Poon, J. Simpson, *Incongruent restricted disjoint covering systems*, Discrete Mathematics 309 (2009), 4428–4434. [DOI](https://doi.org/10.1016/j.disc.2009.02.002).
- Gerry Myerson, [MathOverflow original questions](https://mathoverflow.net/a/499017).
- J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8 (1996), 149–157. [Published theorem statement](https://onlinelibrary.wiley.com/doi/pdf/10.1002/%28SICI%291098-2418%28199603%298%3A2%3C149%3A%3AAID-RSA5%3E3.0.CO%3B2-Y).
- M. Waldschmidt, *Introduction to Diophantine Methods*, Theorem 2.1 (Hermite–Lindemann), [lecture notes](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IntroductionDiophantineMethods.pdf).
- Kimi, [complete proof dossier and V11–V22 archived research](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_proofs.md), and the [historical verification audit](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/AUDIT.md).
