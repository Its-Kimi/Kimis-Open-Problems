# IRDCS — Complete research dossier and proof handoff

> **Current result (30 November 2026):** The [exact global infimum closure](exact-global-infimum/EXACT_GLOBAL_INFIMUM.md) supersedes this historical snapshot for the exact infimum and large-minimum-modulus results. See the [current verification audit](../AUDIT.md#exact-infimum-closure). The [current supremum proof](supremum/ASYMPTOTIC_SUPREMUM.md) also supersedes the historical conditional integer-transfer claim. The original text and historical status descriptions below are retained for provenance.

**Snapshot:** 28 November 2026. **Language:** English. **Status:** proposed computer-assisted research, not independently peer reviewed. This is a compilation of the actual archived manuscripts, code, and certificate logs from the investigation, not a new independent proof or a claim that the outstanding extensions have been solved. The complete raw data and original archive structure are supplied in `IRDCS_complete_sources.zip`.

## 0. What is currently known, what is conditional, and what remains

| Part of the investigation | Current result | Precise status |
|---|---|---|
| III: Arbitrarily large minimum modulus | For every $M$ there is an IRDCS with $m_{\min}>M$; in fact $m_{\min}\ge cn$ along sufficiently large even lengths | Corollary of the proposed V11 rounding theorem; depends on its correctness |
| V.a: Original question, heft below 0.98 | No such IRDCS, according to the certified lower-bound argument | Computer-assisted finite/universal lower bound; no rounding dependency |
| V.a: Exact asymptotic infimum | $H_*=\log(bdfh/(aceg))$ | V18 positive feasibility + V19/V20 exact dual + V11/V13 rounding; audit pending |
| V.a: Exact global infimum | $H_*$, with strict inequality for every finite cover | Proposed all-length exact-infimum proof; inherited upper-bound arguments must also hold |
| V.a: Attainment and arithmetic nature | $H_*$ is transcendental; no finite cover has heft equal to $H_*$ | Transcendence follows from the isolated algebraic root; global nonattainment follows if equality is established |
| V.b: Exact supremum | $1.0815245285<\sup h\le1.0823$ | Upper bound independent of rounding; lower bound for integer covers uses proposed bidirectional rounding |
| V.b: Asymptotic supremum | $1.0815245285<C_{\max}<1.08222081$ in the continuum model | Exact rational primal and dual certificates; identification with $\lim M_n$ depends on rounding |
| VI: Minimum three hits | Existence of a nontrivial IRDCS with every class having at least three hits is unresolved | External computational record reports no primitive example of length $\le107$; not independently certified at the larger lengths |
| VII: Multidimensional extension | No theorem established | Deferred; precise formulation must be chosen first |

**Important distinction:** the word “proved” inside an archived manuscript means a proof is presented in that manuscript. It does not mean that all inferences have been verified independently or accepted by a referee. In particular, a successful rational arithmetic checker cannot validate the rounding or absorption argument on its own. The archive's historical manuscripts retain their original intermediate bounds and status statements. Use the table above and the latest exact-infimum and supremum manuscripts for the current state; do not treat superseded bounds as contradictory current claims.

### 0.1. Formal problem and conventions

For an integer $n\ge2$, a full residue class restricted to the interval $[0,n-1]$ is

$$
R_{a,m}=\{a+jm: j\ge0,\ a+jm<n\},\qquad 0\le a<m<n.
$$

A (nontrivial) incongruent restricted disjoint covering system (IRDCS) is a selection of such rows forming an exact partition of the interval, with distinct moduli and at least two points per row. Translation by one gives the equivalent convention $[1,n]$. Exclude the single modulus-1 row when asking a nontrivial existence question. Allowing it where relevant does not change the extrema in this dossier because its heft is exactly 1. For the original question with nontrivial covers, define

$$
h(\mathcal R)=\sum_{R\in\mathcal R}\frac1{m_R},\quad H_n=\min h,\quad M_n=\max h,\quad H_{\inf}=\inf_n H_n,\quad H_{\sup}=\sup_n M_n.
$$

Use $H_n=+\infty$ when there is no admissible cover and omit absent lengths from the maximum. Exact cover means the **entire** congruence class inside the interval is selected, not an arbitrary arithmetic subsequence. Every finite heft is rational.

The common continuum domain for rank $k$ is

$$
P_k=\{(a,d):0\le a\le d,\ a+(k-1)d\le1\le a+kd\},\qquad k\ge2,
$$

where rank means the number of hits. The measure LP uses nonnegative $\mu_k$, point maps $L_j(a,d)=a+jd$ and modulus map $D(a,d)=d$, Lebesgue measure $\lambda$, and uniform background mass $c\ge0$:

$$
c\lambda+\sum_{k\ge2}\sum_{j=0}^{k-1}(L_j)_*\mu_k=\lambda,\qquad \sum_{k\ge2}D_*\mu_k\le\lambda.
$$

Optimize $c+\sum_{k\ge2}\int 1/d\,d\mu_k$ by minimizing for V.a and maximizing for V.b. This is not automatically equivalent to the integer problem. The proposed rounding theorem and the compactness theorem are the bridge, and exceptional finite lengths must be handled separately from the asymptotic optimum.

### 0.2. Exact proposed infimum

$$
H_* = \log\!\left(\frac{bdfh}{aceg}\right)=0.98626919248130224684213058411849244247914821529935213573\ldots.
$$

The ten endpoints and six multipliers are uniquely isolated by polynomial constraints in V17–V20; the rational root center appears in the source-code appendix. The eight outer band endpoints approximately are:

| Rank | Lower endpoint | Upper endpoint |
|---:|---:|---:|
| 2 | 0.395305751766608 | 0.613686307863605 |
| 3 | 0.288501190138243 | 0.393209267141196 |
| 4 | 0.246087020545733 | 0.283515830182780 |
| 5 | 0.198997706683967 | 0.218877590333759 |

The proof chain is: isolate root → certify exact feasible positive measure → certify exact dual value → control finite quadrature error → prove modulus-band rigidity → exclude small lengths via exact lattice arithmetic → exclude all sufficiently large lengths by seven-zone sorting and parity → apply rounding for the reverse inequality. V21's exclusion through $10^{250}$ is historical strengthening but is **not necessary** for V22 (V20 suffices).

### 0.3. Supremum and the currently active investigation

The new upper bound is the exact rational $10823/10000$. The latest lower continuous construction has 712 reflection-orbit segments on a 960 mesh, all weights rational, with exact point marginal and dominated modulus marginal. The continuum primal-dual gap is smaller than $0.0006962815$. The global integer gap, assuming the rounding argument, is smaller than $0.0007754715$. The previous finite example due to Sara Logsdon gives heft $1.076950678357596\ldots$ at length 123, as recorded in Supremum V1.

The next proof target is not another digit of the infimum. It is to find an exact dual optimum for the **maximization** LP, verify its contact geometry and exact positive primal feasibility, and decide whether an exceptional finite cover exceeds the continuum maximum. Unlike the four-band infimum, the currently verified maximization witness uses ranks 2 through 10; do not assume rank 10 is a universal cutoff or that the optimizer has the same structure as the infimum. The signs in the maximizing dual are reversed: a sufficient inequality is $\sum_j w(a+jd)+p(d)\ge1/d$, with $p\ge0$, $\int w\ge1$, yielding the upper bound $\int w+\int p$.

### 0.4. Audit priorities

1. V11 §1.2–1.5: spectral stability under deletion, positive fractional repair, and especially the absorbing reservoir and availability of distinct internal/external moduli. Verify the precise hypotheses of the matching theorem and that final completion preserves all full-class and distinct-modulus constraints.
2. V13 §2–4: order of parameters in smoothing, bad-set deletion, repair and absorption; compactness at vanishing normalized modulus; proof for odd as well as even lengths.
3. V18: exact adjoint kernel, positive spectral gap, transfer of the approximate density and right-inverse correction preserving positivity on the algebraic geometry.
4. V19–V20: exact algebraic identities, universal dual including high ranks, endpoint and hinge inequalities, quadrature error constants, and completeness of the exact finite exclusion.
5. Exact-infimum proof §§2–6: classification-to-assignment step, fixed labels under translation, all slack decompositions, zone sorting with ties, the two parity identities, and midpoint/quadrature inequalities. These are mathematical implications outside the numeric checker.
6. Supremum V1 §4: objective preservation with slots, as well as all inherited rounding assumptions. Check the continuum dual and lower witness independently using the supplied scripts and data.

### 0.5. How to use this dossier

- Parts I–III below are the latest mathematical statements (including the full exact-infimum and supremum manuscripts and extension handoff).
- Part IV gives the complete inherited proof texts in dependency order, preserving the original arguments.
- Part V contains historical intermediate manuscripts for provenance and alternative approaches. Bounds and open questions there may be superseded.
- The complete edition appends all unique archived Python/C++/header code, execution logs, small exact constants and reproduction READMEs. Identical files are de-duplicated by SHA-256, with archive locations retained.
- Large rational certificate tables, binary arrays, and the original files needed to execute the verifiers are in the companion ZIP, together with a SHA-256 manifest. The Markdown is the complete mathematical dossier, not a replacement for the machine-data archive. The companion package preserves the original ZIPs, so original relative paths and README commands remain valid. No machine-readable data are silently replaced by rounded values.


# Part I — Exact global infimum of IRDCS heft


<a name="v22-complete-proposed-all-length-proof"></a>

## Exact global infimum — proposed all-length proof

*Original source: V22 archive, `note.md`. Full archived text follows; historical statements are preserved.*

### Exact global infimum of the heft of an IRDCS

V22, 27 November 2026. Computer-assisted mathematical proof. This note closes the last finite-length obstruction in V20. The upper bound uses the earlier V18 positive continuum construction and V11–V13 asymptotic rounding theorem. The entire chain is supplied in the nested prior archive; it has not received independent specialist peer review or formal proof-assistant verification.

#### Theorem

Let $H_n$ be the minimum of $\sum_R1/m_R$ over partitions of $[1,n]$ into full congruence classes of distinct moduli, each with at least two points; set $H_n=+\infty$ when no such partition exists. Then

$$
\boxed{\inf_{n\ge1}H_n=\lim_{n\to\infty}H_n=H_* =\log\frac{bdfh}{aceg}}.
$$

Every finite length satisfies $H_n>H_*$. In particular the infimum is not attained. It is transcendental, since $bdfh/(aceg)$ is a positive algebraic number distinct from 1. Its value begins

$$
0.98626919248130224684213058411849244247914821529935213573\ldots
$$

This proves the exact optimum in the infimum sense, not existence of a finite optimizer. The original question asking for heft below 0.98 has a negative answer.

#### 1. Algebraic definition and inherited results

For completeness the stationary system defining the constant is reproduced here. Set $X=(a,b,c,d,e,f,g,h,u,v)$ and

$$
r=d-c+h-g,\qquad l=r+b-v
$$

$$
i=l+2(f-e),\qquad j=i+v-u
$$

$$
o=j+2(u-a)+2(h-g),\qquad z=1-b+v
$$

$$
E_1=2(b-a)+3(d-c)+4(f-e)+5(h-g)-1
$$

$$
E_2=2v-r-z
$$

$$
E_3=\frac{i^2-l^2}{2}-(f^2-e^2)
$$

$$
E_4=\frac{o^2-j^2}{2}-(u^2-a^2)-2(h^2-g^2)
$$

$$
\begin{aligned}
E_5={}&\frac{z^2-o^2}{2}-\frac{3v^2-3u^2}{2}+(j+u)(v-u)\\
&-2(d^2-c^2)-3(f^2-e^2)-4(h^2-g^2)
\end{aligned}
$$

$$
\begin{aligned}
E_6={}&\frac{z^3-o^3-i^3+l^3-2r^3}{3}\\
&-\frac{8(d^3-c^3)+16(f^3-e^3)+32(h^3-g^3)}{3}\\
&-\frac{(3v-j-u)^3-(2u-j)^3}{9}
\end{aligned}
$$

Let $F=\log(b/a)+\log(d/c)+\log(f/e)+\log(h/g)$. Solve $E=0$ and $\nabla F=J_E^\mathsf{T}\mu$, with six multipliers $\mu$. Clearing the eight reciprocal denominators gives polynomial equations. Use the unique root in the closed box of radius $10^{-60}$ about the rational coordinates in `root.json`. V19's `certify_root_tight.py` verifies existence and uniqueness in this box. The root is algebraic. The proof of the dual-value identity and the exact dual inequalities is in V20's `exact_dual_value.py` and V19's supporting higher-rank certificates. We use $K=-\mu_5>0$, $W=\mu_4$, $U=\mu_3$, $T=\mu_2$, $R=j+u$, $V=W-4KR$, and $S=(\mu_0-Wz+Kz^2)/(1-z)$.

The even weight $w$ has seven pieces on the folded interval $[0,1]$, with knots $\kappa=(0,r,l,i,j,o,z,1)$. Write $w_j(t)=A_j+B_jt+C_jt^2$ for the polynomial on the $j$-th piece, $j=0,\ldots,6$, and extend each polynomial beyond its piece when needed. The coefficients are

$$
B=(0,-S,-T,-V,-U,-W,-S)
$$

$$
C=(-2K,0,-K,-3K,0,K,0)
$$

$$
A_5=\mu_0,\qquad A_6=S
$$

with the other $A_j$ determined by continuity. The active quadratic envelopes, in constant-linear-quadratic coefficient order, are

**Rank 2, low band** $[a,u]$:

$$
(2A_4,\,2B_4,\,0)
$$

**Rank 2, middle band** $[u,v]$ — constant, linear and quadratic coefficients, respectively:

$$
A_3+A_5+(B_3-B_5)R+(C_3+C_5)R^2
$$

$$
-B_3+3B_5-(2C_3+6C_5)R
$$

$$
C_3+9C_5
$$

**Rank 2, high band** $[v,b]$:

$$
(A_1+A_6,\,2B_1,\,0)
$$

**Rank 3** $[c,d]$:

$$
(A_0+2A_5,\,4B_5,\,8C_5)
$$

**Rank 4** $[e,f]$:

$$
(2A_2+2A_5,\,2B_2+6B_5,\,2C_2+18C_5)
$$

**Rank 5** $[g,h]$:

$$
(A_0+2A_4+2A_5,\,4B_4+8B_5,\,8C_4+32C_5)
$$

Write $Q$ for the appropriate active polynomial (and its adjacent continuation just outside an outer band endpoint), and $p(D)=Q(D)-1/D$ within a band, zero elsewhere. The prior proof establishes $p\ge0$, continuity at switches and endpoints, and the inequality $\sum w(t)\le1/D+p(D)$ for every full progression of normalized modulus $D$. It establishes $I-\int p=H_*$, where $I=\int_0^1 w$, independently of primal feasibility or rounding. We also inherit the following finite rigidity theorem of V19 and the exact finite exclusion of V20:

* A hypothetical cover of heft $h<H_*$ and length $n\ge4001$ has precisely four contiguous integer modulus bands, of ranks (number of points) $k=2,3,4,5$. Denote them by $[L_k,U_k]$. Their normalized half-cell boundaries $(L_k-1/2)/n,(U_k+1/2)/n$ differ from the corresponding true outer endpoints by less than $1.3/n$. Every selected modulus is inside its rank band or within $0.8/n$ of it.
* Put $Q_n=\sum_R\lfloor k_R/2\rfloor$ and $M_n=\sum_R\lfloor k_R^2/4\rfloor m_R$. Then $M_n=Q_n(n-Q_n)$ (zero positional defect). Hence all lower paired endpoints are the first $Q_n$ positions, all upper paired endpoints are the last $Q_n$, and the unpaired centers of odd-rank classes are precisely the central $n-2Q_n$ positions. Symmetric pairs within each class are formed by pairing the first and last, the second and next-to-last, and so on. The conclusion follows from equality in the extremal difference of sums of two sets of $Q_n$ integers.
* V20's exact lattice exclusion together with V19's small-length certificate proves $H_n>H_*$ for all $1\le n\le10^{27}$.
* V18's positive measure realizes the continuum optimum exactly, and V13's rounding theorem gives $\lim H_n=H_*$. This last result is needed only for the upper bound. See the prior archives for the proof, including the matching theorem and absorber argument; a fractional solution alone would not prove it.

We now prove $h\ge H_*$ for all $n\ge N_0=10^{20}$ by an argument independent of the lattice scan. The overlap with V20 gives all finite lengths. Equality is impossible because $h$ is rational and $H_*$ is transcendental.

#### 2. Slack budget and contact classification

Assume for contradiction that $n\ge N_0$ and $h<H_*$. Map integer $x$ to $t_x(\theta)=(-n+2(x-1+\theta))/n$, $0<\theta<1$. A class of modulus $m$ has normalized spacing $2D$, $D=m/n$. Write an overbar for the average over $\theta$. The nonnegative slack is

$$
L=\sum_{\text{selected }R}(1/D+p(D)-\overline{\sum_{x\in R}w(t_x)})+\sum_{m\text{ unused}}p(m/n).
$$

Then $n(h-H_*)=L-n((1/n)\sum_m p(m/n)-\int p)$. The exact Bernoulli quadrature formula of V19 and its verified bounds on total upward derivative jumps and ordinary second derivative variation give

**Equation (1).**

$$
nL < 9.308123/24+626/(72n)<0.3879.
$$

For the classification we use $\eta=10^{-6}$. At $\theta=1/2$, the folded coordinates in a class of rank $k$ have the following form, with $s\ge0$ the absolute signed normalized midpoint and $D=m/n$. Positional rigidity ensures that all paired lower and upper points are on opposite sides of the interval center. Listed beside each folded coordinate is its *assigned zone* (a polynomial index, not necessarily its literal piece at this finite $n$):

| Rank/branch | Folded coordinates | Zone labels |
|---|---|---|
| 2 low | $D-s,D+s$ | 4,4 |
| 2 mid | $D-s,D+s$ | 3,5 |
| 2 high | $D-s,D+s$ | 1,6 |
| 3 | $s,2D-s,2D+s$ | 0,5,5 |
| 4 | $D-s,D+s,3D-s,3D+s$ | 2,2,5,5 |
| 5 | $s,2D-s,2D+s,4D-s,4D+s$ | 0,4,4,5,5 |

**Classification lemma.** Every selected class has at least one of the indicated assignments, with $D$ within $\eta$ of the indicated branch and each folded coordinate within $\eta$ of its assigned zone $[\kappa_j,\kappa_{j+1}]$. The point statement continues to hold at every $\theta$ for the same assignment of the physical points.

Here are the exact certificate details, so this is not an assumption of near-optimal geometric behavior. The full-progression domain is $1/(k+1)\le D\le1/(k-1)$, $0\le s\le\min(1-(k-1)D,(k+1)D-1)$; zero positional defect adds $s\le D$ for even ranks and $s\le2D$ for odd ranks. The verifier restricts $D$ to an outer-band enlargement by $10^{-12}$, containing all selected moduli. It makes rational proxies of the algebraic knots, branch endpoints and coefficients at error less than $10^{-29}$. Each true polynomial coefficient and the derivative bounds are enclosed by rational interval arithmetic from the certified root. The true weight is continuous and Lipschitz with constant less than 300. Hence its proxy uniform error is less than $1000\cdot10^{-29}$. The true active envelope differs from the proxy by less than $3000\cdot10^{-29}$, including a possible switch-index mismatch, because neighboring envelopes agree exactly at the true switch and have bounded derivatives.

The primary verifier splits the entire feasible region at every knot crossing and at the boundaries of every candidate allowed neighborhood of radius $10^{-7}$ in proxy coordinates. On each resulting vertical cell outside all allowed neighborhoods it proves that the quadratic proxy gap $Q(D)-\sum w(t_x(1/2))$ exceeds $10^{-16}$. The minima are computed at the two cell edges and, if the quadratic is convex in $s$, its interior stationary line. Along each such line this is the exact minimum of a one-variable quadratic. The second verifier instead clips convex polygons by every affine boundary, checks conservation of area, and minimizes each excluded quadratic over edges and interior critical points. A singular Hessian at an interior minimum allows a constant direction to an edge. All inequalities use rational arithmetic. The closed cells cover the whole domain, including boundaries; allowed neighborhoods are closed, so there is no exceptional boundary case. The results are in `verification.log` and `independent.log`.

In the true selected band, the active gap averaged in $\theta$ is at most $L$. Just outside a band the adjacent continuation satisfies $Q\le1/D$, so the same upper bound holds. Moving from an averaged point sum to the midpoint changes it by at most $1500/n$ (rank at most five, derivative bound 300). The total gap, including proxy errors, is therefore less than $2000/n+5\cdot1000\cdot10^{-29}+3000\cdot10^{-29}<10^{-16}$. This forces the class into an allowed proxy neighborhood. Converting back to true coordinates and allowing $1/n$ point displacement gives the lemma. If the midpoint changes sign under the shift, the physical point labels above still work: the only relevant swaps occur within pairs of equal labels or between positions of differing folded magnitude. A rank-two class of different labels has its smaller and larger magnitudes separated by a positive constant, as certified by the zone separation. Odd central points use the even polynomial $w_0$. Thus the assigned labels can remain fixed throughout the average.

#### 3. Nonnegative slack decomposition and exact subbands

For a class with assigned labels from the table, direct polynomial expansion shows that the sum of extended polynomials $w_{\ell(x)}(|t_x(\theta)|)$ equals its branch polynomial $Q_{\rm ass}(D)$, except for rank-two middle classes, where it equals

**Equation (2).**

$$
Q_{\rm ass}(D)-2K(t_{\rm in}(\theta)-(R-D))^2.
$$

For example, the middle sum is $w_3(t)+w_5(2D-t)$, a concave quadratic in $t$ with curvature coefficient $-2K$ and stationary point $R-D$. In ranks three through five the coefficients of $s$ and $s^2$ cancel using the displayed $B,C$ vectors. Rank-two low and high branches are linear with identical slopes within their paired labels. These identities apply throughout the shift average by the fixed-label observation in the classification lemma.

Each weight knot has a downward derivative jump. On the full $4\eta$ neighborhood of knot $\kappa_q$, the derivative of the left extended polynomial minus the right extended polynomial exceeds, respectively,

**Equation (3).**

$$
(c_1,c_2,c_3,c_4,c_5,c_6)=(.6742,.0773,.0687,.1942,.1942,.2464).
$$

All six exact bounds follow from `verify_zones.py`. Thus an assigned extended polynomial is at least the true weight throughout the relevant neighborhood. At either rank-two switch, the right envelope minus the left is zero there, and has derivative exceeding $.3884$ at $u$ and $.8644$ at $v$ on the $4\eta$ neighborhood. The outer penalty continuation is nonpositive on the outside of its band (the inward endpoint derivative of $Q-1/D$ exceeds $1/2$ in magnitude). The corresponding switch and endpoint identities are inherited from V19's exact symbolic certificate. Hence the active envelope dominates any eligible assigned envelope, with a penalty at least the indicated derivative lower bound times the distance to the switch if the wrong branch is assigned. All these terms are nonnegative. From (2) we obtain

**Equation (4).**

$$
L\ge\text{branch-choice penalties}+\sum_x\overline{w_{\ell(x)}(|t_x|)-w(|t_x|)}+\frac{2K}{n^2}\sum_{\rm middle}\delta_x^2,
$$

where the raw midpoint coordinate is $T_x=|2x-n-1|$ and $\delta_x=T_x-(nR-m)$ for the inner point of each middle rank-two class. Jensen's inequality gives the midpoint square bound since the inner sign does not change and its coordinate is affine in $\theta$.

If a lower rank-two modulus is assigned the middle branch while a larger one is assigned low, both must be near $u$. The sum of their wrong-branch distances from $u$ is at least the difference of the moduli divided by $n$, hence at least $1/n$. This is true whether both lie on one side of the switch or straddle it. Their penalty would give $nL\ge.3884$, contradicting (1). A high/low inversion cannot occur because the branch intervals are separated. The same argument at $v$ forbids a high/middle inversion. Thus the low, middle and high subbands are each contiguous, in the intended order. Write their counts as $N_l,N_m,N_h$ and their half-cell split boundaries as $u',v'$. The branch assignment implies $|u'-u|,|v'-v|<2\eta$. All subbands are nonempty: the true bands and subbands have widths greater than $10\eta$, and any modulus away from a switch by more than $\eta$ has its branch forced. The outer endpoints are within $1.3/n$ of their algebraic values. In particular $N_h>.09n$ and $N_4>.03n$, where $N_k=U_k-L_k+1$ for ranks 3–5.

#### 4. Exact zone sorting from the slack budget

Use the raw folded coordinates $T_x=|2x-n-1|$, all integers of the same parity. For $1\le q\le6$ let $S_q$ be the points whose assigned label is less than $q$, let $b_q=|S_q|$, and let $P_q$ be a set of $b_q$ points with smallest folded coordinates (arbitrary tie choices). Set $b_0=0,b_7=n$. Define

$$
d_q=\sum_{x\in S_q}T_x-\sum_{x\in P_q}T_x\in2\mathbb Z_{\ge0}.
$$

The classification lemma and the ordered folded grid imply $|b_q/n-\kappa_q|<2\eta$: every point of $S_q$ is below $n(\kappa_q+\eta)$ and every point not in it is above $n(\kappa_q-\eta)$, with the possible endpoint rounding error at most two points. In the sorted assignment (choose the prefixes nested), each assigned polynomial remains within $3\eta$ of its intended zone throughout the shift average, so it is at least $w$. Positional rigidity gives $d_1=0$ because zone zero contains exactly all central unpaired points.

Subtract the sum of sorted extended polynomials from the sum of actual extended polynomials. Telescoping in the label index expresses the difference as

$$
\sum_{q=1}^6\left(\sum_{x\in S_q}\overline{(w_{q-1}-w_q)(|t_x|)}-\sum_{x\in P_q}\overline{(w_{q-1}-w_q)(|t_x|)}\right).
$$

Pair the points in $S_q\setminus P_q$ with the points in $P_q\setminus S_q$. The former have larger or equal folded coordinates, and both are within $4\eta$ of the corresponding knot. Indeed the classification bounds the former above and the latter below, while their relation to the smallest-coordinate cutoff gives the other bounds. No point here crosses the origin during averaging. For a quadratic the averaged value equals the midpoint value plus its quadratic coefficient divided by $3n^2$; this added constant cancels for equal-sized sets. Using (3) and (4) gives

**Equation (5).**

$$
nL\ge\sum_{q=1}^6c_qd_q.
$$

By (1), $d_4=d_5=d_6=0$ and $d_2,d_3\in\{0,2,4\}$. This is the first discrete improvement over the earlier continuum and lattice arguments.

Write $C_*=N_3+N_5$ for the number of unpaired middle points (not the weight coefficient $C_j$). The labels give

$$
b_1=C_*,b_2=C_*+N_h,b_3=b_2+2N_4,
$$

$$
b_4=b_3+N_m,b_5=b_4+2(N_l+N_5),b_6=n-N_h.
$$

The number $C_*$ is congruent to $n$ modulo 2. Define $\chi(B)=1$ when $B\not\equiv n\pmod2$ and 0 otherwise, and $\epsilon=n\bmod2$. The first two moments of the $B$ smallest folded coordinates are

**Equation (6).**

$$
P_1(B)=\tfrac12B^2+\tfrac12(\chi(B)-\epsilon)
$$

$$
P_2(B)=\tfrac13B^3+(\chi(B)-1/3)B.
$$

These follow by summing the even or odd integer grids with multiplicity two, including the single zero when $n$ is odd; they are also checked directly for $n\le100$ by the second verifier.

Every high rank-two pair has folded sum $2m$. Let $L_h$ be its smallest modulus (largest is $U_2$). Since $d_1=d_6=0$, (6) gives

$$
N_h(L_h+U_2)=P_1(b_2)-P_1(b_1)+P_1(n)-P_1(b_6)+d_2=N_h(n+C_*)+d_2.
$$

Since $N_h>4$, the integer difference forces $d_2=0$ and $L_h+U_2=n+C_*$. In particular $N_h=U_2-L_h+1$ is odd. Hence $\chi(b_2)=\chi(b_3)=\chi(b_6)=1$. Rank-four inner pairs also have folded sum $2m$, so

$$
N_4(L_4+U_4)=P_1(b_3)-P_1(b_2)+d_3=2N_4(b_2+N_4)+d_3.
$$

Because $N_4>4$, we obtain $d_3=0$. All six defects are now zero. This means the assignment is exactly sorted: zones consist of consecutive folded positions, with possible ties at their boundaries only. In particular a boundary $B$ with $\chi(B)=1$ splits a symmetric pair of signed coordinates $\pm B$ between its adjacent zones; a boundary with $\chi(B)=0$ splits no pair. The central block is symmetric. The proof now separates the two parities of $N_m$.

#### 5. Odd middle-band count is impossible

Suppose $N_m$ is odd. Then $\chi(b_4)=\chi(b_5)=0$; the only split boundaries are $b_2,b_3,b_6$. Write $\sigma\in\{-1,1\}$ for the sign of the middle rank-two inner point at the split boundary $b_3$. The adjacent rank-four inner zone gets sign $-\sigma$ there. Since its pairs each contain exactly one positive and one negative signed point, it must get sign $\sigma$ at $b_2$. The high rank-two inner zone gets sign $-\sigma$ at $b_2$; its outer zone must consequently get sign $\sigma$ at $b_6$. The shared outer zone gets the opposite sign $-\sigma$ at $b_6$.

Every nonsplit symmetric pair contributes zero to a signed first moment. Thus the middle rank-two inner zone has signed sum $\sigma b_3$ and signed count $\sigma$. The rank-four inner zone has signed sum $\sigma(b_2-b_3)$, while the shared outer zone has signed sum $-\sigma b_6$. The total of the signed centers of rank-three and rank-five classes is zero, as those centers constitute the symmetric central zone. Their outer pairs therefore contribute zero in total to the shared outer zone (two points per class, with sum twice its center). A rank-four outer pair has the same signed sum as its inner pair. Subtracting these contributions from the shared outer zone proves that the middle rank-two outer points have signed sum $-\sigma(b_6+b_2-b_3)$.

For each middle rank-two class let $T$ be its raw folded inner coordinate, $\varepsilon$ its sign, and $m$ its modulus. Put $R'=b_3/n+v'$ and $\delta'=T-(nR'-m)$. The signed outer coordinate is $-\varepsilon(2m-T)$, so summing over these classes gives the exact identity

$$
-\sigma(b_6+b_2-b_3)=3\sigma b_3-2nR'\sigma-2\sum\varepsilon\delta'.
$$

Consequently

$$
2\sum\varepsilon\delta'=\sigma(b_6+b_2-2nv')=\sigma N_h.
$$

The last equality uses $b_6+b_2=n+C_*=L_h+U_2$ and $2nv'=2L_h-1$. Recall $R=i+v=j+u$. The actual deviation $\delta=T-(nR-m)$ is $\delta'+n(R'-R)$, and $\sum\varepsilon=\sigma$. The established boundary bounds give $|R'-R|<4\eta$ and $N_h/n>b-v-4\eta$, $N_m/n<v-u+4\eta$. Hence

$$
\frac1n\left|\sum\varepsilon\delta\right|\ge\frac{b-v}{2}-10\eta.
$$

By Cauchy–Schwarz and (4),

$$
nL\ge\frac{2K}{n}\sum\delta^2\ge\frac{2K((b-v)/2-10\eta)^2}{v-u+10\eta}>0.4514.
$$

The last inequality is certified by exact rational interval arithmetic, with the printed lower estimate $0.45145092879061494$. This contradicts (1). Thus no counterexample has odd $N_m$.

#### 6. Even middle-band count is impossible

Suppose instead $N_m$ is even. The exact zone sorting then has split-boundary vector

$$
\bigl(\chi(b_1),\ldots,\chi(b_6)\bigr)=(0,1,1,1,1,1).
$$

For each assigned branch extend its envelope polynomial, and write $p_{\rm ass}(D)=Q_{\rm ass}(D)-1/D$. The point-polynomial identity (2), now at the midpoint without averaging, gives

**Equation (7).**

$$
nh=\sum_x w_{\ell(x)}(T_x/n)-\sum_{\rm selected\ m}p_{\rm ass}(m/n)+\frac{2K}{n^2}\sum_{\rm middle}\delta^2.
$$

Let $W'=\sum_{q=0}^6\int_{b_q/n}^{b_{q+1}/n}w_q(t)\,dt$. Let $P'$ be the sum of the integrals of $p_{\rm ass}$ over each of the six contiguous modulus subbands, using the normalized half-cell endpoints $(L-1/2)/n,(U+1/2)/n$. Because each shifted point boundary is within $2\eta$ of its true knot, and the extended polynomial on either side dominates the other on its continuation across the knot, $W'\ge I$. Similarly $P'\le\int p$: on the original band an assigned continuation near a shifted switch is dominated by the active envelope; near an outer endpoint, a continuation outside its true band is nonpositive, and any omitted part of the true band has nonnegative penalty. The four enlarged outer bands do not overlap. These comparisons use the exact derivative and continuity checks of Section 3, not numerical proximity alone.

Define the point and modulus quadrature corrections by

$$
E_w=n\left(\sum_x w_{\ell(x)}(T_x/n)-nW'\right),\qquad E_p=n\left(\sum_{\rm selected\ m}p_{\rm ass}(m/n)-nP'\right).
$$

Since $I-\int p=H_*$, (7) implies $n^2(h-H_*)\ge E_w-E_p$.

The exact prefix moments (6) give, by summing the polynomial terms separately in each zone,

$$
E_w=\sum_{q=1}^6\left[\frac12(B_{q-1}-B_q)\chi(b_q)+(C_{q-1}-C_q)(\chi(b_q)-1/3)\frac{b_q}{n}\right].
$$

The endpoint terms vanish because $B_0=0$, $C_6=0$, $\chi(n)=0$, and $b_0=0$. Each $b_q/n$ lies within $2\eta$ of the true knot $\kappa_q$. Substitution of the even-middle split vector and these rational intervals yields the strict bound $E_w>0.4192$ (certified lower estimate $0.419208444158692$).

For the modulus sum, use the composite midpoint rule separately on each subband. All normalized modulus cells lie above $0.19$, so $|p_{\rm ass}'''(D)|=6/D^4<5000$. For a cell of width $1/n$ centered at $D$, Taylor expansion through the second derivative bounds its integral by $p_{\rm ass}(D)/n+p_{\rm ass}''(D)/(24n^3)$ with error at most $5000/(192n^4)$. Replacing the sum of midpoint second derivatives by its integral incurs at most $5000/(2n)$ in the normalized Riemann sum. There are at most $n$ modulus cells. In the scaled correction this yields the conservative bound

$$
E_p\le -\frac1{24}\sum_{\rm subbands}[p_{\rm ass}'(U')-p_{\rm ass}'(L')]+\frac{5000}{n},
$$

where $L',U'$ denote the normalized half-cell endpoints of the subband. All six subband endpoints are within $2\eta$ of the corresponding algebraic endpoints or switches. Since $p_{\rm ass}'=Q_{\rm ass}'+1/D^2$, the upper bound is evaluated by elementary rational interval arithmetic. The result is $E_p<0.3880$ (certified upper estimate $0.3879519167492649$).

Therefore $n^2(h-H_*)>0.0312$, a contradiction. This excludes the even case as well. The two cases exhaust every possible integer $N_m$.

#### 7. Conclusion and reproducibility

The preceding proof excludes every $n\ge10^{20}$ with no lattice approximation, number-theoretic height cutoff, or hypothesis about the distribution of endpoint phases. V20 excludes all $n\le10^{27}$; hence the ranges overlap, proving the all-length lower bound $h\ge H_*$. Every actual finite heft is rational, while the isolated algebraic endpoints yield $e^{H_*}$ algebraic and $H_*>0$. By the Hermite–Lindemann theorem $H_*$ is transcendental, so the inequality is strict for every finite cover. The inherited exact asymptotic construction gives the reverse bound on the infimum. This completes the proof stated above.

The finite part of the proof does not depend on the existence or rounding of an optimal continuum measure. For the upper bound and convergence, read the V18 positive feasibility proof and V13 asymptotic rounding proof in the nested prior archive. Those are mathematical proofs with computational certificates, not claims that an LP automatically has an integral solution. In particular no explicit integer cover arbitrarily close to the exact infimum is supplied here; the upper bound is a nonconstructive existence theorem. There can be no finite cover attaining the constant.

##### New verification

Run in the current directory (Python standard library only):

```
python verify_zones.py
python verify_polygons.py
```

Both were executed successfully. The first uses exact vertical decomposition of the feasible rank domains. The second uses independently implemented exact polygon clipping and quadratic minimization; it shares the algebraic coefficients and interval constants, not the classification enumeration. It also checks the folded prefix formulas against integer sums. The two implementations certify the same minimum proxy gaps. All proof-critical comparisons in the new certificates use rational arithmetic; floating point is used only for printing diagnostics. The exact root enclosure and symbolic identities are inherited from V19/V20, not re-proved by these two scripts alone.

##### Inherited verification

`prior_v20.zip` includes V20 and its nested V19 archive, which contains V18 and the earlier proofs. Follow each README for the individual certificates. In particular V20's `verify_lattice.py certificate_small.json certificate_large.json` verifies the overlapping finite exclusion, and `verify_profiles.py cross_profiles.txt` eliminates every surviving profile. V19 supplies the small-length exclusion below 4001, the stronger hinge inequality, the upper bound on the quadrature budget, and the rank exclusions. V20 supplies the symbolic dual-value identity. V18 supplies the positive construction, and its inherited notes supply the mathematical rounding proof. These prior checks were executed during the corresponding earlier investigations; their logs are included. The new V22 argument does not require the V21 exclusion through $10^{250}$.

Historical reference: G. Myerson, J. Poon, J. Simpson, *Incongruent restricted disjoint covering systems*, Discrete Mathematics 309 (2009), 4428–4434, DOI 10.1016/j.disc.2009.02.002. The original lower-heft question was restated by Gerry Myerson in [MathOverflow answer 499017](https://mathoverflow.net/a/499017). The rounding theorem uses J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8 (1996), 149–157. Historical novelty of this exact optimum has not been independently established, and the complete proof still merits independent review by specialists. No claim of formal verification or publication acceptance is made.

# Part II — Supremum of IRDCS heft


<a name="supremum-v1-full-current-manuscript"></a>

## Supremum — current bounds and proposed proof

*Original source: Supremum V1 archive, `note_max.md`. Full archived text follows; historical statements are preserved.*

### IRDCS: rigorous bounds on the supremum, and objective-preserving rounding

#### Scope and main results

Let $M_n$ denote the maximum heft of an IRDCS on $[1,n]$ and $H^{\rm sup}=\sup_n M_n$, with nonexistent lengths omitted. A single modulus-1 class may be permitted without affecting the bounds. We obtain the unconditional, computer-assisted universal upper bound

$$
H^{\rm sup}\le 10823/10000=1.0823.
$$

A feasible measure with exact point and modulus marginals has cost strictly greater than 1.0815245285. The continuum optimum is strictly less than 1.08222081. The proposed objective-preserving extension of V11/V13 rounding in Section 4 implies

$$
1.0815245285<\lim_{n\to\infty}M_n<1.08222081,\qquad
1.0815245285<H^{\rm sup}\le1.0823.
$$

The lower bound for integer systems and the limit statement depend on the previously proposed repair and absorption proofs. Those proofs have not received independent specialist review. The upper bound does not use either rounding or the previous V22 infimum proof. No exact supremum or assertion of attainment is made. We have not constructed an explicit integer cover at the new lower bound. Sara Logsdon's published example of length 123 gives the unconditional lower bound 1568262870808046655281038603/1456206771882744500227408800 = 1.076950678357596..., which can be independently checked by reconstructing the compact representation from the MathOverflow answer.

#### 1. A continuum dual upper bound

In normalized coordinates a rank-$k$ full progression belongs to the closed domain

$$
P_k=\{(a,d):0\le a\le d,\ a+(k-1)d\le1\le a+kd\},\quad k\ge2.
$$

Let $w$ be the nonnegative, symmetric, continuous piecewise-linear function with nodes $i/G$, $G=480$, and exact rational values $w_i/10^9$ from `upper480.json`. Extend it constantly outside the interval when necessary. Let $p\ge0$ be the piecewise-linear function defined by the exact nodes and values in that file, extended by zero to the leftmost interval. Both endpoint values of $p$ are zero. The dual inequality to be proved is

$$
\sum_{j=0}^{k-1}w(a+jd)+p(d)\ge1/d.
$$

For $k\le K=21$, fix $d$. The smallest point sum occurs at one of the endpoints of the allowed interval for $a$, or where $a+jd$ crosses a knot $i/G$. Thus the candidate affine lines for $a$ are $0,d,1-kd,1-(k-1)d$, and $i/G-jd$ for each point index and knot. The ordering of these lines, their membership in the allowed domain, and the piece of $w$ used in each point sum are fixed between their intersection values of $d$. Every intersection is either a domain endpoint or of the form $z/(G b)$ for integer $z$ and $1\le b\le k+1$. The certificate includes all such cuts in each rank domain, and all rank-domain endpoints. On a consecutive pair of cuts every eligible candidate point sum is affine in $d$. Since $1/d$ is convex, a linear $p$ that dominates $1/d$ minus that sum at both endpoints dominates throughout the interval. Nonnegativity of $p$ is also verified at the nodes. This proves the claimed inequality on the entire polygon for each of the small ranks, not merely sampled interior points.

The verifier independently generates the cut list and enumerates every boundary candidate at every cut. It uses integer cross multiplication (no floating-point comparison), checking 1,380,378 candidate evaluations.

For $k\ge K+1$, $d\le1/K$. Write $I=\int_0^1 w$, $L=\max|w'|$ and $V=\operatorname{TV}(w')$ for the constantly extended weight. The union of the consecutive length-$d$ midpoint cells centered at the progression's points contains $[0,1]$ except possibly for endpoint strips of length at most $d/2$ each. The integral of the extended nonnegative $w$ over these cells is therefore at least $I-d(w(0)+Ld/2)$. The exact midpoint integration error on a cell of width $d$ for a continuous piecewise-linear function is bounded by $d^2/8$ times the variation of its derivative on that cell, as follows by integrating the hinge function $(x-t)_+$ at a derivative jump $t$. Summing gives

$$
d\sum_j w(a+jd)\ge I-d(w(0)+Ld/2)-d^2 V/8.
$$

The rational check at $d=1/K$ proves the right side is at least 1 for every smaller $d$. This proves the inequality for every remaining rank. Moreover $I>1$, so uniform background mass in the continuum formulation costs no more than its point contribution to the dual. Integrating over the feasible measure program gives the universal continuum bound

$$
C\le U:=I+\int_0^1 p(d)\,dd<1.08222081.
$$

#### 2. Turning the continuum dual into an all-length upper bound

For a finite interval of length $n$, use normalized points $(x+\theta)/n$ for $x=0,\ldots,n-1$ and $0<\theta<1$. Every full congruence with modulus $m$ and at least two hits belongs to the corresponding closed domain above with $d=m/n$. Average the dual inequality over $\theta$, sum it over the selected classes, and use exact coverage, distinct moduli, and $p\ge0$. This gives

$$
h\le I+\frac1n\sum_{m=1}^{n-1}p(m/n).
$$

If $J_i$ is the signed derivative jump of $p$ at its interior knot $d_i$, the exact trapezoid error of a hinge is $J_i\{nd_i\}(1-\{nd_i\})/(2n^2)$. Linearity gives

$$
h\le U+\frac{1}{2n^2}\sum_i J_i\{nd_i\}(1-\{nd_i\})\le U+\frac{\sum_i(J_i)_+}{8n^2}.
$$

The final expression is at most 1.0823 for $n\ge4070$, checked exactly. For every $1\le n<4070$, the verifier evaluates an outward rational upper bound on the signed sum, replacing each $J_i$ by its upward rounding at scale $10^6$ and rounding each contribution upwards as well. If the result is greater than 1.0823, an independent discrete dual certificate is used. There are exactly 755 such lengths. Each certificate consists of $n$ integer point weights $v_x$ in units of $10^{-9}$. The modulus penalty is reconstructed, rather than trusted from the numerical optimization:

$$
P_m=\max(0,n/m-\min_{0\le a<\min(m,n-m)}\sum_{x\equiv a\bmod m}v_x/10^9).
$$

The sum $(\sum_xv_x/10^9+\sum_mP_m)/n$ is then a rigorous upper bound on every admissible cover at that length. All the sums, minima, and final comparisons use exact rational or integer arithmetic in `verify_upper_tight.py`. No feasible integer cover is needed to certify an upper bound. The code checks that the exception list exactly agrees with the recomputed list, so no length is missed.

Executed output:

```
PASS exact continuous constraints 1380378 vertex evaluations
PASS asymptotic upper < 1.08222081 and tail n >= 4070
PASS all 4069 small lengths; exceptional discrete certificates 755
PASS global upper bound <= 1.0823
```

The data for the weaker 1.0825 bound are superseded and are not needed.

#### 3. Exact continuous primal construction

The file `exact_maxprice960.json` contains 712 positive rational weights on segment reflection orbits. Its resolution is $B=960$. A segment described by $(k,A,M,a,m)$ has endpoints $(A,M)/B$ and $(a,m)/B$ in the progression domain. Weight $z$ means total orbit mass $z/B$, split equally between the segment and its reflection in the interval midpoint. The coordinate projection of a uniform segment is uniform on the interval between its projected endpoints, provided these differ. Accordingly the point density on each unit mesh cell has contributions $z/(2|a+jm-A-jM|)$ from the segment and reflection, and the modulus density has contributions $z/(2(m-M))$. The verifier uses difference arrays of exact rational numbers to check all projection marginals on every cell. Each segment has nonzero slopes in all projections and lies in the correct rank domain, with strict interior except possibly endpoints. Hence these are genuine feasible continuum measures.

Their exact cost can be expressed using logarithms. A rational lower bound is obtained by integrating the degree-five alternating geometric truncation of $1/(M+v)$ on $0\le v\le m-M$. For each orbit this gives

$$
z\sum_{j=0}^5\frac{(-1)^j(m-M)^j}{(j+1)M^{j+1}}
$$

which is a pointwise lower bound after integration since the remainder of an odd geometric truncation is nonnegative. `verify_lower.py` reconstructs and checks this exact rational sum. The cost exceeds 1.0815245285, strictly. The exact rational certificate was reconstructed from a floating-point column-generation solution, but no correctness assumption about that solution is used in verification. The optimization searched ranks 2 through 15; the final solution uses ranks 2 through 10.

#### 4. Objective-preserving extension of the earlier rounding proof

V11 Theorem 1 states a one-sided upper bound for cost, not a corresponding lower bound. V13 extends the repair and rounding argument to finite-rank measures, including singular measures, with small mean point deficits. We propose the following modification to its matching step. All prior repair, smoothing, absorption and weighted-codegree hypotheses are still required. This argument does not independently validate those inherited lemmas.

After the V13 repair, let $y_R$ be the fractional weights of surviving congruence classes. Point degrees are exactly 1 on the surviving points, modulus capacities are at most 1, weights are $O(1/n)$, and all normalized moduli are at least $c>0$. Partition $[c,1]$ into a fixed finite set of bins of width at most $\tau$. Let $S_i=\sum_{R\in i}y_R$ be the fractional number of classes in bin $i$. Instead of the V11 slot count $\lceil S_i+\gamma n\rceil$, introduce

$$
b_i=\max(\lceil S_i\rceil,\lceil\sqrt n\rceil)
$$

slot vertices for bin $i$. As in V11, replicate each row with each of its bin slots and weight each replicated edge by $y_R/b_i$. Slots have weighted degree $S_i/b_i\le1$. All other degrees are unchanged. Weighted codegrees involving one slot are $O(n^{-1/2})$, and all the remaining codegrees are as in V11. Edge rank stays bounded.

Distinguish both the surviving points and the slots of bins with $S_i\ge n^{2/3}$. The distinguished slots have degree $1-O(n^{-2/3})$, and the distinguished set has size $\Theta(n)$, since the total slot count is $O(n)$ and there are $n-o_\rho(n)$ surviving points. The weighted matching theorem used in V11 gives a matching omitting only $o(n)$ distinguished vertices. For each large bin the number $t_i$ of selected classes is at least $b_i-o(n)$ and at most $b_i$, hence $t_i=S_i+o(n)$. For every small bin both $t_i\le b_i$ and $S_i$ are $O(n^{2/3})=o(n)$, giving the same conclusion. Thus all bin counts are preserved to $o(n)$, rather than merely bounded above.

Within each bin the normalized reciprocal $1/d$ varies by at most $\tau/c^2$. The total class count and total fractional class count are at most $n/2$, so

$$
\left|\sum_{R\text{ matched}}\frac1{m_R}-\sum_R\frac{y_R}{m_R}\right|\le \frac{\tau}{c^2}+o(1).
$$

The V13 repair already bounds the sum of absolute heft changes; its deleted row weights also have negligible total cost when deletion parameters tend to zero and the support is bounded away from zero. The reservoir cost is small and the final absorption changes heft by a small amount in absolute value, since all its moduli are $\Omega(n)$. Keeping the original order of choices of smoothing, mixing, repair and reservoir parameters, and then choosing $\tau$ sufficiently small, makes the total absolute cost error arbitrarily small. For the finite-rank exact measure of Section 3 this is precisely what is needed to deduce the integer supremum lower bound.

The same argument extends to the full continuum program: use the V13 truncation and uniform-background replacement before rounding. The cost of the omitted ranks tends to zero by monotone convergence, and the point deficit tends to zero. Cost is finite for every feasible measure, since $d^{-1}\le k+1\le3k/2$ and the total point mass is 1. Conversely V13 compactness applies to arbitrary sequences of covers, not just minimizers, because their costs are bounded. The subsequential continuum limit retains the limiting cost, with high ranks represented by uniform background. Hence, assuming the prior rounding proof, the maximum of the continuum program is attained and equals $\lim M_n$; this still does not determine the global supremum, which could exceed that limit at an exceptional finite length.

#### 5. Status of other extensions

III: V11 Theorem 1 explicitly asserts an absolute positive $c$ (for fixed initial continuous support) and moduli $m\ge cn$ in its resulting covers. Taking $n$ arbitrarily large proves unbounded minimum modulus, conditional on that theorem. The bound is present in the theorem statement itself, rather than inferred from the V22 infimum computation.

VI: The Wilson repository `https://github.com/Aperturesurvivor/irdcs-three-hits` reports exhaustive searches through length 107 with no nontrivial three-hit cover, but explicitly states that its large UNSAT runs have not been independently certified. The V11 absorbing gadgets use two-hit classes, so the rounding lemma cannot simply be reused for this restriction. This release does not claim a three-hit solution or new exhaustive search result. VII is deferred.

#### 6. Reproduction and references

Run in the package directory:

```
python verify_upper_tight.py
python verify_lower.py
```

Both verifiers use only the Python standard library. The point-weight and segment certificates are exact data; the discovery scripts used NumPy, SciPy, Numba, and the HiGHS backend. Numerical search at resolution 960 was stopped by its time cap; the saved rationalized feasible solution, not a claim of mesh optimality, is verified. For the upper discovery, the final partial solver iterate at resolution 480 was rationalized and rechecked over all constraints; solver convergence is not a hypothesis of the proof.

References: G. Myerson, J. Poon, J. Simpson, *Incongruent restricted disjoint covering systems*, Discrete Math. 309 (2009), 4428–4434, DOI 10.1016/j.disc.2009.02.002. Myerson, MathOverflow answer 499017, includes Sara Logsdon's length-123 compact construction. J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8 (1996), 149–157, Theorem 1.5. V11 and V13 inherited research notes included in this archive. Historical novelty of the stronger bounds has not been independently established.
# Part III — Extension problems: exact handoff

## III. Arbitrarily large minimum modulus

**Question:** Given $M\in\mathbb N$, does there exist a nontrivial IRDCS with every modulus greater than $M$?

**Proposed solution.** V11 Theorem 1 (reproduced in Part IV) explicitly produces covers for all sufficiently large even $n$ whose moduli satisfy $m_R\ge c n$, with $c>0$ depending on the fixed support of its initial continuum construction. The antecedent is nonvacuous: V11 supplies its rational polygonal feasible measure. Fix that measure and a positive approximation tolerance, hence fix $c>0$. Choose an even $n$ beyond the threshold in the theorem and $n>M/c$. Then every modulus exceeds $M$. This establishes the desired property if V11 is correct. It needs neither V22 nor the numerical value of the infimum. No new standalone integer construction is supplied here; audit V11 rather than treating this corollary as an independent proof.

An elementary feasible continuous starting point (also consistent with the auxiliary cover in the earlier notes) is density $f(a,d)=1/(d\log5)$ on $1/10\le d\le1/2$, $0\le a<d$, split according to its full-progression rank. For almost every $t,d$ there is exactly one $a=t\bmod d$ giving the hit at $t$; hence its point marginal is $\int_{1/10}^{1/2} (d\log5)^{-1}\,dd=1$, and its modulus marginal is $1/\log5<1$ on that band. Its cost is 1, all ranks are bounded, and its moduli are bounded away from zero. V13's broader measure rounding would therefore give the same unbounded-minimum conclusion, provided the inherited repair and absorption proof preserves the stated linear lower bound on moduli. This observation is not a replacement for that proof.

## V.b. Exact supremum — precise remaining obligations

The current certified continuum bracket and global upper bound are recorded in Part II. To complete this part, a useful sequence of proof obligations is:

1. Discover the true contact set for a maximizing dual; determine whether the number of active rank bands is finite or there is a small-modulus tail. A numerical optimizer or the 960-grid witness is not enough to decide this.
2. Obtain an exact primal measure and dual pair with matching objective, using a justified algebraic or other analytic representation. Check every rank, including unbounded ranks if necessary.
3. Establish objective-preserving rounding (the proposed slot modification in Supremum V1), or find an independent family of integer covers approaching the continuum value.
4. Exclude all finite lengths with strictly greater heft, or find and certify the exceptional finite maximizer. A convergent sequence does not rule out an exceptional length. Unlike the infimum, a finite supremum may be attained.

Do not infer exact equality from small numerical gaps or from a large finite search. In particular the V22 seven-zone proof is specific to its minimizing dual and cannot simply be re-used with inequalities reversed.

## VI. IRDCS with minimum hit count $k\ge3$

**Question:** Does there exist a nontrivial IRDCS in which every congruence class has at least three points? More generally, study existence for prescribed $k\ge3$.

### External evidence and reduction

Josiah Wilson's [IRDCS Three Hits repository](https://github.com/Aperturesurvivor/irdcs-three-hits) reports completed exact-cover searches for primitive lengths through 107, using Algorithm X / dancing links. It explicitly qualifies the large UNSAT runs as not independently certified with proof traces. If the solver and reduction are valid, the smallest three-hit example would have $n\ge108$. No such example is supplied here. The repository has alternative CP-SAT and SAT formulations and a branch-coverage auditor; none proves the unbounded impossibility problem.

The reduction to minimum modulus at least 4 in a minimum-length counterexample is elementary. If a selected modulus is 2, any other admissible row with an odd modulus intersects that selected parity lane, since it has at least two hits. Thus all other moduli are even. Restrict to the other lane and divide the points and moduli by 2, obtaining a smaller cover. This cover cannot consist of one modulus-1 row, as the original modulus 2 is already used. If a selected modulus is 3, any other row with at least three hits and modulus not divisible by 3 visits all residues modulo 3 and intersects it. All other moduli are divisible by 3. Restrict to either remaining lane and rescale; the same reasoning gives a smaller nontrivial three-hit cover. This excludes 2 and 3 from a minimal nontrivial example. Modulus 1 is disallowed by nontriviality. The argument does not exclude every larger modulus.

### Exact finite feasibility model

For a specified $n,k$, let the candidate rows be

$$
\mathcal A_{n,k}=\left\{(a,m): 1\le m\le\left\lfloor\frac{n-1}{k-1}\right\rfloor,\ 0\le a<\min(m,n-(k-1)m)\right\}.
$$

Introduce binary variables $x_{a,m}$. Feasibility is

$$
\sum_{(a,m)\in\mathcal A_{n,k}:\,t\equiv a\pmod m}x_{a,m}=1\quad(0\le t<n),\qquad\sum_a x_{a,m}\le1\quad(\text{each }m),\qquad \sum_{a,m}x_{a,m}\ge2.
$$

For $k=2$ it also gives a finite exact optimization model for heft, with objective $\sum x_{a,m}/m$. For SAT/ILP one may remove modulus 1 and, for the minimal three-hit existence search only, remove moduli 2 and 3 by the reduction above. Positive witnesses must be independently checked by reconstructing the full residue classes, counting hits, enforcing distinct moduli and checking coverage. A timeout is UNKNOWN, not UNSAT. A finite UNSAT certificate does not answer the unbounded question.

### Why the earlier rounding theorem is insufficient

The V11 reservoir uses two-point progression gadgets, and the repair band contains rank-two classes. It is invalid to restrict the continuum LP to $k\ge3$ and invoke that theorem unchanged. The natural new target is an exact feasible continuum measure with support in $k\ge3$, together with a new fractional repair and absorbing mechanism that never introduces a two-hit row. Alternatively, a directly verified finite witness would settle the existence question for $k=3$ without rounding. Neither route is completed in this dossier.

## VII. Multidimensional generalization

No multidimensional theorem or numerical certificate is part of the current investigation. Before proving anything, choose a precise model. One possible extension is a rectangular integer box, full cosets of finite-index sublattices intersected with that box, distinct sublattices (or distinct indices if that is the intended condition), at least $k$ hits per selected coset, and heft equal to the sum of inverse indices. Another natural choice is coordinatewise congruence classes with distinct modulus vectors and cost $1/(m_1\cdots m_d)$. These choices are not equivalent, and no claim is made for either. Decide first whether the research question is existence, minimum modulus/index, infimum/supremum of heft, or asymptotic behavior; then derive a new measure model and prove a new rounding theorem. This section is a suggested formulation, not a result of V22.

## Primary external references

- G. Myerson, J. Poon, J. Simpson, *Incongruent restricted disjoint covering systems*, Discrete Mathematics 309 (2009), 4428–4434. https://doi.org/10.1016/j.disc.2009.02.002
- G. Myerson, MathOverflow answer 499017 (original computational open-question context and published examples): https://mathoverflow.net/a/499017
- P. R. Emanuel, *Covering Systems*, doctoral dissertation (2011; repository DOI https://doi.org/10.25949/19441907).
- 2012 INTEGERS 12A, Article A8, odd IRDCS: https://math.colgate.edu/~integers/a8self/a8self.pdf
- Josiah Wilson, IRDCS Three Hits (preliminary computational artifact): https://github.com/Aperturesurvivor/irdcs-three-hits
- J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8 (1996), 149–157. Theorem 1.5 is used in the proposed rounding argument.
- D. E. Knuth, *Dancing Links*, arXiv:cs/0011047, https://arxiv.org/abs/cs/0011047.


# Part IV — Full inherited mathematical proofs, in dependency order


## V11: asymptotic rounding, spectral repair and absorption

*Original source: V12 archive, `irdcs_v12/irdcs_v11/note.md`. Full archived text follows; historical statements are preserved.*

### Asymptotic rounding of restricted disjoint covering systems

Computational research note, 27 November 2026. Not independently peer reviewed.

#### Result

Let $H_n$ denote the minimum heft of an IRDCS on $[1,n]$ (and $+\infty$ when none exists). The previously verified lower bound is $H_n\geq 1232827/1250000=0.9862616$ for every $n$. We prove here that

$$
\limsup_{n\to\infty,\ n\text{ even}} H_n\le U=0.9862738091287383777925427820853821187892145136040375909\ldots.
$$

Here $U$ is the exact rational number in `exact480.json` (field `upper_taylor6`), not the displayed rounded decimal. In particular every sufficiently large even length admits a genuine IRDCS of heft strictly below $0.98627381$. The proof is an existence theorem: it does not supply an explicit integer length at which the new upper bound is attained. The best previously exhibited finite certificate at length 146 is therefore not a global minimizer. The global infimum is not yet determined; the remaining interval has width less than $0.000012210$.

The new ingredient is an asymptotic rounding theorem using a bounded-rank hypergraph matching theorem, a reservoir that absorbs leftover points, and an exact fractional repair lemma. This turns a continuous certificate into an upper bound on integer covers, rather than confusing a fractional optimum with an integer one.

#### 1. Continuous model and rounding theorem

Use the interval $[0,1]$ in the continuous model and $\{0,\ldots,n-1\}$ for the discrete model (translate by one to recover the original convention). For an integer $k\ge2$ let

$$
D_k=\{(a,d):0<d<1,\ 0\le a<d,\ a+(k-1)d<1\le a+kd\}.
$$

Boundaries have zero planar measure. A nonnegative density $f_k(a,d)$ on $D_k$ represents progressions $a,a+d,\ldots,a+(k-1)d$. Define point coverage density and modulus density by

$$
q(t)=\sum_k\sum_{j=0}^{k-1}\int_0^1 f_k(t-jd,d)\,dd,
$$

$$
p(d)=\sum_k\int_0^d f_k(a,d)\,da,
$$

where each density is extended by zero off its domain. The fractional heft is

$$
C(f)=\sum_k\int_{D_k}\frac{f_k(a,d)}d\,da\,dd=\int_0^1\frac{p(d)}d\,dd.
$$

**Theorem 1 (asymptotic rounding).** Suppose $f_k$ are finite sums of nonnegative multiples of indicators of nondegenerate polygons contained in the closure of $D_k$, for finitely many $k$, and their supports have $d\ge a_0>0$. Suppose $q=1$ almost everywhere and $p\le1$ almost everywhere. Then for every $\delta>0$ and all sufficiently large even $n$ there is an IRDCS of heft at most $C(f)+\delta$. All its congruences may be chosen to have moduli at least $c n$ for a fixed $c>0$ (depending on $a_0$). Consequently the displayed limsup is at most $C(f)$.

All polygons and density coefficients in our application are rational. The proof of the theorem does not require rationality.

##### 1.1. Discretization

Write $f=\sum_k f_k$. Choose its values on polygon edges to be zero for each indicator; set it also to zero on the finitely many vertical lines on which the modulus marginal might be exceptional. These modifications do not alter the integrals and ensure $p(d)\le1$ everywhere. Since the supports are bounded away from $d=0$ and only finitely many polygons occur, $f$ is bounded and there is a uniform finite bound on the number of constant pieces of its restriction to any line not lying along an exceptional polygon edge.

For $m<n$ and $0\le a<m$, give the discrete class $R_{a,m}=\{a,a+m,\ldots\}\cap\{0,\ldots,n-1\}$ the weight

$$
y_{a,m}=\frac1n\int_0^1 f((a+u)/n,m/n)\,du.
$$

If a point of the integrand belongs to $D_k$, the number of discrete hits is exactly $k$: $a+u+jm<n$ iff $a+jm<n$ for integer $a,j,m,n$ and $0<u<1$. Thus positive weights occur only on admissible classes with $m\ge a_0n$. In particular they have bounded size and weight $O(1/n)$. Summing over residues for a fixed $m$ gives $p(m/n)\le1$ exactly, by change of variable. For each integer $x$, the class containing $x$ for modulus $m$ has residue $a=x\bmod m$. Put $t=(x+u)/n$. Its integrand is $\sum_{k,j} f_k(t-jm/n,m/n)$, since $0\le a+u<m$. For almost every $u$, this is a finite piecewise-constant function of $m/n$ with uniformly bounded number of pieces and heights (there are boundedly many $j$). Its Riemann sum differs from its integral, $q(t)=1$, by $O(1/n)$ uniformly in $x$ and nonexceptional $u$. A line coinciding with a polygon edge or a projected vertex causes at most finitely many exceptional values of $t$, which do not affect the integral over $u$. Hence

$$
\sum_{R\ni x}y_R=1+O(1/n)\quad\text{uniformly in }x.
$$

The fractional heft tends to $C(f)$: it is $n^{-1}\sum_{m=1}^{n-1}p(m/n)/(m/n)$, a Riemann sum of a bounded piecewise-continuous function.

##### 1.2. A robust fractional repair lemma

Let $M_n=\{m:n/3<m<n/2\}$, $s_n=|M_n|\sim n/6$. For a residue class $R$ let $v_R$ be its point-incidence vector. For these moduli all classes have either two or three points. Define the real symmetric matrix

$$
G_n=\frac1{s_n}\sum_{m\in M_n}\sum_{a=0}^{m-1}v_{R_{a,m}}v_{R_{a,m}}^{\mathsf T}.
$$

It has diagonal entries 1, and for $x\ne y$ its entry is

$$
\frac1{s_n}\bigl({\bf1}_{|x-y|\in M_n}+{\bf1}_{|x-y|\text{ even},\ |x-y|/2\in M_n}\bigr).
$$

**Lemma 2.** There is an absolute $c_0>0$ with $G_n\succeq c_0 I$ for all sufficiently large even $n$. If $U$ is obtained by deleting at most $\rho n$ points and we forbid at most $\rho n$ moduli, write $G'_U$ for the same sum (with denominator $s_n$) over rows of the band not meeting any deleted point or forbidden modulus, restricted to $U$. For all sufficiently small fixed $\rho$, $G'_U$ is invertible and $\|(G'_U)^{-1}\|_{\infty\to\infty}=O(1)$ uniformly in $n,U$ and the forbidden moduli.

*Proof of spectral gap.* The parity-dependent part of the matrix must be retained. Embed an even-$n$ vector $u$ as two step functions $u_r(t)$, $r\in\{0,1\}$, on cells $[2i/n,2(i+1)/n)$, with value $u_{2i+r}$. Use the Hilbert space of two copies of $L^2[0,1]$, with measure $dt/2$ on each copy. Thus the squared norm equals $n^{-1}\sum_x u_x^2$. The off-diagonal matrix defines an integral operator $K_n$ on this space whose kernel is $n(G_n)_{xy}$ for the corresponding cells $x\ne y$, and zero for $x=y$. It agrees with $G_n-I$ on the embedded subspace. By dominated convergence the kernels converge in $L^2$ to the bounded kernel

$$
K_{rt}(x,y)=6\bigl({\bf1}_{1/3<|x-y|<1/2}+{\bf1}_{r=t}{\bf1}_{2/3<|x-y|<1}\bigr).
$$

Indeed $n/s_n\to6$, cell representatives differ from their coordinates by $O(1/n)$, and even differences correspond exactly to the same parity. Kernel convergence implies operator norm convergence by the Hilbert-Schmidt inequality. The limit $K$ is compact and self-adjoint. Put $G=I+K$. Direct expansion, changing variables for the pair of positions two steps apart, gives its quadratic form

$$
\langle f,Gf\rangle=\frac64\sum_{r,s=0}^1\int_{1/3}^{1/2}\int_0^d\left(\sum_{j\ge0:\ a+jd<1} f_{r+js\pmod2}(a+jd)\right)^2\,da\,dd.
$$

For completeness, the diagonal terms give $\frac12\sum_r\int f_r^2$; adjacent points have independent parities after summing over $r,s$; points two steps apart have the same parity and the change of variable $y=x+2d$ has Jacobian 2. These are precisely the diagonal and two parts of the kernel above. Thus $G$ is positive semidefinite.

If its quadratic form vanishes, every pair/triple sum in the integral is zero almost everywhere, for each choice of parities. The two-point classes imply $f_r(x)+f_t(y)=0$ for both parities $r,t$ and almost all pairs with

$$
0<x<1/2,\qquad \max(x+1/3,2x,(1+x)/2)<y<x+1/2.
$$

These inequalities exactly guarantee $1/3<y-x<1/2$, $x<y-x$, and $x+2(y-x)>1$. For each $x\in(0,1/2)$ the displayed open interval for $y$ is nonempty, and its endpoints depend continuously on $x$. Every sufficiently small neighborhood of $x$ shares a positive-length subinterval of admissible $y$. Fubini's theorem therefore implies that both $f_r$ are a.e. constant on that neighborhood with the same constant. Overlap of neighborhoods and connectedness of $(0,1/2)$ yield a common constant $A$ on the entire lower half. Each $y\in(1/2,1)$ has an open interval of admissible $x$ (take $x$ slightly above $y-1/2$), so $f_t=-A$ a.e. on the upper half for both parities. Now the three-point classes with $1/3<d<1/2$ and $0<a<1-2d$ give a sum equal to $A$ or $-A$ (first point lower, last upper, middle one or the other), hence $A=0$. Thus $G$ has zero kernel.

Since $K$ is compact, positivity and zero kernel imply a strict spectral gap: otherwise unit vectors $g_i$ would have $\langle g_i,Gg_i\rangle\to0$. Cauchy-Schwarz for the positive form yields $\|Gg_i\|^2\le\|G\|\langle g_i,Gg_i\rangle\to0$. Compactness gives a convergent subsequence of $Kg_i$, hence of $g_i=Gg_i-Kg_i$, whose norm-one limit belongs to the kernel, a contradiction. Operator-norm convergence transfers a positive lower bound to $G_n$ on each embedded subspace.

*Proof of deletion robustness.* The principal submatrix of $G_n$ on $U$ has the same positive lower bound. For a surviving point $x$, each deleted modulus discards at most one row containing $x$; each deleted point $y\ne x$ discards at most two rows containing $x$, by the entry formula. Every discarded row has at most three points. The symmetric difference between the principal submatrix and $G'_U$ therefore has absolute row sums $O(\rho)$, so operator norm $O(\rho)$. For sufficiently small $\rho$, $G'_U$ has spectral gap at least $c_0/2$, diagonal at least $1/2$, and off-diagonal entries $O(1/n)$. If $G'_Uv=b$, the Euclidean bound is $\|v\|_2\le(2/c_0)\|b\|_2$. In each coordinate, using the diagonal bound and Cauchy-Schwarz on the other entries gives $|v_x|\le 2(|b_x|+O(1/n)\sqrt n\|v\|_2)=O(\|b\|_\infty)$. This proves the claimed inverse norm. $\square$

##### 1.3. Auxiliary uniform fractional cover and reserved-point deletion

Give every residue of every modulus $m\in[\lceil n/10\rceil,\lfloor n/2\rfloor]$ the weight $\theta_n/m$, where $\theta_n=(\sum_m1/m)^{-1}\to1/\log5<1$. All these classes are admissible with bounded hit count, every point has coverage exactly 1, and the total weight for each modulus is at most $\theta_n$. Its fractional heft is 1. In particular this cover supplies weights at least $c_1/n$ on all rows of $M_n$.

Mix the original weights with this auxiliary cover in proportions $1-\eta,\eta$ for a fixed small $\eta>0$. The mixed point coverage is $1+O(1/n)$, each modulus has slack at least $\eta(1-\theta_n)$, the heft tends to $(1-\eta)C(f)+\eta$, and each weight is $O(1/n)$ (constants may depend on $f,\eta$). Each row of $M_n$ has weight at least $c_1\eta/n$.

We can delete $O(\rho n)$ arbitrary points and forbid $O(\rho n)$ arbitrary moduli, for sufficiently small $\rho$ depending on $f,\eta$, while retaining an exact fractional cover of the surviving points using only globally admissible rows disjoint from the deleted points and forbidden moduli. Indeed, discard all conflicting rows. At a surviving point, a forbidden modulus removes at most one incident row, and another point shares at most $K-1$ rows with it, where $K$ is a uniform bound on the number of hits per supported row (a pair at distance $\ell$ can belong to a row only when $\ell=jm$ for $1\le j<K$). Thus the deficit $b_x=1-\sum_{R\ni x}y_R$ is uniformly $O(\rho+1/n)$, including any initial small overcoverage. Solve $G'_Uv=b$, where $G'_U$ is as in Lemma 2. Add

$$
\Delta y_R=\frac1{s_n}\sum_{x\in R}v_x
$$

to the remaining rows of $M_n$. This changes the coverage vector by exactly $G'_Uv=b$. Lemma 2 implies $|\Delta y_R|=O((\rho+1/n)/n)$. Choose $\rho$ sufficiently small compared with $\eta$ and take $n$ sufficiently large. Positivity on the adjusted rows is preserved by their lower bound $c_1\eta/n$, and the modulus slack is preserved because each modulus has at most $n$ rows. The added fractional heft in absolute value is $O(\rho+1/n)$ (at most $n^2$ adjustments, each with reciprocal modulus $O(1/n)$). All surviving weights are still $O(1/n)$; every point degree equals 1, and all modulus degrees are at most 1.

##### 1.4. Absorbing reservoir (the exact-completion mechanism)

We now specify the deleted points and forbidden moduli used in the preceding lemma. Choose small positive constants $\epsilon$ and $\sigma$ (depending on $f,\eta$), both tending to zero as desired. All intervals below are normalized by $n$; rounding their endpoints to integer positions makes no difference to the strict inequalities for sufficiently large $n$. Select a central set $C=\{x:|x/n-1/2|\le\epsilon\}$ and two sets $Y_+,Y_-$, each of size $\lfloor\epsilon n/10\rfloor$, in the rightmost band $[1-\epsilon/2,1-\epsilon/4]n$ and its reflection $x\mapsto n-1-x$, respectively. First choose a set $F$ of externally reserved moduli from $(n/2,n)$ with $|F|\le2\sigma n$, such that for every $x$ outside $C$ on the left, at least $\sigma|Y_+|/2$ choices of $y\in Y_+$ have $y-x\in F$; symmetrically for right-side $x$ and $Y_-$. To see existence, include each modulus independently with probability $\sigma$. For fixed $x$, these differences are distinct and in $(n/2,n)$ for sufficiently large $n$, hence the number of available choices is binomial. The elementary Chernoff bound and a union bound over at most $n$ points prove the claim with probability tending to one, together with the bound on $|F|$. The pairs $\{x,y\}$ have exactly two hits because their distance exceeds $n/2$.

Precover each $x\in C$ by a triple $\{x-d,x,x+d\}$ with modulus $d\in[.36,.37]n$. For sufficiently small $\epsilon$, its two endpoints are in the interval outside $C$ and $Y_\pm$, and $x-2d<0$, $x+2d\ge n$. Thus it is exactly the stated full congruence class. Choose moduli and endpoints greedily, avoiding all previously used vertices and moduli. There are $\Theta(n)$ choices for each triple, and each previously used point or modulus eliminates only a bounded number of choices. Since $|C|=O(\epsilon n)$, all choices can be made if $\epsilon$ is sufficiently small.

For every high-side $y\in Y_+$, reserve four points

$$
A_y=\{y,c,c-d,c+d\},\qquad c\in[.38,.40]n,\quad d\in[.34,.36]n.
$$

There is a base partition of $A_y$ by two pairs

$$
\{c,y\}\quad(m=y-c),\qquad \{c-d,c+d\}\quad(m=2d).
$$

There is an alternative partition of $A_y\setminus\{y\}$ by the triple $\{c-d,c,c+d\}$ (modulus $d$). For small $\epsilon$ these are full congruence classes on the original length-$n$ interval. In the first pair $y-c>n/2$, in the second $2d>n/2$; for the triple, $c-d\ge0$, $c+d<n$, $c-2d<0$ and $c+2d\ge n$. Reflect the same gadget for $y\in Y_-$. All three internal moduli of each gadget are distinct: they lie in disjoint bands. Choose the gadgets one by one so that their points are disjoint from one another and all central triples; avoid the entire preselected $Y_\pm$ in choosing other points, and reserve **all three** internal moduli, making them distinct from every earlier internal or central modulus and avoiding $F$. This can be done greedily: first choose $c$ (its vertex and $y-c$ each exclude at most one choice per forbidden item); then choose $d$ (each forbidden point excludes at most two choices, each forbidden modulus at most two). Each choice interval has a fixed positive length times $n$, and the total forbidden sets have size $O((\epsilon+\sigma)n)$. Take $\epsilon,\sigma$ small enough. This also proves that all points of all gadgets are distinct. Reserve all central-triple points, all gadget points and all internal/central moduli, and forbid also every modulus in $F$. The removed sets are of size $O((\epsilon+\sigma)n)$, so the repair lemma of Section 1.3 applies by taking these two constants sufficiently small. The base covers cost $O(\epsilon)$ because all their moduli are $\Omega(n)$.

The key property is that any $x$ outside the reservoir on the left of the central set can be inserted into a chosen high gadget with $y-x\in F$: replace its base pairs by the triple with modulus $d$ and the new pair $\{x,y\}$ with modulus $y-x$. This changes the covered points from $A_y$ to $A_y\cup\{x\}$. Likewise for right points and low gadgets. If there are $o(n)$ leftover points, insert them greedily. For each $x$ there were $\Omega(n)$ candidate gadgets with difference in $F$; each previously inserted point removes at most one candidate by using that gadget and at most one candidate by consuming its external modulus (for fixed $x$, distinct $y$ give distinct differences). Thus an available gadget always remains. No other chosen class uses an internal or external reserved modulus. The unused gadgets retain their base covers. The incremental heft is $O(o(n)/n)=o(1)$, regardless of its sign.

##### 1.5. Almost-perfect matching with an objective budget

Use the following established bounded-rank weighted form of Kahn's hypergraph matching theorem: for a sequence of hypergraphs of bounded maximum edge size with fractional matchings of vertex degree at most 1, if a distinguished set $X$ of growing size has minimum weighted degree $1-o(1)$ and the maximum weighted codegree of two distinct vertices is $o(1)$, there is a matching covering $|X|-o(|X|)$ members of $X$. See J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8 (1996), 149–157, Theorem 1.5; this precise form is also stated as Theorem 4.2 of *The Choice Number of Random Graphs*, arXiv:2610.35003.

Apply the theorem to a hypergraph with vertices consisting of surviving points $U$, available moduli, and additional objective-budget slots as follows. Partition the normalized modulus range $[c,1]$, $c=\min(a_0,1/10)>0$, into finitely many bins of width at most $\tau$. For bin $i$ with lower endpoint $l_i\ge c$, let $S_i$ be the sum of the repaired fractional row weights for moduli in that bin. Introduce $b_i=\lceil S_i+\gamma n\rceil$ distinct slot vertices for a small fixed $\gamma>0$. Replace each row $R$ of modulus $m$ in bin $i$ by $b_i$ hyperedges, each containing its point set, the modulus vertex $m$, and one of the slots in that bin. Give each such edge weight $y_R/b_i$. These are bounded-rank edges. Point degrees equal 1 by the repair lemma; modulus degrees are at most 1; each slot has degree $S_i/b_i\le1$. Weighted codegrees of two point vertices are $O(1/n)$ by the bounded number of possible common rows. A point and a modulus have weighted codegree at most $O(1/n)$ by uniqueness of the residue. A slot and a point or modulus have codegree at most $1/b_i\le1/(\gamma n)$; two distinct slots or two moduli have codegree zero. These exhaust all types. Thus Kahn's theorem gives a matching covering all but $o(n)$ of $U$ (which has size $n-O((\epsilon+\sigma)n)$). The matching chooses disjoint full congruence classes and distinct moduli.

The slot vertices bound the number of classes in bin $i$ by $b_i$, so their total heft is at most

$$
\sum_i\frac{b_i}{n l_i}\le\sum_R\frac{y_R}{m_R}+O(\tau)+O(\gamma\cdot\#\text{bins})+O(\#\text{bins}/n).
$$

Here $|1/l_i-1/(m_R/n)|\le\tau/c^2$, and $\sum_R y_R\le n/2$ since each row covers at least two points and point degrees equal 1. The constants may depend on $c$. The budget slots are not part of the resulting cover and may be discarded.

Insert the $o(n)$ leftovers with the gadgets from Section 1.4. This covers the full interval exactly once, with distinct moduli and at least two hits per class. Add the central precover and the unused base covers. For each fixed desired error $\delta>0$, first choose $\eta$ small so the mixing error is less than $\delta/4$; next choose $\epsilon,\sigma$ sufficiently small so fractional repair and reservoir costs are less than $\delta/4$ (the repair constants may depend on the fixed $f,\eta$); then choose $\tau$ small and $\gamma$ small relative to the number of bins; finally take even $n$ sufficiently large to make all $o(1)$ terms small. The resulting heft is at most $C(f)+\delta$. All moduli are at least a positive constant times $n$. This proves Theorem 1. $\square$

#### 2. Rational continuum certificate

Let $B=480$. For each triangle $T$ in `exact480.json`, its vertices $(A_i,M_i)$ are integers in scaled coordinates and it has positive rational weight $z_T$. The triangle in $(a,d)$ space is $T/B$ and is assigned uniform mass $z_T/B$. If the absolute determinant of its two edge vectors is $D_T>0$, its density is $2Bz_T/D_T$. The verifier checks the inequalities

$$
0\le A_i\le M_i,\qquad A_i+(k-1)M_i\le B\le A_i+kM_i
$$

at all three vertices. By convexity they hold throughout the triangle and all equalities that are domain boundaries can occur only on its edges, since it is nondegenerate. Moduli have strictly positive scaled coordinates less than $B$. Each interior point therefore represents an admissible progression with precisely $k\ge2$ hits, and moduli are bounded away from zero.

The projection of a uniform triangle onto a line with projected vertex coordinates $s\le t\le u$ ($s<u$) in scaled units has density

$$
g(x)=\begin{cases}2(x-s)/((t-s)(u-s)),&s<x<t,\\2(u-x)/((u-t)(u-s)),&t<x<u,\\0,&\text{otherwise}.\end{cases}
$$

An empty interval is omitted, so repeated extreme coordinates cause no division by zero. This follows by slicing a triangle, or by comparing similar triangles and differentiating their areas. For the $j$-th point, project with vertex coordinates $A_i+jM_i$; for the modulus, use $M_i$. The density in normalized coordinates is $z_T g(Bx)$, because the total mass is $z_T/B$. Each projection is piecewise linear with knots at integers in scaled units, so its values on the left and right limits of every unit cell suffice to verify the point and modulus constraints everywhere almost surely. Adding the contributions with exact `Fraction` arithmetic, the verifier checks every point endpoint sum equals 1 and every modulus endpoint sum is between 0 and 1. All 1,177 triangle weights are positive. Thus this is a feasible continuous cover, not merely a set of feasible modulus profiles or a discretized sampling approximation.

For each triangle, its modulus coordinates take the values $m,m+1$ only. The distribution of $v=M-m$ is $2(1-v)$ if exactly one vertex is at the upper value, and $2v$ if two are. For $0\le v\le1$ the degree-six geometric expansion

$$
\frac1{m+v}\le\sum_{j=0}^6\frac{(-1)^j v^j}{m^{j+1}}
$$

is an exact pointwise upper bound (the remainder after an even degree is nonpositive). The degree-five truncation is a lower bound. The moments are $2/((j+1)(j+2))$ or $2/(j+2)$, respectively. Multiplying by $z_T$ and summing yields exact rational bounds for $C(f)$; the full numerator and denominator of the upper value are stored in the JSON file. The executed independent verification reports

```
PASS: all triangle domains and positive rational masses
PASS: exact coverage density = 1 on every cell
PASS: modulus marginal <= 1 on every cell
PASS: upper bound < 0.98627381 (exact rational comparison)
B = 480 triangles = 1177
cost lower = 0.9862738091287155795431825774544227268716379502570402880
cost upper = 0.9862738091287383777925427820853821187892145136040375909
```

Theorem 1 gives the claimed integer-cover upper bound, since $C(f)\le U$. The use of a strict $0.98627381$ threshold for all sufficiently large even lengths follows by applying the theorem with any $\delta$ smaller than $0.98627381-U$.

#### 3. Discovery and reproducibility

`triangle_ipm.py` triangulates the feasible progression domains, uses the projection formula to formulate a linear program in the triangle masses, and solves it numerically with SciPy/HiGHS. It uses a conservative chord approximation to the objective. `exact_tri.py` solves the active linear equations by rational sparse Gaussian elimination, and verifies positivity and coverage/modulus capacity. The final `verify_continuum.py` is independent of the numerical optimizer and checks domains, all exact projection constraints, and the sharper Taylor objective bound. Only `exact480.json` and the standard-library verifier are necessary to verify the numerical certificate. The mathematical rounding theorem is proved separately in Sections 1.1–1.5; running the verifier does not verify that theorem or produce a concrete integer cover. The proof uses Kahn's established theorem, not an unverified computational assumption.

Run the proof-critical certificate check with:

```
python3 verify_continuum.py
```

For optional numerical discovery (requires NumPy and SciPy):

```
python3 triangle_ipm.py 480 6 60
python3 exact_tri.py 480
```

These regenerate a candidate rational certificate (solver bases may vary). The verifier then computes the Taylor upper bound directly; the `upper_taylor6` field in the supplied exact file records the exact value from this run. A second solver run on finer meshes did not finish within its time cap. The exact lower bound, including its proof and standard-library verifier, is inherited from V5 and included as `lower_note.md`, `verify_lower_standalone.py`, and `lower_execution.log`. The earlier length-146 explicit finite certificate is included as `verify_length146.py` and was re-executed in this round.

#### 4. Limitations and meaning of the result

The new upper bound is an existence statement valid at all sufficiently large even lengths. We did not produce the explicit residues of a finite system attaining that bound, nor compute an effective threshold length from the asymptotic matching theorem and repair constants. The finite optimality proof through length 147 is inherited and does not imply a global minimum. Several attempted searches beyond that range and at finer continuous meshes were interrupted or timed out; no exclusion or optimality result follows from them. The universal lower bound remains 0.9862616 (the inherited asymptotic lower bound is slightly higher, 0.9862616433831931...). There is still a nonzero gap; whether the true infimum is attained by any finite cover is unknown. The argument and specialized rounding theorem need independent expert review. Historical priority is unconfirmed; the novel claim here is the application and exact-completion argument, not the underlying hypergraph matching theorem.

#### References

- G. Myerson, J. Poon, and J. Simpson, *Incongruent restricted disjoint covering systems*, Discrete Mathematics 309 (2009), 4428–4434, doi:10.1016/j.disc.2009.02.002.
- P. R. Emanuel, *Odd Incongruent Restricted Disjoint Covering Systems*, INTEGERS 12A (2012), A8.
- G. Myerson, MathOverflow answer https://mathoverflow.net/a/499017.
- J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8(2) (1996), 149–157, doi:10.1002/(SICI)1098-2418(199603)8:2<149::AID-RSA5>3.0.CO;2-Y.
- *The Choice Number of Random Graphs*, arXiv:2610.35003, Theorem 4.2 (statement of the bounded-rank fractional matching theorem).


## V11: lower-bound certificate

*Original source: V12 archive, `irdcs_v12/irdcs_v11/lower_note.md`. Full archived text follows; historical statements are preserved.*

### Refined exact lower bound and finite optimality for IRDCS

26 November 2026. Computational note; not peer reviewed.

#### Result

For an incongruent restricted disjoint covering system (IRDCS), each residue class covers at least two elements of [1,n], the moduli are distinct, and the interval is partitioned. Let h be the sum of reciprocal moduli and h_inf its infimum over all lengths. We establish

$$
1232827/1250000=0.9862616\le h_{\inf}\le 5470932983039931551/5543907878794269600=0.9868369212927454\ldots.
$$

The lower bound also holds for nonnegative fractional covers of coverage at least one per point and modulus capacity at most one. The upper bound is the previous length-85 cover (see `verify_cover.py`). Exhaustive integer search rules out a strictly better cover at every length at most 88. This extends the previous certified range of lengths at most 86 (and the separately excluded length 88) by filling the gap at length 87. The global optimum is not determined.

#### 1. Continuous progression inequality

Let w be even, supported on [-1,1], with linear interpolation on the nodes j/160 on [0,1]. Let p be supported on [0,1], with linear interpolation on nodes j/5120. Their nonnegative exact integer nodal arrays W and P with denominator D=10^7 are in `newcertificate.py` and embedded in `verify_standalone.py`. We retain the previous w, but refine the penalty mesh from 1280 to 5120 intervals. Put

$$
I=\tfrac12\int_{-1}^1w=1587772317/1600000000,\qquad B=\int_0^1p=312115161/51200000000,
$$

$$
C=3977152223820889/3977152000000000.
$$

The exact inequality for a lattice of spacing 2d meeting (-1,1) at least twice is

$$
d\left(\sum_{t\in s+2d\mathbb Z}w(t)-p(d)\right)\le C.
$$

For k points in [-1,1], recenter s at their midpoint and reflect to make s nonnegative. Then 1/(k+1)<=d<=1/(k-1), and 0<=s<=min(1-(k-1)d,(k+1)d-1). The points are s+(2i-k+1)d, 0<=i<k. At fixed d, the maximum occurs at one of the boundary lines or a knot-crossing line in s. On each line, split the feasible d interval at all knot crossings. The objective is quadratic on each segment and its exact maximum is obtained from endpoints and any interior stationary point. The verifier performs this rational computation for k=2,3,4,5 with the refined penalty and for k=6,...,14 with penalty zero (a stronger inequality, since p>=0). For k>=15, the midpoint-rule bound gives d sum w <= I+T_w/(8*14^2)<C, with T_w=36814/3125, the total absolute variation of the slopes. To see the bound, the midpoint error of a hinge is at most H^2/8 for cell width H=2d; only downward slope jumps can make the midpoint sum larger than the integral. The total magnitude of these jumps is T_w/2, and the factor of 1/2 in I gives the claimed T_w d^2/8. All maxima are certified exactly.

#### 2. Bound for every n

Map x in [1,n] to -1+2(x-1+u)/n for 0<u<1. Each admissible congruence gives a lattice of spacing 2m/n. Applying the progression inequality, summing over the cover and integrating u yields

$$
h\ge \frac{I-n^{-1}\sum_{m=1}^{n-1}p(m/n)}{C}.
$$

The same argument works for fractional coverage and modulus capacity, using nonnegativity of w and p. For n=1 there is no admissible progression.

##### Exact periodic correction

Set L=5120 and let A_j=P[j+1]-2P[j]+P[j-1] for 1<=j<L. For r=0,...,L-1 define the integer

$$
E_r=\sum_{j=1}^{L-1}A_j(rj\bmod L)(L-(rj\bmod L)).
$$

Then the trapezoidal sum has exact error

$$
\frac1n\sum_{m=1}^{n-1}p(m/n)-B=\frac{E_{n\bmod L}}{2DLn^2}.
$$

Proof: express p as an affine function plus hinges at its interior knots. The trapezoid error of a unit hinge at b in a mesh cell [l,u] is (b-l)(u-b)/2; it vanishes on all other cells. The slope jump at j/L is LA_j/D and the product of the distances is (nj mod L)(L-(nj mod L))/(L^2 n^2). The affine part is exact and the endpoint values p(0)=p(1)=0 make the trapezoid sum the stated sum. Add these contributions. This proves the identity, including knots on mesh boundaries.

Exact integer summation gives max E_r/(2DL)=5163162279/12800000000. Thus for n>=4096 the preceding inequality proves h>=1232827/1250000. In particular liminf as n tends to infinity is at least (I-B)/C = 0.9862616433831931... . This is not a bound of that exact limiting value for every finite n.

##### Finite lengths

For 2<=n<4096, the verifier tests the periodic formula first. If insufficient, it tests a supplied exact discrete dual certificate (if available). Otherwise it uses the repaired cell-average dual weights b_x=n integral_{(x-1)/n}^{x/n} w(2t-1) dt, with exact sum nI, and modulus penalty q_m=max(0,max_a sum_{x in S_{a,m}}b_x-Cn/m). This gives h>=(nI-sum_m q_m)/(Cn). Upward rounding q_m on the common integer scale is conservative. If p(m/n)=0 the continuous progression inequality integrated over u already implies q_m=0, so that modulus can be skipped. All other candidates are enumerated explicitly. The exact standalone and vectorized integer implementations both obtain 3459 direct lengths, 62 discrete certificates and 573 repaired lengths. Every resulting bound meets the target. No floating-point numbers are used in proof-critical comparisons.

#### 3. Exact extension through length 88

`exactprofile_previous.cpp` with the supplied exact inputs and logs certifies the prior result for n=2,...,86 and n=88. `profile2.cpp` certifies the new result for n=87. Both use exact dual reduced costs to enumerate all modulus/hit-count profiles that can have heft strictly below the length-85 cover, then perform exact-cover search. The new pruning step is as follows. In a partially assigned profile, let l_m be the smallest reduced cost of a remaining compatible row of required modulus m. Their sum L0 is a valid lower bound. Let each candidate's residual cost be r_e=c_e-l_m. Rows whose r_e exceeds remaining slack may be discarded. For each uncovered point x put v_x=min_{e contains x} floor(r_e/k_e), where k_e is the row length. Every row satisfies sum_{x in e}v_x<=r_e. Hence L0+sum_x v_x is a valid lower bound; a row whose residual r_e-sum_{x in e}v_x exceeds the remaining slack after this deduction cannot occur in a qualifying solution. All arithmetic is integer. The exact profile objective is compared using arbitrary precision integer reciprocal sums. The branch enumerates all compatible choices for the uncovered point or required modulus with the fewest options. The executed n=87 search terminated without a time limit being reached:

```
87 profiles 74667 eligible 13593 pn 3184076 nodes 7807577 result 0 timeout 0
EXHAUSTED
```

Together with the previous exhaustive logs, this gives the minimum over n<=88. No timed-out search supports a nonexistence conclusion.

#### 4. Search outcome

We tried strengthened profile enumeration, Dancing Links, two encodings in a pseudo-Boolean SAT solver, randomized conflict minimization, multi-variable ejection chains, and large-neighborhood reoptimization of feasible covers. New candidate covers were checked independently with exact rational arithmetic; none improves on the length-85 construction. Discovery programs and logs are included. Neither a global optimum nor historical priority is asserted. The lower bound is computer-assisted, not a Lean formalization or independent human peer review.

References: G. Myerson, J. Poon, J. Simpson, *Incongruent restricted disjoint covering systems*, Discrete Math. 309 (2009), 4428–4434, doi:10.1016/j.disc.2009.02.002; P. R. Emanuel, *Odd Incongruent Restricted Disjoint Covering Systems*, INTEGERS 12 (2012); G. Myerson, MathOverflow answer https://mathoverflow.net/a/499017; D. E. Knuth, *Dancing Links*, arXiv:cs/0011047.


## V13: measure LP, compactness and generalized rounding

*Original source: V13 archive, `irdcs_v13/note.md`. Full archived text follows; historical statements are preserved.*

### The asymptotic IRDCS optimum as a measure linear program

Research note, 27 November 2026. Not independently peer reviewed. This note uses the spectral repair and absorbing reservoir of the V11 manuscript, supplied alongside it in the package, and strengthens them. No assertion of the exact global infimum or finite attainment is made.

#### 1. Main theorem

Let $H_n$ be the minimum heft of an IRDCS on $\{0,\ldots,n-1\}$, or $+\infty$ when no such cover exists. For $k\ge2$ write

$$
P_k=\{(a,d):0\le a\le d,\ a+(k-1)d\le1\le a+kd\}.
$$

Every $P_k$ is compact: $1/(k+1)\le d\le1/(k-1)$. Write $L_j(a,d)=a+jd$ and $D(a,d)=d$, and let $\lambda$ denote Lebesgue measure on $[0,1]$. Consider the following linear program in nonnegative finite Borel measures $\mu_k$ on $P_k$ and a scalar $c\ge0$:

$$
\mathcal C=\min\quad c+\sum_{k\ge2}\int_{P_k}d^{-1}\,d\mu_k
$$

$$
\text{subject to}\quad c\lambda+\sum_{k\ge2}\sum_{j=0}^{k-1}(L_j)_*\mu_k=\lambda,
$$

$$
\sum_{k\ge2}D_*\mu_k\le\lambda.
$$

The notation $L_*\mu$ is the pushforward measure; equality and domination here mean equality and domination on every Borel set. The mass $c$ represents the uniform contribution of congruences whose normalized modulus tends to zero.

**Theorem.** The minimum in this program is attained, and $\lim_{n\to\infty}H_n=\mathcal C$. The limit runs over all positive integer lengths, not merely even lengths.

This is an exact characterization, not an explicit evaluation of $\mathcal C$. If the global infimum $\inf_n H_n$ is strictly less than $\mathcal C$, it is attained at a finite length: convergence excludes a fixed strict improvement for all sufficiently large $n$. Otherwise the global infimum is $\mathcal C$, possibly attained and possibly not.

The new exact segment certificate gives

$$
0.98626664\le\inf_n H_n\le\mathcal C\le U=0.986269593343820065830854074787258164536746501019488724704633\ldots.
$$

Here $U$ is the exact rational `upper` field of `exact_price1920.json`; the decimal is rounded. In particular $\mathcal C<0.986269593343821$. The gap between the inherited universal lower bound and this new upper bound is less than $0.000002953343821$. The preceding V12 certificate is supplied as `prior_v12.zip` for reproducibility.

#### 2. Strengthening the rounding lemma: small mean deficits

We use the V11 spectral lemma, its uniform auxiliary cover, and its reservoir. We first explain precisely the changes needed. In the spectral lemma, the band $M_n=\{m:n/3<m<n/2\}$ and its Gram matrix $G_n$ have the entry formula stated there. The even-$n$ spectral-gap proof extends to odd $n$: compare the first $n-1$ rows and columns of $G_n$ to $G_{n-1}$. Band membership changes for only $O(1)$ moduli and the band size changes by $O(1)$, so the absolute row sums of the difference are $O(1/n)$. The last coordinate has diagonal one and off-diagonal vector of Euclidean norm $O(n^{-1/2})$. Comparing with $G_{n-1}\oplus[1]$ in operator norm proves a uniform positive spectral gap. The deletion robustness and the off-diagonal entry bound $O(1/n)$ of the V11 lemma therefore hold for both parities.

Consider finite nonnegative measures supported on finitely many $P_k$, with $d$ bounded away from zero, total point marginal $q\le\lambda$, modulus marginal $p\le\lambda$, and missing point mass at most $\delta$. All individual point and modulus projections have densities bounded by one, since they are nonnegative summands of dominated measures. We prove that for every desired cost error $\xi>0$, there is an absolute sufficiently small $\delta_0(\xi)>0$ such that if $\delta\le\delta_0(\xi)$ then for all sufficiently large $n$ there is an IRDCS of heft at most the measure's cost plus $\xi$. In particular the exact case $\delta=0$ can be rounded, even for singular measures on the boundary of $P_k$.

##### 2.1. Smooth approximation without boundary loss

For each $k$ choose a fixed interior point $z_k\in P_k$. Such a point exists, for example choose $1/(k+1)<d<1/k$ and $1-kd<a<d$ sufficiently away from the bounds. Push $\mu_k$ forward by $z\mapsto(1-\epsilon)z+\epsilon z_k$. This moves its support a positive distance inside the polygon. Every linear point projection and the modulus projection undergo a one-dimensional affine contraction and translation. Their densities converge in $L^1$ to the original densities as $\epsilon\downarrow0$, by the continuity of translations and dilations in $L^1$. (This follows first for continuous compactly supported functions and then by density.) The individual densities are bounded by $1/(1-\epsilon)$.

Next convolve the pushed-forward measures in the plane with a nonnegative smooth probability kernel supported in a sufficiently small ball. The supports remain inside their respective polygons. Projection commutes with convolution, so the projected densities again converge in $L^1$ as the kernel width goes to zero, and retain the same individual uniform bound. With finitely many $k,j$, the total point and modulus densities $q_s,p_s$ are bounded by a constant depending only on the finite set of ranks, and approach the original marginals in $L^1$. The smooth planar densities are bounded, supported away from zero modulus, and their cost tends to the original cost by continuity of $1/d$ on this support. This approximation works even if the original measures were supported on polygon edges or curves.

Discretize the resulting smooth densities by the V11 formula

$$
y_{a,m}=n^{-1}\int_0^1 f((a+u)/n,m/n)\,du.
$$

Only full congruence classes with at least two hits are used; their ranks are bounded by a fixed $K$, and their weights are $O(1/n)$. The point degrees converge uniformly to the cell averages of $q_s$, by uniform continuity and the Riemann sum argument of V11. The modulus degrees are exactly $p_s(m/n)$; cost converges to the smoothed cost. In particular the average absolute excess of the point and modulus degrees above one is arbitrarily small, and the total average point deficit before any deletion is at most $\delta$ plus an arbitrarily small error.

Fix a small $\alpha>0$. Declare a point or modulus bad when its raw degree exceeds $1+\alpha$. The fraction of bad points and bad moduli is at most the respective average excess divided by $\alpha$; these fractions can be made arbitrarily small by choosing the smoothing error small after fixing $\alpha$. Scale raw weights by $1/(1+\alpha)$ and remove all rows incident to bad points or bad moduli. Every remaining point and modulus now has degree at most one. A removed point or modulus discards raw total row weight bounded by a constant depending only on $K$, because the initial projected degrees were uniformly bounded. Each discarded row has at most $K$ point incidences. Thus the average lost point coverage is at most a constant depending on $K$ times the fraction of bad points and moduli. This loss can be made arbitrarily small for fixed $K$. Scaling also loses at most $O(\alpha)$ of total point coverage. No extra heft is caused by deletion or scaling.

##### 2.2. Repair in mean, not in maximum norm

Mix these weights with the V11 uniform auxiliary fractional cover (all residues for each $m\in[n/10,n/2]$, weights $\theta_n/m$), in proportions $1-\eta,\eta$. Before any further deletions the modulus slack is at least $\eta(1-\theta_n)$ and every band row has baseline weight $\Omega(\eta/n)$. The auxiliary cover has cost exactly one. Reserve the central triples, absorber gadgets, and external modulus set of V11 Section 1.4, and remove all rows meeting these reserved points or using reserved moduli. Remove also all rows meeting bad points or bad moduli, including auxiliary rows. A bad point already covered by the reservoir needs no further treatment. The remaining point set is $U$; all remaining degrees are at most one.

Put $b_x=1-\sum_{R\ni x}y_R$ on $U$. Then $0\le b_x\le1$. If $\bar b=n^{-1}\sum_{x\in U}b_x$, the preceding estimates give

$$
\bar b\le \delta+O(\alpha)+o_s(1)+O_K(\rho)+o_n(1),
$$

where $\rho n$ bounds the number of reservoir deletions and the small bad sets (one may absorb their contribution into the $o_s(1)$ term). The constants in the following spectral repair are absolute, independent of $K$ and of the smoothing density. The reservoir parameters may be chosen sufficiently small for fixed $K$ to make $O_K(\rho)$ as small as desired. The bad sets may be made still smaller afterwards.

Solve $G'_Uv=b$ in the surviving band, as in V11. By the uniform spectral gap, $\|v\|_2\le C\|b\|_2\le C\sqrt{n\bar b}$. The diagonal entries of $G'_U$ are bounded below by $1/2$, and the off-diagonal entries are $O(1/n)$. Hence coordinatewise

$$
v_x=(b_x-\sum_{z\ne x}(G'_U)_{xz}v_z)/(G'_U)_{xx},\qquad
 v_x^-\le C'\sqrt{\bar b},\qquad |v_x|\le C'(1+\sqrt{\bar b}).
$$

Here $v^-:=\max(0,-v)$ and the off-diagonal sum is bounded by $O(\|v\|_2/\sqrt n)$. The crucial fact is that a large positive localized deficit does not cause a large negative correction elsewhere. Add the row corrections $\Delta y_R=s_n^{-1}\sum_{x\in R}v_x$ in the surviving band. Exact point coverage on $U$ follows by multiplication with $G'_U$. Every negative correction is at most $O(\sqrt{\bar b}/n)$ in absolute value; positivity is preserved when $\sqrt{\bar b}$ is sufficiently small relative to $\eta$. For a fixed modulus, its surviving classes are disjoint, so the sum of absolute corrections is at most $\|v\|_1/s_n=O(\sqrt{\bar b})$. Thus modulus capacity is preserved by the auxiliary slack. The sum of absolute heft changes is $O(\sqrt{\bar b})$, since the correction band has moduli $\Omega(n)$. All row weights remain $O(1/n)$.

Choose $\eta$ small relative to $\xi$, then require $\delta$ small relative to $\eta^2$ and $\xi^2$ with absolute constants. Choose $\alpha$ small and the reservoir deletion fraction small enough for fixed $K$, then the smoothing approximation and bad-set fraction sufficiently small relative to the reservoir capacity. The above errors can all be made small enough. In particular the bad-set fraction can be made less than one quarter of the minimum fraction of available absorbing gadgets for any point outside the central set. This ordering of choices is important: the finite-rank truncation deficit $\delta$ only needs to meet an absolute repair threshold; it does not have to be smaller than the reservoir capacity.

##### 2.3. Exact matching and absorption

Use the V11 weighted matching theorem with objective-budget slots. Every surviving point has fractional degree one, weighted codegrees are $O(1/n)$ (rank is fixed, row weights are $O(1/n)$), and modulus and slot capacities are at most one. It gives a disjoint matching of full congruences covering all but $o(n)$ points of $U$, with cost at most the repaired fractional cost plus an arbitrarily small error. Any bad points not precovered were removed from $U$; insert these as well as the $o(n)$ unmatched points into the V11 gadgets. The number of bad points is less than one quarter of the minimum available gadget count per point. After allowing for the two possible conflicts per previous insertion and the $o(n)$ unmatched points, an available gadget always remains. The central set was precovered, so every remaining point has the required opposite-side gadget candidates. The greedy proof of V11 therefore applies, with all external and internal moduli reserved. The additional cost is bounded by the reservoir base cost plus $O(\text{bad fraction})+o(1)$, because all these moduli are $\Omega(n)$. The construction uses no parity assumption: the gadget inserts one point at a time. This completes the strengthened rounding lemma.

#### 3. Compactness: every asymptotic integer optimum has a measure limit

Let $H=\liminf_{n\to\infty} H_n<\infty$, which is finite by V11. Choose a sequence of covers with $n\to\infty$ and heft tending to $H$. For each $k$ put mass $1/n$ at $(a/n,m/n)$ for every selected class of rank $k$, obtaining measures $\mu_{n,k}$ on $P_k$. Their masses are at most $1/k$. By weak compactness on each compact polygon and diagonal subsequence extraction, $\mu_{n,k}\rightharpoonup\mu_k$ for every fixed $k$. For any finite set of ranks, the sum of their point projections is dominated in the limit by $\lambda$, since the discrete point marginal is the normalized counting measure on the interval. The corresponding modulus sum is also dominated by $\lambda$, since the moduli are distinct and the full modulus counting measure is a Riemann sum. Monotone convergence extends both dominations to all ranks.

For fixed $k$, $1/d$ is continuous and bounded on $P_k$, so the contribution to heft converges to $\int d^{-1}d\mu_k$. Define $C_0=\sum_k\int d^{-1}d\mu_k\le H$ and $c=H-C_0\ge0$.

It remains to show that the missing point marginal is exactly $c\lambda$, rather than an arbitrary measure. For any continuous test function $\phi$ on $[0,1]$, every full progression of normalized spacing $d$ satisfies

$$
\left|d\sum_{j=0}^{k-1}\phi(a+jd)-\int_0^1\phi(t)dt\right|\le \omega_\phi(d)+2d\|\phi\|_\infty+ d\,\omega_\phi(d),
$$

where $\omega_\phi$ is a modulus of continuity. Indeed the consecutive intervals of width $d$ anchored at its points approximate the unit interval up to boundary pieces of total length at most $2d$; the integrand error in each cell is at most $\omega_\phi(d)$. Extending $\phi$ constantly outside the interval if necessary gives the displayed bound. For rank $k>K$, $d\le1/K$. Multiply the estimate by the class heft $1/m$; the left Riemann sum is then exactly its point contribution divided by $n$. Summing over ranks greater than $K$ bounds the total discrepancy by $H_n$ times a quantity tending to zero as $K\to\infty$. For fixed $K$ pass to the subsequence limit, then let $K\to\infty$. This proves

$$
\sum_{k\ge2}\sum_j(L_j)_*\mu_k+c\lambda=\lambda.
$$

Consequently $(c,\mu_k)$ is feasible for the measure program with cost exactly $H$. In particular the program's infimum is at most $H$.

#### 4. Every feasible measure can be rounded back

Take any feasible $(c,\mu_k)$ of finite cost $C$. Truncate to $k\le K$. The omitted point mass tends to zero as $K\to\infty$, since the total point measure has mass at most one. The omitted modulus mass and cost are nonnegative. Replace the uniform background $c\lambda$ with the following ordinary density of progressions on a band $0<u<v<\min(1/2,1/(K+1))$, chosen with $\log(v/u)>1$:

$$
f(a,d)=\frac{c}{d\log(v/u)}\,{\bf1}_{u<d<v,\ 0<a<d}.
$$

Assign each $(a,d)$ to its full rank. Only finitely many ranks occur because $u>0$, all are at least two, and they may be represented as measures on their closed polygons. For fixed $d$ every point belongs to exactly one residue in $[0,d)$ almost everywhere, so this band supplies point density exactly $c$ and modulus density $c/\log(v/u)\le1$. The latter inequality follows from $c\le1$. The modulus band is disjoint from all retained rank-$\le K$ supports. Its cost is exactly $c$. Thus the truncated-plus-background measures have point and modulus marginals dominated by $\lambda$, total point deficit tending to zero, and cost at most $C$.

For any $\xi>0$ first choose $K$ so the deficit is below the absolute threshold of Section 2; then apply that rounding lemma. For all sufficiently large $n$, $H_n\le C+\xi$. Taking the infimum over feasible measures and letting $\xi\downarrow0$ gives $\limsup H_n\le\mathcal C$. Together with Section 3, $\mathcal C\le\liminf H_n$, hence equality, convergence, and attainment by the subsequential measure constructed there. $\square$

#### 5. Segment certificates and computational discovery

A uniform measure of mass $z/B$ on the segment from $(A,M)/B$ to $(a,m)/B$ projects, under $L_j$, to uniform density $z/|a+jm-A-jM|$ on the interval between the two scaled projected endpoints. It projects under $D$ to uniform density $z/(m-M)$ on $[M/B,m/B]$. This requires nonzero projection slopes, which the certificate checks. For each orbit under reflection $a\mapsto1-a-(k-1)d$, the file stores total orbit weight $z$ and splits it equally between the segment and its reflection. A segment's interior may lie on a polygon boundary in the general theorem, although our candidate generator restricts to strictly interior segments except endpoints. The verifier checks exact coverage and modulus capacity on every unit grid cell; all projection densities are constant there. Its upper cost bound for $h=m-M$ is

$$
z\int_0^1\frac{dt}{M+ht}\le z\sum_{j=0}^6\frac{(-1)^j h^j}{(j+1)M^{j+1}},
$$

by the exact alternating geometric expansion with even truncation. For triangles, the corresponding V11 formula is used. Thus the rational certificate is rigorous without any dependence on the floating LP solver. The strengthened rounding theorem supplies its integer interpretation.

The new optimizer uses interval prefix sums to price candidate segments without materializing the full candidate matrix. A segment's reduced cost is the reciprocal-cost approximation minus the average dual weight over each of its point projection intervals and its modulus interval. Each average is a difference of two prefix sums divided by interval length. Scanning 16,693,470 canonical segments at resolution 1920 took about 0.26--0.31 seconds per pricing pass after JIT compilation in the recorded run. Warm-started column generation adds only selected negative reduced-cost segments, reusing the simplex basis.

The final certificate contains 1,616 positive rational segment-orbit weights at resolution $B=1920$ (each orbit is split equally between the segment and its reflection). The GMP reconstruction solved a rank-1,616 rational system without free variables. Its largest individual weight denominator has 1,687 decimal digits. The independent interval-difference verifier reports:

```
PASS independent interval-difference verifier; all 1920 cells and 1616 segment orbits
Exact rational upper value in decimal: 0.986269593343820065830854074787258164536746501019488724704633
PASS strict improvement over previous upper bound
```

Numerical solvers are discovery tools only. Exact reconstruction uses sparse rational elimination, with successive differences of point and active capacity rows and Markowitz pivot selection in GMP. The independent Python verifier checks the resulting certificate with `Fraction` arithmetic.

#### References and inherited dependencies

- V11, *Asymptotic rounding of restricted disjoint covering systems*, especially the Gram spectral gap, uniform auxiliary fractional cover, reservoir construction and weighted objective-budget matching argument. A copy is supplied as `prior_rounding.md`.
- J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8 (1996), 149–157, Theorem 1.5 (bounded-rank weighted matching).
- G. Myerson, J. Poon, J. Simpson, *Incongruent restricted disjoint covering systems*, Discrete Mathematics 309 (2009), 4428–4434.
- P. R. Emanuel, *Odd Incongruent Restricted Disjoint Covering Systems*, INTEGERS 12A (2012), A8.

The theorem depends on the inherited matching and reservoir arguments and is a mathematical proof rather than a mechanically checked proof. Independent expert review remains necessary. The lower bound from V12 remains valid; exact numerical equality of the measure optimum and that lower bound has not been established.


## V14: strong duality and quantitative repair

*Original source: V14 archive, `irdcs_v14/note.md`. Full archived text follows; historical statements are preserved.*

### Strong duality, quantitative repair, and sub-millionth bounds for IRDCS

Research note, 27 November 2026. Not independently peer reviewed. This note uses the measure-limit/rounding theorem of V13, and gives a new strong-duality theorem, a new quantitative continuum repair theorem, and new exact numerical certificates. The numerical upper bound is nonconstructive for integer covers, relying on the inherited rounding theorem. No exact global optimum or finite attainment is asserted.

#### 1. Result

Let $H_n$ be the minimum heft of an IRDCS of length $n$, with $H_n=+\infty$ when no such system exists; let $H_* = \inf_n H_n$. The exact checks in this package prove

$$
0.98626852\le H_*\le H_\infty\le 0.986269482054227,
$$

where $H_\infty=\lim_{n\to\infty}H_n$ by V13. The upper endpoint is rounded upwards. The exact rational repaired upper certificate has decimal expansion

$$
0.986269482054226325742217825473828812881030062\ldots.
$$

The global gap is less than $9.621\times10^{-7}$. The asymptotic dual certificate alone gives a lower bound $0.9862685299095288\ldots$ for $H_\infty$. The universal lower bound is the rational number $24656713/25000000$.

The new theoretical results are (i) strong duality for the infinite-dimensional measure LP, with a dense family of exactly verifiable rational piecewise-linear dual certificates, and consequently computability of the global infimum to arbitrary prescribed accuracy; (ii) an explicit error-correction theorem for continuous primal certificates: a uniform marginal error $\delta$ can be repaired at cost at most $67000\delta$. In particular, exact feasibility of a huge rational linear system is no longer necessary for a rigorous asymptotic upper certificate.

#### 2. Strong duality of the limiting measure problem

Use the V13 notation. Let $\lambda$ be Lebesgue measure on $[0,1]$, and

$$
P_k=\{(a,d):0\le a\le d,\ a+(k-1)d\le1\le a+kd\},\qquad k\ge2.
$$

Write $L_j(a,d)=a+jd$ and $D(a,d)=d$. The primal program is

$$
\mathcal C=\min\left(c+\sum_{k\ge2}\int d^{-1}\,d\mu_k\right)
$$

subject to nonnegative finite Borel measures $\mu_k$ on $P_k$, $c\ge0$, and

$$
c\lambda+\sum_{k\ge2}\sum_{j=0}^{k-1}(L_j)_*\mu_k=\lambda,\qquad \sum_{k\ge2}D_*\mu_k\le\lambda.
$$

All sums of measures are in the usual sense of nonnegative measures. V13 proves $\mathcal C=H_\infty$ and attainment of the primal minimum.

**Theorem 1 (strong duality).** The value $\mathcal C$ equals the supremum of

$$
V(w,p)=\int_0^1 w(t)\,dt-\int_0^1 p(d)\,dd
$$

over continuous real functions $w,p$ on $[0,1]$ satisfying

**Equation (1).**

$$
p\ge0,\qquad \int_0^1 w\le1,\qquad \sum_{j=0}^{k-1}w(a+jd)-p(d)\le1/d\quad ((a,d)\in P_k,\ k\ge2).
$$

The supremum is unchanged if $w,p$ are required to be rational piecewise-linear functions. We do not assert dual attainment.

*Proof.* Weak duality follows by integrating (1), adding $c\int w\le c$, using the point equality and modulus domination. To establish the reverse inequality, consider the space $\mathcal M([0,1])\times\mathcal M([0,1])\times\mathbb R$ with weak-star topologies on the spaces of finite signed Borel measures. Define the convex cone $\mathcal K$ of triples $(q,r,t)$ for which there are $c\ge0$, $\mu_k\ge0$ as above with finite cost, and

$$
q=c\lambda+\sum_{k,j}(L_j)_*\mu_k,\quad r\ge\sum_k D_*\mu_k,\quad t\ge c+\sum_k\int d^{-1}\,d\mu_k.
$$

In particular $q,r$ are nonnegative. We show that the cone is closed. Suppose $(q_i,r_i,t_i)$ converges to $(q,r,t)$. On a bounded neighborhood of such a limit, positivity and convergence against the constant function $1$ bound the masses of $q_i,r_i$ and the costs. Weak-star convergence on bounded measure sets over a compact metric space is metrizable, so sequential closure suffices on these neighborhoods (equivalently apply the following argument to a sequence from the bounded set approximating a point of its closure). For each $k$, $P_k$ is compact and its $d$ is bounded below; extract a diagonal subsequence along which $\mu_{i,k}\rightharpoonup\mu_k$ for every $k$, and along which the costs $s_i=c_i+\sum_k\int d^{-1}d\mu_{i,k}$ converge to $s\le t$. For each fixed finite set of ranks the costs and marginals converge. Write $c=s-\sum_k\int d^{-1}d\mu_k\ge0$. Every finite-rank modulus sum is dominated by $r$; passage to the increasing limit proves the desired modulus inequality.

The point marginal follows from an elementary Riemann-sum bound. For continuous $\phi$, let $\omega_\phi$ be its modulus of continuity (extend it constantly off $[0,1]$). For $(a,d)\in P_k$,

$$
\left|d\sum_{j=0}^{k-1}\phi(a+jd)-\int_0^1\phi\right|\le 2\omega_\phi(d)+2d\|\phi\|_\infty.
$$

Indeed $[a,a+kd]$ approximates $[0,1]$ up to boundary pieces of total length at most $2d$; the integrals over its successive cells differ from the left-endpoint rule by at most $kd\,\omega_\phi(d)\le2\omega_\phi(d)$. For ranks greater than $K$, $d\le1/K$; multiply the estimate by the cost density $1/d$, integrate over $\mu_{i,k}$ and sum. Its total error is bounded by the uniform cost bound times a quantity tending to zero with $K$. Pass to the subsequence limit for ranks at most $K$, then let $K\to\infty$. This proves $q=c\lambda+\sum_{k,j}(L_j)_*\mu_k$ and hence closedness. More explicitly, to reduce a general weak-star closure question to sequences, any candidate limit with finite masses and finite $t$ has a neighborhood on which the positive masses and $t$ of cone elements are bounded; that subset lies in a metrizable bounded ball. A converging sequence from it suffices.

For $\beta<\mathcal C$, $(\lambda,\lambda,\beta)$ is outside $\mathcal K$. The geometric Hahn–Banach separation theorem for a closed convex cone and an exterior point yields a continuous linear functional nonnegative on $\mathcal K$ and strictly negative on this point. It has the form

$$
L(q,r,t)=\alpha t-\int w\,dq+\int p\,dr
$$

with $w,p$ continuous. The cost and modulus slack directions give $\alpha\ge0$ and $p\ge0$. If $\alpha=0$, the cone point $(\lambda,\lambda,1)$ (take $c=1$, all $\mu_k=0$) would have the same negative value as the exterior point. Thus $\alpha>0$, and rescale to $\alpha=1$. Testing a unit mass at any progression parameter in $P_k$ gives the last inequality in (1); testing the uniform-background generator gives $\int w\le1$. Finally $L(\lambda,\lambda,\beta)<0$ gives $V(w,p)>\beta$. This proves strong duality.

For the rational restriction, scale an arbitrary feasible pair by $1-\epsilon$, with $0<\epsilon<1$. Then $\int w\le1-\epsilon$ and $d(\sum_jw-p)\le1-\epsilon$. Uniformly approximate the scaled functions by rational piecewise-linear functions with error at most $\epsilon/6$, keeping $p\ge0$. Since $d(k+1)\le(k+1)/(k-1)\le3$, all progression inequalities retain positive slack; the integral bound does too. As $\epsilon\downarrow0$ and the approximation errors tend to zero, the objectives approach the original value. $\square$

##### 2.1. A terminating algorithm for any requested precision

**Corollary 2.** Assuming the V13 rounding theorem, $H_*$ is a computable real: for every positive rational $\eta$ there is an algorithm which halts with rational bounds $L\le H_*\le U$ and $U-L<\eta$.

*Proof.* Enumerate all rational piecewise-linear pairs as in Theorem 1 having strict integral bound $I=\int w<1$. Each pair can be verified over all ranks in finite time. In fact for a Lipschitz $w$ with constant $A$ and $M=\|w\|_\infty$, the cell argument above, using the left-endpoint error $A d^2/2$ per cell, gives

$$
d\sum_jw(a+jd)\le I+(A+2M)d.
$$

Thus sufficiently large ranks automatically satisfy (1). For each remaining finite rank partition the rational progression polygon by the knot lines of the point weight and penalty. On each cell $\sum w-p$ is affine in $a,d$. For a fixed $d$ its maximum occurs on an endpoint in $a$; along the resulting affine edges, $d(\sum w-p)$ is quadratic in $d$. Test endpoints and an interior stationary point if present. All operations are rational. This verifies (1) exactly, including boundary values. The background integral bound and nonnegative penalty are also rational tests.

For any such verified pair, integration over the offset $u\in(0,1)$ in $t_x=(x-1+u)/n$ gives for every IRDCS of length $n$

**Equation (2).**

$$
h\ge I-\frac1n\sum_{m=1}^{n-1}p(m/n)\ge V(w,p)-\frac{A_p}{2n},
$$

where $A_p$ is a Lipschitz constant of $p$. The first step uses exact point partition and distinct moduli; signed point weights are permitted. The second follows from the right-endpoint Riemann error bound, and nonnegativity of the omitted $p(1)$. For a rational $\beta<V(w,p)$, choose an explicit integer cutoff so that the last bound is at least $\beta$ above the cutoff. Exhaustively enumerate covers for each smaller length and verify their rational hefts are at least $\beta$. This is a finite test for a global lower bound. If $\beta<H_*$, then $\beta<\mathcal C$ by V13; Theorem 1 provides a rational certificate with $V>\beta$, and all the finite tests succeed. Thus every rational strictly below $H_*$ is eventually certified by dovetailing these procedures. Independently enumerate finite IRDCS and record the rational hefts as upper bounds. By the definition of infimum every rational strictly above $H_*$ is eventually exceeded downwards by an upper bound. Dovetail both enumerations until a pair has width less than $\eta$. $\square$

This is not a practical complexity bound, an explicit closed form, or a decision procedure for exact finite attainment. It establishes a mathematically convergent, terminating certification procedure for arbitrary precision, rather than relying on informal convergence of numerical meshes.

#### 3. Quantitative continuum repair

**Theorem 3.** Suppose a nonnegative finite measure on the admissible progression polygons, supported on finitely many ranks and away from zero modulus, has point and modulus marginal densities $q,p$ and cost $C$. Suppose

$$
\|q-1\|_\infty\le\delta,\qquad p\le1+\delta,\qquad 0\le\delta<1/64000.
$$

Then there is a feasible measure for the V13 program with cost at most $C+67000\delta$. In particular the V13 rounding theorem gives the same upper bound on $H_\infty$. For $\delta=0$ nothing needs repairing.

##### 3.1. An explicit spectral bound

In the band $1/3<d<1/2$ every full progression has two or three points. Define the operator on real $L^2[0,1]$

$$
Gf(x)=6\int_{1/3}^{1/2}\sum_{j\in\mathbb Z:\ 0\le x+jd\le1}f(x+jd)\,dd.
$$

A change of variable gives $G=I+K$, with symmetric kernel

$$
K(x,y)=6\mathbf1_{1/3<|x-y|<1/2}+3\mathbf1_{2/3<|x-y|<1}.
$$

We establish $G\succeq 1/1000\,I$ by a finite exact calculation plus a norm estimate. Let $P$ be the orthogonal projection onto functions constant on each of $B=480$ equal cells. In the normalized cell-indicator basis, the compression $PGP$ is the matrix $A=I+M/(2B)$, where for $r=|i-j|$,

$$
M_{ij}=12\mathbf1_{B/3<r<B/2}+6\mathbf1_{2B/3<r<B}+6\mathbf1_{r\in\{B/3,B/2\}}+3\mathbf1_{r=2B/3}.
$$

The factors of one half at threshold cells follow by measuring the two triangles on either side of the distance threshold. In particular these entries are exact, not midpoint approximations. The supplied integer lower-triangular matrix $C_0$ defines a rational factor $L=C_0/10^7$. The independent standard-library verifier computes every entry of $A-I/400-LL^{\mathsf T}$ and the largest absolute row sum exactly; the latter equals

$$
804066647/50000000000000<1/10000.
$$

For symmetric matrices the operator norm is at most the maximum absolute row sum. Consequently $A\succeq (1/400-1/10000)I=(3/1250)I$.

For fixed $x$, the kernel as a function of $y$ has total jumps at most $30$ (four jumps of size six and two of size three; thresholds at distance one have no interior effect). Subtracting its cell average in $y$ has integrated absolute error at most $15/B$, because a single step in a cell contributes at most half its jump times the cell length. For fixed $y$, integrating the same difference in $x$ is bounded by the average over $z$ in the cell of $y$ of $30|y-z|$, again at most $15/B$. The latter translation estimate follows by moving each threshold by at most $|y-z|$. Schur's test therefore gives $\|K(I-P)\|_{2\to2}\le e=15/B=1/32$. For $u=Pf,v=(I-P)f$,

$$
\langle f,Gf\rangle\ge a\|u\|_2^2+(1-e)\|v\|_2^2-2e\|u\|_2\|v\|_2,\quad a=3/1250.
$$

Both diagonal entries of the matrix after subtracting $g=1/1000$ are positive, and $(a-g)(1-e-g)>e^2$, checked exactly by the verifier. Hence $G\succeq gI$. As a bounded self-adjoint operator it is invertible: the lower bound implies closed range, and its orthogonal complement equals the zero kernel. The inverse norm is at most $1000$.

##### 3.2. Repairing both margins

Let $f_0(a,d)=b(d)$ on all residues $0<a<d$ for $d\in[1/10,1/2]$, where

$$
b(d)=\begin{cases}4&1/10<d<1/5,\\5/2&1/5<d<3/10,\\7/4&3/10<d<1/2.\end{cases}
$$

All these progressions have at least two points; the point marginal is identically $\int b=1$, the modulus marginal $db(d)$ is at most $7/8$, and the cost is $1$. Set $\eta=64000\delta<1$ and mix the input measure with this auxiliary density in proportions $1-\eta,\eta$. The residual point deficit $r=1-[(1-\eta)q+\eta]$ satisfies $\|r\|_\infty\le\delta$. Solve $Gv=r$; then $\|v\|_2\le1000\delta$. Since $G=I+K$ and $|K(x,y)|\le6$ almost everywhere, a representative satisfies

$$
\|v\|_\infty\le\delta+6\|v\|_1\le6001\delta.
$$

On the band $1/3<d<1/2$, add the signed planar density

$$
\Delta f(a,d)=6\sum_{j:\ 0\le a+jd\le1}v(a+jd),\qquad 0<a<d,
$$

with $j$ nonnegative in this representation. Its point marginal is exactly $Gv=r$. The absolute magnitude is at most $18\cdot6001\delta=108018\delta$, because each progression has at most three points. The auxiliary density on this band is $7\eta/4=112000\delta$; hence the total measure stays nonnegative, even when the input measure is singular. For any fixed $d$ in the band, the residue decomposition partitions the interval almost everywhere, so

$$
\int_0^d|\Delta f(a,d)|\,da\le6\int_0^1|v(x)|dx\le6000\delta.
$$

The mixed modulus marginal is at most $1+\delta-\eta/8=1-7999\delta$. The added modulus density cannot violate the capacity, and outside the band there is no correction. The cost increase due to mixing is at most $\eta$, since $C\ge0$, and the absolute cost of the signed correction is at most

$$
6000\delta\int_{1/3}^{1/2}d^{-1}dd\le3000\delta,
$$

using $d^{-1}\le3$ on an interval of length $1/6$. The repaired measure has point marginal one, modulus marginal at most one, and cost at most $C+67000\delta$. This proves Theorem 3. $\square$

The new certificate is valid for measures with segment support: the added density is absolutely continuous and bounded, and the repaired measure is feasible for the general measure program of V13. The proof does not require the numerical LP solver to be exact.

#### 4. Executed upper certificate at resolution 3840

The file `repaired3840.json` contains 3105 positive segment-orbit weights represented by short terminating decimals, interpreted as exact rationals. A segment $(k,A,M,a,m)$ on the scaled grid $B=3840$ has mass $z/B$, split equally between itself and its reflection. The point projection density for each projected interval of integer length $l$ is $z/(2l)$; the modulus density is $z/(m-M)$ on its modulus interval. The domain, coverage, capacity, and cost checks are independent of floating-point optimization. The verifier computes every projected-cell density with exact `Fraction` arithmetic and uses the geometric-series upper bound

$$
z\int_0^1\frac{dt}{M+(m-M)t}\le z\sum_{j=0}^6\frac{(-1)^j(m-M)^j}{(j+1)M^{j+1}}.
$$

The cost residual $\delta$ is the maximum of the point absolute error and the positive modulus excess, calculated exactly. The executed verification gave

```
residual 4.895E-19
uncorrected cost upper 0.986269482054193529242217825473828812881030062
repaired upper 0.986269482054226325742217825473828812881030062
PASS exact domain, residual and cost check 3105 segments 3840 cells
```

The repair penalty is only $3.27965\times10^{-14}$. Previously the exact basic solution at resolution 1920 required rational Gaussian elimination with individual denominators of about 1700 digits. Now high-precision iterative refinement plus a rational residual certificate avoids that large exact solve. No numerical feasibility claim is relied on. A separate exact rational solution of the improved resolution-1920 system also passed and has cost below $0.986269502420617$ (`verify_upper.log`).

#### 5. Executed universal lower certificate

The file `dualcandidate3.json` stores the point potential at a uniform half-interval mesh of 2560 subintervals. The file `certified_dualcandidate3.json` additionally stores its exactly certified rational piecewise-linear nonnegative penalty, integral, and positive slope variation. Use the even potential $w$ on $[-1,1]$ with these nodal values (equivalently $w(2t-1)$ on $[0,1]$). The proof of the V12 arrangement certificate applies, with all breakpoint events for ranks 2–5 included at fractions $i/(Jh)$, $1\le h\le10$, plus the uniform refinement nodes $i/61440$. At a fixed spacing $d$, the maximum over midpoint $s$ occurs at a domain edge or a knot of a point projection. On intervals between arrangement events all relevant affine lines have affine weight sum. Therefore an exact nodal maximum plus the reciprocal chord correction $(r-l)^2/(4l^2r)$ proves the entire inequality, not just its sampled nodes. See the inherited V12 note for the full derivation.

For ranks 6–15, `high_rank_fine.py` constructs a rational piecewise-linear majorant of the new weight on the half-resolution mesh, by raising each endpoint of a coarse cell by at least the maximum fine-mesh excess over its chord. It evaluates exact maxima of this majorant at all arrangement events and the extra reciprocal correction nodes. All ten ranks have strictly positive slack. For ranks $k\ge16$, use the old V5 point weight $w_0$ and an exact uniform perturbation bound $w\le w_0+\epsilon$. The old midpoint-quadrature estimate is $d\sum w_0\le I_0+T_0d^2/8$, with total derivative variation $T_0$; using $d\le1/15$, the program verifies $I_0+T_0/(8\cdot15^2)+(16/15)\epsilon\le1$. This proves every unpenalized high-rank constraint. The scripts use integer arrays solely for accelerated exact operations on bounded integers and Python Fractions for rational comparisons; the floating approximation in finite interpolation is only an index hint verified by exact cross multiplication. The node maxima have integer numerator bounded by $k\max(W)\max(b)$, where $b$ is a node denominator; the supplied values fit signed 64-bit arithmetic.

The exact nodal calculation gave asymptotic dual value $V=0.9862685299095288\ldots$ and total positive slope variation $T_+=19.021542656$. As in V12, the one-sided trapezoidal rule bound is $H_n\ge V-T_+/(8n^2)$. The exact analytical cutoff for the target $0.98626852$ is 15490. Below that cutoff, `finite.py` checks the sampled penalty, then stored exact discrete dual certificates, then down-rounded exact cell-average point weights with recomputed exact modulus penalties. Unlike the prior version, the last stage rounds the cell weights down to scale $10^{12}$ before vectorized sums, which keeps arithmetic bounded even at the finer mesh. Down-rounding cannot invalidate a nonnegative point weight dual certificate when the penalty is recomputed (and if a continuum penalty was zero, no positive penalty can be needed). New discrete dual certificates were generated and exactly checked for lengths 355, 400, 441, 459, 500, 545, 555. The final execution gave

```
analytical cutoff 15490 target 24656713/25000000
RESULT [14023, 74, 1391, 0] fails [] worst repaired 0.9862685332833218
PASS universal lower bound 24656713/25000000
```

Thus all 15488 lengths 2 through 15489 are certified. Length 1 is impossible. Every larger length follows analytically. The lower proof is unconditional with respect to the asymptotic rounding theorem.

##### New dual optimization method

A point potential with $J+1$ nodal values determines the necessary modulus penalty as the positive part of the maximum point weight sum minus $1/d$. This is convex in the weight coefficients. Instead of retaining every individual modulus/placement epigraph constraint, `aggregate_dual.py` groups neighboring quadrature nodes and generates an aggregate supporting hyperplane for each block: sum the active maximizing affine terms at its nodes. These cuts are valid for the numerical quadrature functional; they are discovery tools, not the proof. A second improvement (`coarse_dual.py`, `coarse2_dual.py`, `coarse3_dual.py`) parameterizes corrections to the prior certified potential by a piecewise-linear basis, retaining finer controls near the narrow transition regions of the potential. This prevents oscillatory updates and allows an efficient warm-started LP. The final numerical candidate is then independently replaced by the exact rational progression and finite-length checks above. The solver's objective or termination status plays no role in the claimed lower bound.

#### 6. Limitations and references

This work does not establish exact equality of the bounds, a closed-form expression, or finite attainment. The new strong duality theorem is an exact characterization, and the computability corollary gives termination for prescribed precision, not a practical guarantee of fast convergence. The new spectral gap and residual checks are exact finite computations, but the analytic theorems are not machine-formalized or independently peer reviewed. The upper bound and the identification of the asymptotic measure optimum with actual integer covers use the inherited V13/V11 mathematical rounding arguments. No explicit finite cover attaining the new asymptotic upper bound has been constructed; the length-146 finite certificate remains the best explicit integer certificate in this investigation. Larger column-generation searches reached their time limits. Historical priority remains unconfirmed.

- V13, *The asymptotic IRDCS optimum as a measure linear program*, with V11 rounding theorem and V12 exact lower certificate, included in the prior release.
- J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8 (1996), 149–157.
- G. Myerson, J. Poon, J. Simpson, *Incongruent restricted disjoint covering systems*, Discrete Mathematics 309 (2009), 4428–4434.
- P. R. Emanuel, *Odd Incongruent Restricted Disjoint Covering Systems*, INTEGERS 12A (2012), A8.
- Standard Hahn–Banach separation and Schur's integral-operator norm test.


## V17 candidate as inherited by V18: algebraic root and contact problem

*Original source: V18 archive, `prior_candidate.md`. Full archived text follows; historical statements are preserved.*

### An isolated algebraic candidate for the IRDCS infimum

#### Status

The universal lower bound is 0.98626919. The asymptotic lower bound is 0.98626919248130. Both follow from an explicit rational piecewise-quadratic weight and exact envelope and finite checks. The inherited upper bound 0.986269472693013 is conditional on the V11–V14 rounding and repair theorems. A separate verified finite construction of length 146 gives the unconditional upper bound 0.9865161837964590668... . The candidate below is exactly specified but has not been proved to be feasible or optimal.

#### 1. Algebraic candidate

Write the four saturated modulus bands as [a,b], [c,d], [e,f], [g,h], for ranks 2,3,4,5 respectively. Rank is the number of interval points in a full congruence. Split the rank-2 band at u and v. Define the folded point coordinate t=|2x-1| and six internal zone boundaries

$$
r=d-c+h-g,\qquad l=r+b-v
$$

$$
i=l+2(f-e),\qquad j=i+v-u
$$

$$
o=j+2(u-a)+2(h-g),\qquad z=1-b+v
$$

Let X=(a,b,c,d,e,f,g,h,u,v). The six necessary constraints E(X)=0 of the proposed seven-zone model are

$$
E_1=2(b-a)+3(d-c)+4(f-e)+5(h-g)-1
$$

$$
E_2=2v-r-z
$$

$$
E_3=\frac{i^2-l^2}{2}-(f^2-e^2)
$$

$$
E_4=\frac{o^2-j^2}{2}-(u^2-a^2)-2(h^2-g^2)
$$

$$
\begin{aligned}
E_5={}&\frac{z^2-o^2}{2}-\frac{3v^2-3u^2}{2}+(j+u)(v-u)\\
&-2(d^2-c^2)-3(f^2-e^2)-4(h^2-g^2)
\end{aligned}
$$

$$
\begin{aligned}
E_6={}&\frac{z^3-o^3-i^3+l^3-2r^3}{3}\\
&-\frac{8(d^3-c^3)+16(f^3-e^3)+32(h^3-g^3)}{3}\\
&-\frac{(3v-j-u)^3-(2u-j)^3}{9}
\end{aligned}
$$

Set F(X)=log(b/a)+log(d/c)+log(f/e)+log(h/g). The stationary system consists of E=0 and grad F=J_E^T lambda. Clear denominators in each of the first eight gradient equations by multiplying by the corresponding positive endpoint. This is a system of 16 polynomials over the rationals in X and six multipliers. `root.json` specifies the rational center of a box of radius 10^-40 in every coordinate. `certify_root.py` proves there is a unique root in this box. The proof uses a rational approximation M of the inverse Jacobian at the center X0 (including multipliers). It verifies ||I-M J_G||_infinity < 2.264e-34 throughout the box and ||M G(X0)||_infinity < 3.04e-70. Hence Z -> Z-MG(Z) maps the closed box strictly into itself and is a contraction. M is nonsingular since M J_G(X0) is within norm 1 of the identity. Its fixed point is exactly a root. All inequalities are evaluated with Fraction intervals; numerical inverse computation only proposes M. The isolated root has algebraic coordinates (a singleton semialgebraic set defined over Q consists of real algebraic numbers).

Define H_* to be F at this isolated root. Exact logarithm intervals computed by the atanh series give

$$
0.98626919248130224684213058411849<H_*
$$

$$
H_*<0.98626919248130224684213058411850
$$

It is a transcendental number: exp(H_*) is positive algebraic and different from 1. If this candidate is proved to be the global infimum, finite attainment will be impossible because finite heft is rational. No such optimality theorem is claimed here.

#### 2. Exact remaining feasibility problem

Use centered coordinates [-1,1] and let s>=0 be the absolute midpoint of a progression of spacing 2d. Reflection of each progression is given equal weight, so folded point density must be one on [0,1]. For rank 2, the folded endpoints are d-s,d+s; for rank 3 they are s,2d-s,2d+s; rank 4 has d-s,d+s,3d-s,3d+s; rank 5 has s,2d-s,2d+s,4d-s,4d+s. All use the full-progression inequalities 0<=s<=min(1-(k-1)d,(k+1)d-1), together with the zone restrictions below.

The proposed high rank-2 branch d in [v,b] has folded endpoints d+r-v and d+z-v. This assignment is forced if the two endpoint marginals fill [r,l] and [z,1]. Indeed the three shifted variables X,Y,D each have uniform marginal on [0,b-v] and X+Y=2D (by E2). Therefore E[(X-Y)^2]=2E[X^2+Y^2]-4E[D^2]=0. The proposed middle rank-2 branch d in [u,v] has endpoints j+u-d and 3d-j-u, as supplied by the stationary maximum of the quadratic weight on those zones. Its inner projection fills [i,j] and its outer projection has density 1/3 on [2u-j,3v-j-u].

Write mu2, mu3, mu4, mu5 for the remaining nonnegative joint measures in (d,s) with d-marginals Lebesgue on [a,u],[c,d_endpoint],[e,f],[g,h], respectively. For clarity d_endpoint means the right endpoint of the rank-3 band, not the integration variable. Their required point-marginal equations are

- (s)_*mu3 + (s)_*mu5 = Lebesgue restricted to [0,r].
- (d-s)_*mu4 + (d+s)_*mu4 = Lebesgue restricted to [l,i].
- sum of (d±s)_*mu2 and (2d±s)_*mu5 = Lebesgue restricted to [j,o].
- sum of (2d±s)_*mu3, (3d±s)_*mu4 and (4d±s)_*mu5 = Lebesgue restricted to [o,z], minus (1/3) Lebesgue restricted to [2u-j,3v-j-u].

Here the notation L_*mu means the pushforward of mu by L; ± means sum over both signs. The zone restrictions require each displayed image to lie within its designated zone almost everywhere, and full-progression inequalities must also hold. These four equalities and fixed modulus marginals would realize the candidate exactly; all other point zones are filled by the two deterministic rank-2 branches. E1–E6 are obtained by integrating masses, first moments, and the difference of second moments of these equations. In E6 the unknown s^2 contributions cancel because rank 4 contributes equally to inner and outer moments and rank 3/5 contribute equally after subtracting twice the central moment. These moment identities are necessary, not sufficient for the existence of the four joint measures. No exact solution to this measure feasibility system has been obtained.

#### 3. Independently rational dual certificate

`exact_analytic.json` gives the rational knots and coefficients of a continuous even piecewise quadratic w on [-1,1]. Let I=integral_0^1 w. Let Q(d) be the piecewise quadratic envelope on the six active pieces stored in that file. Set p0(d)=Q(d)-1/d on these pieces, and zero otherwise. The verifier proves that p0+eps (with eps=10^-16) dominates the necessary excess sum w-1/d for ranks 2..40, and p0>=-eps. Consequently a nonnegative penalty p=max(0,p0)+eps is valid, and its integral is at most integral p0+2eps. For larger ranks use the midpoint quadrature estimate from the total variation of w', with endpoint correction. The verifier reports a normalized bound below 0.994306<1 for all k>=41, and I<1. The certificate is therefore valid also for the uniform background term of the continuum problem.

For fixed rank k, partition the (d,s) region by all knot-crossing lines s=±t_j-(2i-k+1)d and its boundary lines. Along each vertical slice of a cell the sum is quadratic in s, so its maximum is at an endpoint or the stationary point (when the quadratic coefficient is negative). Their values are quadratic polynomials in d. Each is compared exactly to the chosen envelope, or to 1/d off the active bands after multiplication by d. Cubic signs are checked with rational Bernstein bounds and subdivision. All 10,201 candidate pieces pass. Integration of the rational quadratics and the rational lower logarithm series proves

$$
I-\int p_0-2\varepsilon>0.98626919248130
$$

For any integer cover, scale points by t_x=-1+2(x-1+u_shift)/n and integrate the shift from 0 to 1. Distinct moduli give h >= I -(1/n) sum_{m=1}^{n-1}p(m/n). A continuous endpoint-corrected version of p0 has derivative variation at most 35.483632; the trapezoidal rule error is at most TV/(8n^2). The correction is bounded by 2eps. This proves h>=0.98626919 for n>=42281, as checked by exact rational arithmetic. The same dual inequalities imply the continuum lower bound directly.

#### 4. All smaller lengths checked

For n=2,...,42280, `finite_analytic.py` applies the explicit rational penalty with upward fixed-point rounding and the cell-average weights with downward rounding. It uses exact integer reductions with int64 overflow bounds. The direct envelope excludes 39,345 lengths, inherited discrete rational certificates exclude 100, and recomputed discrete residue maxima exclude another 2,633. The remaining 201 lengths proceed to the next stage. `cardinality.py` uses exact integer dynamic programming over each distinct modulus and its two possible ranks, subject to the total point count n. Only 48 lengths survive. `profilecheck.py` enumerates all rank profiles within the exact cost budget, discarding those violating the positional bound sum floor(k^2/4)m <= Q(n-Q) (Q=sum floor(k/2)), those whose rational heft is already at least the threshold, or those whose maximal point weight is below the required total. Every surviving profile is eliminated. The final failure list is empty. n=1 admits no class with two points. Thus the bound holds universally, without using any continuum rounding theorem.

The upper certificate from V15 was replayed exactly. Its integer interpretation remains conditional on the inherited rounding and repair proofs. The new restricted 7680-resolution search reached its solver time limit without an improved feasible certificate. This is not a failure of the candidate, but it does not establish its feasibility either. Independent mathematical review of all new theorems remains advisable.


## V18: exact positive primal feasibility

*Original source: V18 archive, `note.md`. Full archived text follows; historical statements are preserved.*

### V18: Positive feasibility of the algebraic four-band profile

#### Scope and status

Let H* be the logarithmic candidate defined by the isolated stationary root in `prior_candidate.md`. The root is rigorously isolated by `certify_root.py` in a rational box of radius 10^-40. This note proves exact positive primal feasibility in the continuum contact problem, using a finite rational approximate density and a bounded inverse of the projection operator. Its consequence for integer IRDCS uses the inherited V11–V13 asymptotic rounding theorem (`prior_rounding.md`, `prior_measure_limit.md`); that theorem has not been independently peer reviewed. Exact dual attainment at H* and exclusion of every finite cover below H* are separate problems, not claimed here. The inherited unconditional universal lower bound is 0.98626919. The unconditional explicit finite upper bound is 0.986516183796459... (length 146, V10).

The new independently rational dual certificate `high_precision_dual.py` proves the asymptotic lower bound > 0.98626919248130224684213058411849. It checks every rank, using rational polynomial comparisons and a tail quadrature estimate. It is not a symbolic equality proof. Together with positive feasibility and the tighter radius-10^-60 root isolation, this gives 0 <= H* - H_cont < 2.1e-48. The exact rational lower bound is greater than 0.986269192481302246842130584118492442479148215297352135730219; the exact candidate upper bound is less than 0.98626919248130224684213058411849244247914821529935213573024760624855. These two explicit decimal rational bounds are checked in `high_precision_dual.py` and `certify_root_tight.py` respectively.

#### 1. Contact geometry and target

Use the notation of `prior_candidate.md`. The ten endpoint coordinates (a,b,c,d,e,f,g,h,u,v) obey E1–E6 there. To distinguish an integration variable from the endpoint d, write D for the normalized modulus and s for the absolute centered midpoint. The four remaining contact polygons are subsets of the (D,s) plane defined by 0 <= s <= min(1-(k-1)D,(k+1)D-1) and the projection restrictions below. Define

    r=d-c+h-g; l=r+b-v; i=l+2(f-e); j=i+v-u;
    o=j+2(u-a)+2(h-g); z=1-b+v.

The eight target zones, in order, are C=[0,r], I=[l,i], K=[j,o], O=[o,z], M2=[a,u], M3=[c,d], M4=[e,f], M5=[g,h]. In the O zone the target density is 2/3 on [2u-j,3v-j-u] and 1 elsewhere; every other target density is 1. The projection lists are

    rank 2: D->M2; D-s,D+s->K
    rank 3: D->M3; s->C; 2D-s,2D+s->O
    rank 4: D->M4; D-s,D+s->I; 3D-s,3D+s->O
    rank 5: D->M5; s->C; 2D-s,2D+s->K; 4D-s,4D+s->O.

The polygons include only points obeying all their projections' zone bounds. All directions within each list are distinct, and for each map pD+qs, either |q|=1 or (p,q)=(1,0). Accordingly the fiber integration Jacobian is one if the free coordinate is D or s respectively. The two deterministic rank-2 branches have s=2D-j-u for D in [u,v] and s=1-b for D in [v,b]. E2 and the zone definitions show that their pushforwards fill [i,j], [r,l], [z,1], and contribute density 1/3 on the indicated subinterval of O. All full-progression inequalities for these branches follow from the linear endpoint tests in `verify_transfer.py` (at D=b the inequality s<=1-D is an equality). The upper endpoint boundaries have zero modulus mass.

#### 2. The exact adjoint kernel

Put rho=(11,10,36,17). Let the source Hilbert space be the direct sum of L2(P_k,rho_k dD ds), and the target the direct sum of L2 of the eight zones with ordinary Lebesgue measure. Let A map a ratio density f to all eight projected densities of rho_k f_k. Its adjoint A* sends a vector v of functions on the zones to the sum of their values at the projections in each list. These operators are bounded, by Cauchy-Schwarz on the fibers, whose lengths are uniformly bounded. All assertions about functions hold almost everywhere.

Suppose A*v=0. On any open polygon, a sum of univariate functions of distinct linear forms vanishes distributionally. Applying a product of derivatives in directions perpendicular to all but one of the forms leaves a nonzero constant times the derivative of order (number of forms minus one) of that remaining function. It follows that the function is a polynomial of degree at most (number of forms minus two) on its projection of the polygon interior. Polynomials agreeing on an open interval agree everywhere. Rank 2 gives affine functions on M2 and on the two overlapping projections which cover K; rank 3 gives quadratics on M3, C and the two overlapping projections which cover O. Rank 4 gives a polynomial of degree at most 3 on M4 and on the two overlapping projections which cover I. The coefficient of D*s^2 in the rank-4 identity is 6 times the cubic coefficient on I (the O terms already have degree at most 2); hence that cubic coefficient is zero, and M4 is also quadratic. Finally the rank-5 equation gives a quadratic on M5, since its other functions are already polynomial. The geometric inequalities in `verify_kernel.py` verify the overlapping projection ranges used here; they follow directly from the strict constraints on the fiber s (rank 2/4: minimum of distances to the two zone endpoints; rank 3: min(r,2D-o,z-2D)). For rank 5 the projections of s=0 are strictly interior to their point zones except s=0 itself, and the modulus interval is fully projected. The same geometry shows each zone has a nonzero fiber at each endpoint from at least one polygon.

For homogeneous degrees 0,1,2 the polynomial identities are finite rational linear systems. The verifier computes their exact ranks and checks the following independent basis vectors, multiplied componentwise by t^n, in the zone order above:

    n=0: (-2,-1,0,1,0,0,0,0), (-2,0,1,0,-2,2,0,0),
         (0,-1,0,0,0,0,2,0), (0,0,-1,0,2,0,0,2)
    n=1: (0,3,2,-1,-4,4,0,0), (0,-1,0,0,0,0,2,0),
         (0,0,-1,0,2,0,0,4)
    n=2: (2,1,0,-1,0,8,16,32).

These eight vectors are therefore the entire kernel. Their inner products with the target b are polynomial expressions in the ten endpoint variables. Substitution of the three linear equalities E1,E2,E3/(f-e), followed by exact polynomial reduction modulo E4,E5,E6, gives zero for every one. (The denominator f-e is strictly positive in the root box.) Thus b is orthogonal to ker A*.

#### 3. Spectral right inverse

Write G=AA*=D0true+K, where D0true is multiplication by the sum of the weighted fiber lengths of all projections landing in a given zone, and K is the sum of the cross kernels. Each ordered pair of distinct maps L,L' in one rank contributes the kernel rho_k/|det(L,L')| times the indicator of the image polygon under (L,L'). K is symmetric and bounded; in particular compact on the target L2. D0true has a strictly positive lower bound. Let R be a positive finite-rank operator sum p_j tensor p_j, where the p_j are any nonsingular linear combination of the eight basis functions above. Its range is precisely ker A*. We use a specific rational combination computed in `certify_spectral.py`.

We establish a quantitative bound

    Dstep^(-1/2) (G+R) Dstep^(-1/2) >= (9/100) Id,

where Dstep is the positive rational piecewise constant diagonal constructed below, transported from the proxy geometry by affine maps of each zone. Then for any residual e perpendicular to ker A*, solve v=(G+R)^(-1)e. Taking inner products against the kernel shows Rv=0. Consequently Gv=e, and A*v corrects exactly the residual. In particular there is a bounded signed solution for b even independently of the numerical density, since e=b is bounded, K maps L2 to Linfinity, and D0true is bounded below.

##### 3.1 Rational proxy and Schur estimate

Round the seven free endpoint variables to multiples of 10^-17, then solve the three linear relations exactly for a,b,f. The verifier checks all ten errors from the root center are <10^-15. Every zone endpoint is an affine function with coefficient absolute sum <=20, so the proxy zone endpoints and true ones differ by <2.1e-14 (the root radius 10^-40 is included; the constants below allow 3e-14). All zone lengths exceed .019. The exact proxy polygons are obtained by intersecting the rational halfplanes. Subdivide each zone using a grid plus all projected polygon vertices, obtaining 4,068 cells. On cell t, Dstep is the exact sum of fiber lengths at its midpoint. Kstep is the exact cross-kernel indicator value at the pair of cell midpoints; Rstep uses the polynomial basis combinations evaluated at the midpoints. The verifier checks symmetry. Since all projected vertices are cell boundaries, every fiber endpoint is affine within each cell wherever the fiber exists. For a cross-kernel row, the difference between the true interval indicator and the midpoint-cell approximation is bounded by the symmetric difference at the midpoint plus the sum of endpoint variations. Empty fibers contribute zero; a collapsed endpoint fiber has length zero. The same linear variation bounds apply to D, and for R the mean-value estimate uses the exact polynomial derivative bounds. All these estimates are evaluated with Fraction in the verifier. Their maximum row error divided by Dstep is <.104 (observed .10269493...). Weighted Schur with test weight sqrt(Dstep) gives the same operator-norm bound after normalization by Dstep^(-1/2).

The step operator is the identity on the orthogonal complement of the cell-constant functions. On normalized cell indicators its matrix is I + diag(sqrt(length/Dstep)) (Kstep+Rstep) diag(sqrt(length/Dstep)). The verifier uses floating Cholesky solely to propose a fixed-point matrix L. It checks rational square-root enclosures, rounds every polynomial value to multiples of 10^-12, and uses the conservative entry uncertainty 2e-8 (|p_j|<100, |p'_j|<10000, |sqrt(length/Dstep)|<.1, cross entries <1000). Quantized Cholesky entries have denominator 10^6. Every integer row sum of squares is below 2^52; hence by Cauchy-Schwarz the absolute sum of products for any pair of rows is below 2^52. Products and partial sums are exact in IEEE binary64, even when accumulated in a different order. The integer residual row sums between the fixed-point center minus .21I and LL^T are bounded by 493871537/500000000000; the additional entry error contributes <.000082. Their sum is <.01, proving the step matrix is at least .20I. The proxy normalized gap is therefore >.096.

##### 3.2 Transport to the algebraic geometry

Identify corresponding zones by increasing affine maps, each moving a point by <3e-14 and with length ratio differing from 1 by <10^-11. A fiber is described in the free coordinate by integer-coefficient affine inequalities; nonparallel coefficients have absolute value >=1. At a corresponding row position, all right-hand sides change by <(1+6)*3e-14, and fiber endpoints (minima or maxima of those bounds) move by <10^-12. Parallel inequalities hold throughout the relevant zone: the only parallel constraints are the zone bounds and outermost progression bound, which follow from the zone endpoints. Empty/collapsed fibers can be handled using the positive part of the interval length. Endpoints of the projected cross-kernel intervals therefore move by <10^-11, including the affine change of coordinates in the output zone (the integer coefficient relating the free variable to the other projection is at most 8). There are fewer than 100 ordered cross terms, each coefficient at most 36. Thus the additional cross-kernel row-integral error is <10^-6 (also allowing the length ratio); the diagonal error is <10^-8. The polynomial combinations have absolute value <101 and derivative <10001 on the true zones: their proxy bounds are <100 and <10000, and these quadratic functions extend by less than 3e-14 at the endpoints. The row-integral change of R is bounded by 8*2*101*10001*(3e-14)*1.2 plus the length-ratio term, <10^-5. Consequently the additional normalized Schur error is <.001, since Dstep>.26. The finite step matrix under transport changes by left/right multiplication of its nonidentity part by square roots of length ratios. Its proxy norm is at most 1+(1000+8*100^2)*1.2/.26<400000 (weighted Schur). The additional norm error is <.0001. These conservative allowances give a true gap >.20-.104-.001-.0001>.09. The zone-wise lower bounds for Dstep and D0true are respectively at least the following rational values, in the common zone order:

    (.48,.67,.54,.32,.68,.26,.67,.36).

The verifier tests these on the proxy with a margin of 10^-7, sufficient for the stated diagonal perturbation. Denote these bounds by d_i.

##### 3.3 Linfinity estimate

If ||e||_infinity<=delta and ||e||_2<=epsilon, the gap bound gives ||Dstep^(1/2)v||_2 <= (2/.09) epsilon, since Dstep>1/4. The integral of each cross-kernel row is at most N_i D0true(x), where N_i is the largest number of *other* projections on a rank contributing to zone i. Let Kmax_ij bound the sum of coefficients of the kernels from zone i to j. Cauchy-Schwarz yields

    |v_i(x)| <= delta/d_i + c_i*(2/.09)*epsilon,
    c_i^2 >= N_i * max_j(Kmax_ij/d_j)/d_i.

The verifier `verify_transfer.py` computes these constants exactly and checks c=(25,32,30,42,11,27,37,39). Summing over any rank's projection list gives

    ||A*v||_infinity <= 15 delta + 210*(2/.09) epsilon.

#### 4. Explicit approximate positive density, verified over continuous domains

The file `density_exact.txt` contains rational proxy zone endpoints and two piecewise-affine functions F_i,H_i on each zone. The O zone has the two target jumps represented by repeated knots. In each rank define the ratio density on the algebraic polygon by

    f_k(D,s) = (base_k/rho_k)*(1/5 + product_i F_i(phi_i(L_i(D,s))))
               + sum_i H_i(phi_i(L_i(D,s))),

where i ranges over the rank's projection list (including repeated zones) and phi_i is the increasing piecewise-affine map from true zone to density proxy zone. In O the map matches the two jump locations, and elsewhere it is affine on the whole zone. The projection and jump endpoints in this proxy differ from the true ones by <10^-16. The exact verification is in `verify_density.cpp` (requires GMP). It operates on rational data and does not rely on the numerical discovery solver.

First the verifier encloses each enlarged proxy domain in a rational 120 by 120 rectangular grid. Discard a rectangle only when a halfplane excludes the entire box with padding 10^-12, or when some projected interval cannot intersect the proxy zone even with this padding. For every other box, use the min and max of the piecewise-affine functions on the projected coordinate ranges expanded by 10^-12. These include the adjacent knots on both sides, so also handle jumps. The exact minimum ratio exceeds .12, and the maximum is <150, for each rank. The enlarged boxes cover the actual algebraic domain and mapped arguments since all endpoint perturbations are <10^-16 and s<.2, as checked separately. Thus these inequalities hold for the true density, not merely for the proxy.

Next integrate the proxy density over every projection fiber. Partition each polygon by every knot line of the product factors. Vertices of the resulting polygons lie on the rational lattice with denominator 120*10^16: every pair of integer line normals has nonzero determinant dividing 120. The code clips with exact integer operations and checks divisibility. On each polygon piece, the product is a polynomial of degree at most six in (output coordinate, free coordinate), and the fiber endpoints are affine between successive vertex projections. Its projected density is therefore a polynomial of degree at most seven. The additive H terms are integrated using their exact piecewise-quadratic primitives along the same fibers. All coefficients are rational, computed with GMP. Each polynomial contribution is rounded down coefficientwise to the grid 10^-40, with an explicit total error bound of 8 times the contribution count times 10^-40 on [0,1]. Sweep all rational endpoints to sum the piecewise polynomials and subtract the target. For every resulting interval, compute all degree-seven Bernstein coefficients exactly with integers. The maximum absolute coefficient bounds the absolute residual throughout that interval, not just at sample points. Its square times interval length bounds the integrated squared residual. The verifier checks sup norm <1/30000, and integrated squared norm <10^-10 before the negligible coefficient error. The executed check partitions the projection domains into 997,152 intervals; the displayed certified bounds are approximately 1.24326e-5 for the sup norm and 1.00437e-6 for the L2 norm, with coefficient rounding less than 2.203e-33.

##### 4.1 Residual transfer

`verify_transfer.py` checks the factor functions are positive and log-Lipschitz with constant 2000 between jumps (the exact condition |slope| <=2000*min(endpoint values) implies this). It checks |H_i|<.1 and slopes <500, base_k<40, and total target zone length <1.2. At a corresponding fixed output coordinate, match the free coordinate of the proxy and true fibers. Since the fixed form has a unit coefficient in the eliminated variable, the two positions differ by at most E=10^-16 in the eliminated variable. Each other projection argument, after its zone map, differs by at most 5E. Away from the two possible jumps of another O factor, the relative product change is at most exp(6*2000*5E)-1 <=2*6*2000*5E. The product term, including base, is bounded by 5500 on either domain: rho<=36, ratio<150, and the magnitude of the additive correction is <.6. The smooth additive error is at most 6*36*500*5E. Fiber endpoints move by at most 7E (integer coefficients at most 6, nonparallel denominator at least one). The branch alignment for the fixed output coordinate preserves the target jumps exactly; other jump crossings have free-coordinate length at most 10E each since the other projection has a nonzero integer coefficient in that coordinate. There are at most 12 such crossings per fiber and at most six fibers per output, each of length <=1. On boundary/jump discrepancies use the crude density bound 5500 (or twice that for a difference). The verifier checks the sum of all these errors is <10^-6. The actual residual therefore has delta<=1/25000 and epsilon<=1/80000: the affine length ratios differ by less than 10^-12 (even for the O subintervals, whose lengths are positive), and the L2 transfer costs at most 10^-6 sqrt(1.2), plus the negligible coefficient rounding. The exact root interval bounds and minimum O subinterval lengths justify these ratios directly.

#### 5. Positive feasibility and exact cost

Take e=b-Af. It is orthogonal to ker A* by Section 2. Solve v=(G+R)^(-1)e. Section 3 gives A(f+A*v)=b exactly, and the verified correction bound is

    ||A*v||_infinity <= 15/25000 + 210*(2/.09)/80000
                      = .058933333333... < .06.

The original ratio density exceeds .12 everywhere on its domain (up to null boundaries), so the corrected ratio density exceeds .06 almost everywhere. In particular it is nonnegative. It realizes all four point marginals and four prescribed modulus marginals *exactly*, not within a tolerance. Add the two deterministic branches. Reflection gives a feasible continuum measure with no uniform background and all four modulus bands saturated. Its exact cost is

    H* = log(b/a) + log(d/c) + log(f/e) + log(h/g).

There is no exceptional mass. The construction is an existence proof by a bounded inverse, not a finite list of integer congruences. Subject to the inherited rounding theorem, it gives an asymptotic family of genuine IRDCS with limsup heft <= H*. The preceding rational dual lower bound and root certificate place the asymptotic optimum within 2.1e-48 of H*. To prove *equality*, one must still certify the exact algebraic dual's nonpositive polynomials at all pieces without a positive epsilon, or provide another matching lower proof. Even exact asymptotic equality would not by itself exclude an exceptional finite cover with lower heft. If both are proved, transcendence of H* implies nonattainment by any finite IRDCS.

#### Reproduction

See README.md. All calculations asserting exact feasibility use rational/integer arithmetic or a floating proposal with separately verified exact error bounds. The mathematical operator argument and perturbation estimates are part of the proof and deserve independent expert review.


## V19: exact dual equality and finite rigidity

*Original source: V19 archive, `irdcs_v19/note.md`. Full archived text follows; historical statements are preserved.*

### Exact asymptotic minimum heft of incongruent restricted disjoint covering systems

V19 research note, 27 November 2026. Computer-assisted proof; not independently peer reviewed. This note proves exact continuum optimality, and, using the inherited V11–V13 rounding and V18 positive-feasibility proofs, exact asymptotic integer optimality. It also excludes all finite lengths at most 100,000,000 at the exact asymptotic threshold. It **does not claim exact global optimality over all finite lengths**.

#### 1. Main results

Let $H_n$ be the minimum heft on $[1,n]$ (infinity if no IRDCS exists) and $H_{\inf}=\inf_n H_n$. Define the algebraic endpoint vector $X=(a,b,c,d,e,f,g,h,u,v)$ and the six multipliers by the stationary system of V17 (`prior_v18.zip`, `prior_candidate.md`), reproduced below. Let

$$
H_* = \log\frac{bdfh}{aceg}.
$$

We establish:

1. The continuum measure program has optimum exactly $H_*$. Every optimal measure has the four saturated rank-specific modulus bands $[a,b],[c,d],[e,f],[g,h]$ and zero background mass.
2. By the inherited rounding and compactness theorem, $\lim_{n\to\infty}H_n=H_*$.
3. For every $n\ge4001$, $H_n>H_*-2/(5n^2)$. Every finite cover of heft below $H_*$ at such a length has exactly four contiguous integer modulus bands, ranks 2 through 5, and zero positional defect.
4. Exact finite exclusion proves $H_n>H_*$ for all $1\le n\le100,000,000$. Consequently

$$
H_* - 4\cdot10^{-17}< H_{\inf}\le H_*.
$$

The asymptotic constant is transcendental (the logarithm of a positive algebraic number different from 1), so no finite cover has heft equal to $H_*$. If $H_{\inf}<H_*$, convergence implies that the infimum is attained at a finite length exceeding 100,000,000. Otherwise $H_{\inf}=H_*$ and it is not attained. This dichotomy remains unresolved.

#### 2. Definition of the exact constant

Use the six internal folded-coordinate zone boundaries

$$
r=d-c+h-g,\qquad l=r+b-v
$$

$$
i=l+2(f-e),\qquad j=i+v-u
$$

$$
o=j+2(u-a)+2(h-g),\qquad z=1-b+v
$$

The six polynomial constraints are

$$
E_1=2(b-a)+3(d-c)+4(f-e)+5(h-g)-1
$$

$$
E_2=2v-r-z
$$

$$
E_3=\frac{i^2-l^2}{2}-(f^2-e^2)
$$

$$
E_4=\frac{o^2-j^2}{2}-(u^2-a^2)-2(h^2-g^2)
$$

$$
\begin{aligned}
E_5={}&\frac{z^2-o^2}{2}-\frac{3v^2-3u^2}{2}+(j+u)(v-u)\\
&-2(d^2-c^2)-3(f^2-e^2)-4(h^2-g^2)
\end{aligned}
$$

$$
\begin{aligned}
E_6={}&\frac{z^3-o^3-i^3+l^3-2r^3}{3}\\
&-\frac{8(d^3-c^3)+16(f^3-e^3)+32(h^3-g^3)}{3}\\
&-\frac{(3v-j-u)^3-(2u-j)^3}{9}
\end{aligned}
$$

Set $F(X)=\log(b/a)+\log(d/c)+\log(f/e)+\log(h/g)$. Solve $E=0$ and $\nabla F=J_E^\mathsf{T}\mu$ for $X$ and $\mu=(\mu_0,\ldots,\mu_5)$. Multiplying the first eight stationarity equations by their corresponding endpoints clears the denominators. `root.json` specifies the rational center of the isolating box. `certify_root_tight.py` verifies a contraction on the radius-$10^{-60}$ box, giving a unique root with algebraic coordinates. Its executed exact logarithm bounds are

$$
0.98626919248130224684213058411849244247914821529935213573019289976834<H_*
$$

$$
H_*<0.98626919248130224684213058411849244247914821529935213573024760624854
$$

The bounds printed in the root log are decimal renderings; the verifier uses exact rational log series enclosures. The looser outward 50-decimal bounds used in the finite scan are independently checked in `verify_profiles.py`.

#### 3. Exact algebraic dual certificate

Let $K=-\mu_5$, $W=\mu_4$, $U=\mu_3$, $T=\mu_2$, $V=W-4K(j+u)$, and

$$
S=\frac{\mu_0-Wz+Kz^2}{1-z}.
$$

Define a continuous even weight $w$ on $[-1,1]$ using the folded coordinate $t\in[0,1]$. Its seven pieces are $A_i+B_it+C_it^2$ on the intervals with knots $(0,r,l,i,j,o,z,1)$, with

$$
B=(0,-S,-T,-V,-U,-W,-S)
$$

$$
C=(-2K,0,-K,-3K,0,K,0)
$$

$$
A_5=\mu_0,\qquad A_6=S
$$

Obtain the other $A_i$ recursively by continuity, moving backwards from piece 5. The formula for $S$ guarantees continuity at $z$ and $w(1)=0$. Write $R=j+u$. The rank-specific quadratic envelopes $Q_k(D)$ on their designated pieces are as follows (the displayed coefficients are constant, linear, quadratic):

**Rank 2, low band** $[a,u]$:

$$
(2A_4,\,2B_4,\,0)
$$

**Rank 2, middle band** $[u,v]$ — constant, linear and quadratic coefficients, respectively:

$$
A_3+A_5+(B_3-B_5)R+(C_3+C_5)R^2
$$

$$
-B_3+3B_5-(2C_3+6C_5)R
$$

$$
C_3+9C_5
$$

**Rank 2, high band** $[v,b]$:

$$
(A_1+A_6,\,2B_1,\,0)
$$

**Rank 3** $[c,d]$:

$$
(A_0+2A_5,\,4B_5,\,8C_5)
$$

**Rank 4** $[e,f]$:

$$
(2A_2+2A_5,\,2B_2+6B_5,\,2C_2+18C_5)
$$

**Rank 5** $[g,h]$:

$$
(A_0+2A_4+2A_5,\,4B_4+8B_5,\,8C_4+32C_5)
$$

The penalty $p(D)$ equals $Q_k(D)-1/D$ in the four bands and zero elsewhere. The exact endpoint and switch identities make this penalty continuous. `exact_dual.py` proves those identities symbolically: first substitute the three linear equalities $E_1=E_2=E_3/(f-e)=0$, then reduce modulo the Groebner basis of $E_4,E_5,E_6$. The stationarity identities $G_u=G_v=X\cdot G=0$, with $G=J_E^\mathsf T\mu$, eliminate three multipliers; nonsingularity of the elimination matrix is checked by rational interval arithmetic. The identity $X\cdot G=0$ follows from the scale invariance of $F$. Each endpoint envelope equals the signed component of $G$ at that endpoint and hence exactly equals its reciprocal. The switches agree exactly. No rounded equality is used.

For ranks 2–5 the verifier subdivides the full-progression domain $1/(k+1)\le D\le1/(k-1)$, $0\le s\le\min(1-(k-1)D,(k+1)D-1)$ by every line where a point $s+(2j-k+1)D$ crosses a knot of $w$ or its reflection. It enumerates the maximum along the endpoints and interior stationary point of every vertical quadratic. All cut orderings and signs are checked with rational interval arithmetic in the isolated root box. If an interval contains zero, an exact symbolic polynomial reduction establishes zero or the verifier fails. To check a quadratic against $1/D$, multiply by $D>0$ and use cubic Bernstein bounds with rational subdivision. At an outer band endpoint, use the already proved exact reciprocal identity when evaluating the cubic endpoint. The exact same procedure checks $p\ge0$ on all pieces. The executed verifier covers 970 rank-2–5 pieces, with no numerical tolerance.

For ranks 6–40, `high_rank_gap4000.py` proves that the rational proxy weight satisfies $\sum w_{\rm proxy}(t_j)\le 1/D-10^{-4}$. It checks 8,688 pieces. `exact_dual.py` checks the proxy's knots and coefficients against algebraic intervals and proves the uniform error is less than $2.03\cdot10^{-38}$, negligible relative to the strict margin. For ranks 41 and above, the composite midpoint estimate gives $D\sum w\le I+\operatorname{TV}(w')/(4\cdot40^2)<0.994306<1$, where $I=\int_0^1 w(t)dt<1$ and the extension by zero is continuous because $w(1)=0$. Thus the following is valid for every full progression of every rank, without a tolerance:

$$
\sum_j w(s+(2j-k+1)D)\le 1/D+p(D).
$$

The same $I<1$ bounds the contribution from uniform background mass.

Integrating against any feasible continuum measure with modulus capacity at most Lebesgue measure gives cost at least $I-\int p$. The positive measure of V18 (`prior_v18.zip`, proof in `note.md`) saturates the four bands and is supported on exactly the contact regions where $\sum w=Q_k(D)$. This can be seen directly by substituting the folded point lists in V18 into the polynomial pieces of $w$; the rank-2 middle branch has the stationary midpoint $s=2D-R$, and the high branch has endpoints on pieces 1 and 6. The curvature terms in the other ranks cancel in $s$. Thus its objective equals $I-\int p=H_*$. This proves exact continuum optimality. V18's signed-density kernel, spectral repair and positivity certificates give exact, not approximate, point and modulus marginals. The proof of positivity is inherited, not replaced by a numerical LP.

The strict band-gap certificate below shows each rank has strictly negative excess outside its own band, except at the band endpoints. All expanded bands are disjoint. Since $p>0$ in the interior of every band, complementary slackness forces all optimal continuum modulus densities to be exactly the four rank-specific saturated intervals, and $I<1$ forces zero background. This does not assert uniqueness of the joint progression measure. The V13 compactness and rounding theorem then gives exact integer asymptotic optimality. The matching theorem used there is Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures & Algorithms 8 (1996), 149–157, Theorem 1.5, DOI 10.1002/(SICI)1098-2418(199603)8:2<149::AID-RSA5>3.0.CO;2-Y. We checked its relevant statement (also restated in arXiv:2610.35003, Theorem 4.2). The weighted distinguished-vertex form follows by using edge cost equal to the number of distinguished vertices in an edge. The earlier analytical rounding proof, not an assumption of integrality of a linear program, is essential.

#### 4. A quantitative finite rigidity theorem

##### 4.1. Exact quadrature budget

For a finite cover of length $n$, put $D=m/n$. Map points into $[-1,1]$ via $t_x=-1+2(x-1+\theta)/n$ for $0<\theta<1$ and average over $\theta$. Summing point weights and integrating gives $nI$. Write $W_R$ for the averaged point-weight sum on class $R$. Define the nonnegative total dual slack

$$
L=\sum_{R\text{ selected}}(1/D-W_R+p(D))+\sum_{m\text{ unused}}p(m/n).
$$

It satisfies the exact identity

$$
n(h-H_*)=L-n\left(\frac1n\sum_{m=1}^{n-1}p(m/n)-\int_0^1p\right).
$$

All derivative jumps $J_i$ of $p$ are positive. They occur at the ten endpoints and switches $X$. Set $B_2(t)=t^2-t+1/6$ and $B_3(t)=t^3-3t^2/2+t/2$, periodically extended. Since $p$ vanishes near 0 and 1, distributional integration by parts gives

$$
n^2\left(\frac1n\sum p(m/n)-\int p\right)=-\frac12\sum_i J_i B_2(\{nX_i\})-\frac12\int_0^1 B_2(\{nt\})p''_{\rm ord}(t)dt.
$$

Here $p''_{\rm ord}$ denotes the ordinary second derivative on the open pieces, zero off the bands. Since $B_2(\{nt\})$ is the derivative of $B_3(\{nt\})/(3n)$ and $|B_3|\le1/12$, the last term is bounded above by $\operatorname{TV}(p''_{\rm ord})/(72n)$. `band_gap1000.py` checks $\sum J_i<9.308123$ and $\operatorname{TV}(p''_{\rm ord})<626$. Thus for $n\ge1001$ the following strict upper bound holds:

$$
n^2\left(\frac1n\sum p(m/n)-\int p\right)\le B_n:= -\tfrac12\sum_i J_i B_2(\{nX_i\})+626/(72n)<2/5.
$$

In particular every finite cover at those lengths has $h>H_*-2/(5n^2)$. A hypothetical cover of heft below $H_*$ must satisfy $nL<B_n<2/5$.

##### 4.2. Contiguous bands and zero positional defect

Set $\eta=1/1000$. `band_gap1000.py` proves that for ranks 2–5, outside the $\eta$-expanded designated band the progression weight is at most $1/D-1/2500$. In the $\eta$-neighborhood of each endpoint the inward derivative of $Q_k(D)-1/D$ has magnitude greater than $1/2$. In the remaining interior $p(D)\ge1/2500$. Together with the high-rank margin of $10^{-4}$ (and the tail estimate), at $n\ge4001$ these inequalities force every selected class to have rank 2–5 and its modulus in its own expanded band. All moduli in the interior of the actual band beyond distance $\eta$ from its endpoints must be selected. Expanded bands are disjoint.

For the positional estimate, put $\phi(t)=(|t|-r)_+$ and $\lambda=3/10$. `hinge1000.py` proves, on all expanded bands, the exact strengthened inequalities

$$
\sum_j w(t_j)+\lambda\sum_j\phi(t_j)\le Q_k(D)+\lambda(2\lfloor k^2/4\rfloor D-2\lfloor k/2\rfloor r).
$$

The polynomial of the adjacent active piece is continued across each outer band endpoint. For any progression the parenthesized hinge defect is nonnegative by pairing symmetrically placed points and the triangle inequality. If a band modulus is unused at distance $\delta$ from its endpoint, its slack is at least $\delta/2$; if an outside modulus is used, its slack is at least $\delta/2$ plus the nonnegative hinge defect. The edge slope checks prove these statements throughout the $\eta$-neighborhoods. No changes further away are possible by the strict margins.

Therefore every changed modulus must be within $(4/5)/n$ of a band endpoint. At an endpoint only the immediately adjacent integers can change, and both cannot change: the sum of their distances is $1/n$, costing at least $1/(2n)>L$. Hence each rank's moduli form a single interval of consecutive integers. For a nonintegral $na$, its lower endpoint is one of $\lfloor na\rfloor,\lfloor na\rfloor+1,\lfloor na\rfloor+2$, and analogously for upper endpoints $\lfloor nb\rfloor-1,\lfloor nb\rfloor,\lfloor nb\rfloor+1$. The argument also allows exact lattice endpoint equality (only that endpoint can change). There are at most $3^8=6561$ profiles, independent of $n$.

Let $Q=\sum_R\lfloor k_R/2\rfloor$, $M=\sum_R\lfloor k_R^2/4\rfloor m_R$, and $\Delta=Q(n-Q)-M\ge0$. The signed-position inequality follows by taking the sum of the $Q$ upper paired positions minus the sum of the $Q$ lower paired positions. The averaged total hinge defect is exactly

$$
\frac{2\Delta}{n}+\frac{(n-2Q-nr)^2}{2n}.
$$

Indeed $\int_0^1 (t-r)_+dt=(1-r)^2/2$ and expanding the right side yields $n(1-r)^2/2-2M/n+2Qr$. Thus the budget implies

$$
\text{edge-change costs in units }1/n + \frac35\Delta+\frac3{20}(n-2Q-nr)^2 < B_n<\frac25.
$$

Since $\Delta$ is an integer, necessarily $\Delta=0$. This is an exact rigidity theorem for all hypothetical finite improvements, not a heuristic search constraint.

#### 5. Exact exclusion through 100 million

For $n\le4000$, the inherited rational discrete weights, cardinality dynamic programming, and profile checker were run at the strict rational threshold 0.986269192481303, which exceeds $H_*$. They excluded all lengths (3999 lengths 2–4000; length 1 cannot cover two points in any class). Stage-one counts were 1948 direct, 100 stored discrete certificates checked, 1745 repaired; 206 were deferred, of which 50 survived the rank DP and all were eliminated by exact profile checks. See `finite/` and its logs.

For $4001\le n\le100,000,000$, `scan64_constants.py` generates exact outward integer enclosures from the algebraic root intervals, at scales $2^{64}$ and $2^{32}$. `make_scan64_header.py` generates the header. The C++ scanner uses 128-bit integer operations only. It bounds every phase $\{nX_i\}$, rejecting a length from the scan if the floor is ambiguous (there were zero such lengths). It computes an upper bound on $B_n$ by using $J_i/24-(J_i/2)(\{nX_i\}-1/2)^2$ with outward rounding. It enumerates the three possibilities at every endpoint with the lower edge-change costs, exact rank cardinality $n$, exact positional equality, and the hinge residual. All operations fit the stated integer widths for the tested range. A separate decimal fixed-point implementation agrees with the binary-scale implementation through 10,000,000.

The completed scans returned:

```
lengths 4001..10000000 positive budgets 5164617 candidates 9 ambiguous floors 0
lengths 10000001..100000000 positive budgets 46495993 candidates 2 ambiguous floors 0
```

Only eleven profiles survived. `verify_profiles.py` checks their exact mass and positional identities and encloses their heft using rational logarithm series and the midpoint integral remainder. For a contiguous integer band $[L,U]$ with $l=L-1/2$, $r=U+1/2$,

$$
0<\log(r/l)-\sum_{m=L}^U1/m\le \frac{l^{-2}-r^{-2}}{24(1-1/(4L^2))}.
$$

This follows from the power series for $\log((m+1/2)/(m-1/2))$ and the convex midpoint bound for $m^{-3}$. Each of the eleven profiles either has heft strictly above $H_*$, or strictly below $H_*-2/(5n^2)$ and therefore cannot be realized as a cover. These exclusions use `Fraction`, not the approximate decimal values in exploratory searches. The latter case is not a valid cover or an upper bound. No residue search is needed for these lengths.

The exact lower bound for all larger lengths and the exact asymptotic upper bound yield $H_*-4\cdot10^{-17}<H_{\inf}\le H_*$. Nothing in the finite scan excludes a length beyond 100,000,000 with a profile in the narrow allowable interval. An unbounded scan is not a proof of global equality. The nonattainment dichotomy of Section 1 is the precise remaining obstacle.

#### 6. Limitations and review

The new exact dual replaces the V18 $2.1\cdot10^{-48}$ numerical gap by a genuine equality in the continuum problem. The exact integer limit uses the previous positive-density and rounding proofs, supplied in the archive; these have been audited for the matching-theorem hypotheses but have not received independent specialist peer review or formal proof-assistant verification. We have not constructed an explicit large integer cover with heft arbitrarily close to $H_*$ (the rounding theorem is nonconstructive), nor proved the absence of exceptional finite profiles beyond the completed scan. Historical novelty of this exact asymptotic constant has not been independently established. The original 0.98 problem remains settled negatively by the separate universal lower-bound certificates.


## V20: symbolic dual-value identity and exact lattice exclusion

*Original source: V20 archive, `note.md`. Full archived text follows; historical statements are preserved.*

### V20: Exact Diophantine exclusion through 10^27

#### Scope

This note extends the finite exclusion of V19 from 10^8 to 10^27, without scanning individual lengths. It proves a lower bound independently of continuum primal feasibility and integer rounding, conditional on the earlier algebraic root, dual envelope, strengthened hinge, and small-length certificates (supplied in `prior_v19.zip`). It does **not** prove the absence of exceptional lengths above 10^27. The asymptotic upper bound still uses the inherited V18 positive feasibility and V11–V13 rounding theorems, not independently peer reviewed.

Let X=(a,b,c,d,e,f,g,h) be the eight exact outer band endpoints of V19; H*=F(X), where F(X)=log(b/a)+log(d/c)+log(f/e)+log(h/g). The root box has coordinate radius 10^-60. The theorem proved here is

    H_n > H* for 1 <= n <= 10^27,
    H_inf > H* - 4*10^-55.

If the inherited rounding theorem is accepted, also H_inf <= H*. The interval then determines the infimum rounded to 53 decimal places. Its width is not zero.

#### 1. Independent dual-value identity

The new `exact_dual_value.py` repeats the rank-2–5 exact envelope verification and the high-rank proxy and tail bounds from V19. In addition it integrates every algebraic polynomial piece of the weight and its active envelopes and checks, by exact symbolic reduction modulo the endpoint and stationarity equations,

    integral_0^1 w(t) dt = sum_k integral_{band k} Q_k(D) dD.

The denominators in the algebraic coefficients are nonzero on the certified root box. Consequently, with the V19 penalty p(D)=Q_k(D)-1/D on the bands, zero elsewhere, the dual objective is exactly

    integral w - integral p = sum_k log(X_{2k+1}/X_{2k}) = H*.

This does not require the existence of a measure attaining the dual. In particular the finite-length lower bounds and rigidity theorem can be used without the V18 positive-density proof or the rounding theorem. The rank 6–40 proxy inequalities, strengthened hinge inequalities, and small-length checks remain the separate inherited V19 certificates.

#### 2. Necessary Diophantine constraints

Use zero-based indices for the eight endpoints. Set the integer vectors

    K=(-2,2,-3,3,-4,4,-5,5),
    A=(-1,1,-1,1,-2,2,-2,2),
    B=(-1,1,-2,2,-4,4,-6,6).

Define Q(x)=A.x and

    P(x)= (1/2) sum_i B_i*x_i^2 - Q(x)(1-Q(x)).

The symbolic reduction at the start of `lattice_scan.py` proves P(X)=0 from the endpoint equations E1–E5 of V19. It uses E3/(f-e), justified by f>e, so this is not a floating equality. Also K.X=1.

Suppose a finite cover of length n>=4001 has heft less than H*. By the V19 rigidity theorem, its moduli occur in four contiguous integer bands [L_k,U_k], k=2,3,4,5, with zero positional defect. Put

    q_{2k-4}=2L_k-1, q_{2k-3}=2U_k+1,
    e=q-2n X.

All coordinates of q are odd integers. Exact mass gives K.q=2n. Writing Qn=A.q/2, the exact positional identity is

    sum_i B_i*q_i^2 = 8 Qn(n-Qn).

Indeed, the sum of moduli in a band is (q_upper^2-q_lower^2)/8. Thus P(q/(2n))=0 exactly. The hinge-budget inequality from V19 gives

    |A.e|^2 < 8/3,

since n-2Qn-nr = -A.e, with r=1-2Q(X).

##### 2.1. Endpoint errors

For an unchanged outer band boundary, its midpoint endpoint L-1/2 or U+1/2 is within 1/2 of nX_i. Each changed boundary costs at least half the distance (in units of 1/n) of the changed modulus from that boundary. V19's budget is less than 2/5, and at most one adjacent modulus changes per endpoint. Thus there are nonnegative distances d_i of total less than 4/5, with |e_i|<=1+2d_i. This also covers exact integer boundary equality (choose either inclusion, with midpoint error 1/2). Therefore

    |e_i| < 13/5,
    sum e_i^2 <= 8+4 sum d_i+4 sum d_i^2 < 13.76 < 14.

##### 2.2. Two narrow algebraic linear forms

Let g_P=grad P(X), g_F=grad F(X). The quadratic identity gives

    2n*g_P.e = -(sum_i B_i*e_i^2/2 + (A.e)^2).

It follows that |g_P.e| < 23/n, since max |B_i|=6 and sum e_i^2<14.

The midpoint-integral reciprocal sum estimate from V19 shows

    0 < F(q/(2n)) - heft < 1/n^2.

For clarity, the upper bound follows by summing (l^-2-r^-2)/(24(1-1/(4 L^2))) over the four bands, with l=L-1/2, r=U+1/2. Using the root enclosures, |e_i|<=2.6, and n>=4001 gives an exact upper bound <1/n^2; `lattice_scan.py` checks this with rational arithmetic. The inherited universal inequality heft > H* - (2/5)/n^2 then yields |F(q/(2n))-F(X)|<1/n^2. Throughout the segment from X to q/(2n), every coordinate exceeds 0.198, as checked exactly. Taylor's theorem for the logarithms gives

    |F(q/(2n))-F(X)-g_F.e/(2n)| <= 14/(8*(0.198)^2*n^2).

Consequently |g_F.e|<100/n.

The last two shrinking bounds are the key improvement over V19. They require no placement search or assumptions about rational independence of the algebraic coordinates.

#### 3. Exact lattice exclusion

For an integer range N<=n<=U<=10^27 consider the rational embedding of q using the root center X0 (not the exact root):

    n2=K.q,
    e0=q-n2 X0,
    v(q)=(n2/(2U), e0/4, N*g_P0.e0/24, N*g_F0.e0/101, A.e0/2),

where g_P0, g_F0 are the gradients evaluated at X0. This is a linear map from R^8 to R^12. At scale S=10^90, round each entry of the rational map to the nearest integer to get the eight row vectors M_i. Let W(q)=sum q_i M_i. Every actual counterexample in the range has ||W(q)||^2<5 S^2, as follows.

The coordinate error in e0 versus e is <=2U*R, R=10^-60. The gradients g_P, g_F have maximum coefficient magnitude <8,<6 respectively. Their coordinate errors from the true gradients are at most 54R and 26R, using sum |A_i|=12, max |B_i|=6, and min X_i>0.198. Since sum |e_i|<9.6, the linear form errors are bounded by (128U+600)R and (96U+300)R. Multiplication by N<=U<=10^27 makes each less than 0.001. The row rounding error in each coordinate of W/S is <=8U/S because |q_i|<2n. These inequalities are checked in `verify_lattice.py`. In particular the first coordinate of W/S is <1.0001 in absolute value, the squared sum of the next eight coordinates is <14/16 (using the strict margin 13.76), the next two coordinates have absolute value <1, and the final one is <5/6 in absolute value. Their total squared norm is <5.

All q are odd, so W(q) belongs to the affine lattice

    offset + span_Z(2M_1,...,2M_8), where offset=sum M_i.

LLL proposes an integer basis transformation T; it is checked to be unimodular (determinant +/-1). The enumeration uses exact rational Gram–Schmidt decomposition of the reduced basis, and recursively enumerates all integer coefficients whose remaining squared norm is within the ball radius. It uses an integer square-root upper bound on the candidate interval and checks each candidate's squared distance exactly. LLL is only a speedup, not an unverified numerical exclusion.

A second independent implementation `verify_lattice.py` requires only Python's standard library. It checks each transform and constructs the Gram matrix directly, computes its exact inverse using rational Gaussian elimination, and enumerates by conditional ellipsoid intervals (successive Schur complements). At every branch it chooses the smallest conditional variance first. The exact quadratic norm is recomputed for every returned point. The verifier checks all block endpoints for contiguity and compares the independent candidate lists with the stored certificates. Neither floating arithmetic nor a third-party lattice library is needed in this verifier.

Additional candidate filters in both implementations are outward relaxations of the necessary inequalities in Section 2; in particular root center errors in the two linear forms are less than 10^-27 throughout the range. The exact mass/position equations use arbitrary-precision integers. There is no assumption about the behavior of the sequence of fractional parts of nX beyond the finite root enclosure.

#### 4. Executed results

The interval 4001..10^27 is split into 79 consecutive blocks of approximately doubling width. Both enumeration methods agree:

    PASS independent enumeration 4001 1000000000000000000000000000
    blocks 79 lattice points 79250 profiles 5

All 79,250 lattice points lie in the initial small-length blocks; every lattice ball in 100000001..10^27 contains **zero** points of the affine lattice. This is stronger than merely failing to find a residue assignment. Five profiles survive the additional exact filters in the independent cross-check below 10^8, at n=5069,5139,10699,13712,45999. `verify_profiles.py` eliminates all five by rigorous rational reciprocal-sum comparisons with H* or H*-(2/5)/n^2, the latter already known to be a universal strict lower bound. The rejected low-heft profiles are not covers. V19's finite certificates handle n<=4000. The independent enumeration log, profile checks, root recheck, and dual recheck are supplied.

Since all larger n have H_n>H*-(2/5)/n^2, we obtain the claimed global lower bound, without using rounding. With the inherited exact asymptotic upper bound,

    H* - 4*10^-55 < H_inf <= H*.

The logarithm isolation interval from the repeated root certificate implies both endpoints round to

    0.98626919248130224684213058411849244247914821529935214

at 53 decimal places.

#### 5. Precise remaining issue

This proof does not eliminate n>10^27. The inequalities in Section 2 are now an explicit Diophantine problem in eight odd integers with n=K.q/2. The lattice reduction excludes enormous *bounded* ranges; it does not supply a uniform Diophantine approximation theorem at all scales. A finite counterexample, if it exists, would need both of the independent small-form bounds, the exact quadratic positional identity, the remaining placement constraints, and heft within 4*10^-55 of H*. No such profile has been exhibited.

The existing dichotomy remains: either the global infimum is the exact transcendental H* and is unattained, or a smaller rational minimum is attained at a finite length exceeding 10^27 (the latter implication uses convergence to H*). No claim of global equality or nonattainment follows from the numerical precision alone. Independent review of the inherited primal and rounding proofs is still needed for the asymptotic upper bound.

# Part V — Historical intermediate versions (not current claims)

These manuscripts document the progression of the work. They are retained because they contain methods and intermediate results which may be useful for the supremum. Their partial conclusions are superseded where indicated in Part I.


## V12: certified bounds

*Original source: V12 archive, `irdcs_v12/note.md`. Full archived text follows; historical statements are preserved.*

### Refined certified bounds for the IRDCS heft infimum

Computational research note, 27 November 2026. Not independently peer reviewed.

#### Result

For every incongruent restricted disjoint covering system (IRDCS),

$$
h\ge 0.98626664=12328333/12500000.
$$

For every sufficiently large even interval length, there exists an IRDCS with heft arbitrarily close from above to

$$
U=0.9862701936108926048779958339198926312112937765773293666\ldots.
$$

More precisely, $U$ is the exact rational `upper_taylor6` in `exact960_sym.json`, and the inherited asymptotic rounding theorem proves $\limsup_{n\to\infty,\ n\text{ even}} H_n\le U$. Consequently the global infimum is in $[0.98626664,U]$. Its exact value and attainment remain unresolved. The upper bound is nonconstructive for the integer problem, and the strongest explicitly exhibited finite IRDCS remains the length-146 system in the previous release.

This note proves the improved lower bound and describes the independently checked new continuum certificate. The previous complete rounding theorem is included verbatim as `irdcs_v11/note.md`, including the fractional repair, weighted matching theorem and absorbing-reservoir argument. The new certificate satisfies exactly its hypotheses; it does not depend on a solver's reported optimum. See also `irdcs_v11/lower_note.md` for the inherited high-progression bound.

#### 1. Nonuniform exact dual

Use the even piecewise-linear function $w$ on $[-1,1]$ whose value at $j/J$, $0\le j\le J=640$, is $W_j/D$, with $D=10^{10}$, as in `certified_dual640_final.json`. Extend it by zero. The same file gives a nonnegative piecewise-linear penalty $p$ on $[0,1]$ with rational knots $d_i$ and values $P_i/D$, including $p(0)=p(1)=0$.

We establish for every admissible progression of spacing $2d$ with $k\ge 2$ points in $(-1,1)$,

**Equation (1).**

$$
d\left(\sum_{j=0}^{k-1}w(s+(2j-k+1)d)-p(d)\right)\le 1.
$$

As before reflect the midpoint so $s\ge0$. Necessarily

$$
1/(k+1)\le d\le1/(k-1),\qquad 0\le s\le\min(1-(k-1)d,(k+1)d-1).
$$

Including points on the support boundary causes no change to the weight sum, since $w(\pm1)=0$. This closed domain is sufficient for verification.

##### 1.1. Exact arrangement of breakpoints for two to five points

For each fixed $d$, the maximum over $s$ occurs at one of the affine lines

$$
s=0,\quad s=1-(k-1)d,\quad s=(k+1)d-1,
$$

or

$$
s=h/J-cd,\qquad -J\le h\le J,\quad c\in\{1-k,3-k,\ldots,k-1\},
$$

restricted to the feasible domain. This is because the objective before multiplication by $d$ is piecewise affine in $s$. Along any of these lines, the weight sum is piecewise affine in $d$. Its changes of affine formula occur where a progression point meets a knot of $w$; its domain endpoints occur where the line meets a boundary of the feasible domain. Each such event has $d$ of the form $i/(Jh)$ for an integer $i$ and $1\le h\le10$ when $2\le k\le5$. Indeed the line has intercept an integer multiple of $1/J$, and its slope is an integer of absolute value at most $k+1$. The slope difference against another boundary or knot line has absolute value at most $2k$ (the two slanted domain boundaries intersect at $d=1/k$, included as well). Lines coinciding identically introduce no extra events. The endpoints $1/(k+1)$ and $1/(k-1)$ are included.

Thus the rational mesh consisting of all such fractions in $[1/6,1]$, together with the uniform mesh $i/7680$ and the endpoints, contains every event. This is not a sampling argument: between consecutive knots, every relevant candidate line either is infeasible throughout the interior or has an affine weight sum throughout it. Feasibility at an endpoint is checked with weak inequalities.

At each mesh node $d_i=a/b$, write $s=S/(Jb)$. Each relevant candidate has integer $S$, and each weight can be evaluated as an integer over $Db$: if $|S+Jca|=qb+r$, then the contribution is $(W_q(b-r)+W_{q+1}r)/(Db)$, with the endpoint value zero. Let $G_i$ be the exact maximum weight sum over all feasible candidate lines and all $k=2,3,4,5$ at this node.

For a consecutive mesh interval $[l,r]$ with $l>0$, the affine chord of the reciprocal satisfies

$$
\operatorname{chord}_{l,r}(1/d)-1/d=\frac{(d-l)(r-d)}{lrd}\le\frac{(r-l)^2}{4l^2r}=:E_{l,r}.
$$

At each mesh node use $e_i$ equal to the maximum of the adjacent $E$ values (zero on the missing side; the interval $[0,1/6]$ needs no reciprocal chord). Define

$$
P_i=\max(0,\lceil D(G_i-1/d_i+e_i)\rceil).
$$

The exact verification confirms $P_{1/6}=P_1=0$. Set $p=0$ on $[0,1/6]$. At every node, $G_i-p(d_i)\le 1/d_i-e_i$. On any interior candidate line segment, its weight sum minus $p$ is affine, so it is bounded by the interpolation of the endpoint right sides, which is at most $1/d$ by the chord inequality. Taking the maximum over lines proves (1) for $2\le k\le5$. All node calculations in `certify_dual_onesided.py` use exact integer arithmetic with bounded intermediate size; `verify_nodes.py` independently enumerates the distinct midpoint values using Python integers and Fractions.

##### 1.2. At least six points

The inherited certificate uses a weight $w_0$ with mesh $1/160$. The new mesh refines that mesh. Exact comparison at the new knots gives $w\le w_0+1/10000$ everywhere. The prior exact unpenalized maxima $M_k$ of $d\sum w_0$ for $k=6,\ldots,14$ are computed by the old verifier, reproduced in `irdcs_v11/lower_execution.log`. Each satisfies $M_k+k/(10000(k-1))<1$, checked exactly. For $k\ge15$ the old analytical bound is $78389867533/78400000000$, and adding $15/(14\cdot10000)$ still gives a value less than 1. Since $d\le1/(k-1)$ and $p\ge0$, (1) follows. The previous full mathematical proof is included, not assumed as an external black box.

#### 2. Bound for every discrete interval length

Put $I=\int_0^1 w(t)dt$ and $B=\int_0^1p(d)dd$ (the symbol $B$ in this section denotes an integral, not the triangle mesh resolution). For $0<u<1$, map $x=1,\ldots,n$ to $t_x=-1+2(x-1+u)/n$. Apply (1) with $d=m/n$ to each class. Sum, use distinct moduli and nonnegative $p$, then integrate $u$ from 0 to 1. As each of the $n$ points traverses one mesh cell, this gives

**Equation (2).**

$$
h\ge I-\frac1n\sum_{m=1}^{n-1}p(m/n).
$$

It also holds for nonnegative fractional covers with point coverage at least one and modulus capacity at most one, since $w,p\ge0$.

Let $T_+$ be the sum of positive jumps of the slopes of $p$ at its interior knots. The trapezoidal rule error of a unit hinge is nonnegative, at most $1/(8n^2)$ in its containing cell. By decomposing $p$ into an affine function plus hinges with signed slope jumps, negative jumps only reduce the error. Hence

**Equation (3).**

$$
h\ge I-B-T_+/(8n^2).
$$

The exact data give $I-B=0.98626664583158\ldots$, $T_+=17.242677376$. The new cutoff $N=19225$ is computed exactly by `finite.py`, so (3) establishes the target for every $n\ge N$. For smaller $n$ the verifier first uses (2), evaluating and upward-rounding the penalty at $m/n$ exactly. A floating-point binary search is only an index hint: exact cross-multiplication checks that every selected interval contains $m/n$ before interpolation. The numerator and denominator of the interpolation are integers and all intermediate values are bounded below signed 64-bit overflow. The next test checks an exact stored discrete dual certificate if available. The final test uses the cell-average weight $b_x=n\int_{(x-1)/n}^{x/n}w(2t-1)dt$ and the exact modulus penalty

$$
q_m=\max\left(0,\max_a\sum_{x\in S_{a,m}}b_x-n/m\right).
$$

The same summation proof gives $h\ge (\sum b_x-\sum q_m)/n$. To avoid rational arithmetic in every residue sum, the program uses a common integer scale $2n(2J)D$ and rounds each $q_m$ upwards at this scale. If $p(m/n)=0$, (1) integrated over $u$ already implies $q_m=0$, so that modulus needs no enumeration. All remaining moduli have $m\ge n/6$ and at most six hits; their residue sums are computed by integer block sums. The verifier explicitly tests the stored discrete dual inequalities with arbitrary precision integers. The finite run reported:

```
RESULT [17293, 66, 1864, 0] fails [] worst repaired 0.9862667449753829
```

These are counts for (2), stored certificates, repaired cell-average bounds, and failed lengths, respectively. Thus every length below the exact analytical cutoff passed. The n=1 case is impossible by the at-least-two-hits condition. This proves the claimed universal lower bound.

#### 3. Improved continuum upper bound

The previous asymptotic rounding theorem (included in `irdcs_v11/note.md`) applies to bounded nonnegative polygon densities supported on finitely many admissible progression domains and away from zero modulus, with point marginal identically one and modulus marginal at most one. A density of this form produces exact integer IRDCS at all sufficiently large even lengths at arbitrarily small extra heft.

At resolution 960 we constructed 3,151 rational triangles with positive rational masses. The construction uses reflection symmetry to reduce the dimension of the linear program, subdivides the prior feasible triangles into four, and introduces new candidate triangles by column generation. This starts with a feasible solution and avoids solving the entire finer-mesh program at once. The numerical solver only discovers a candidate support; exact rational Gaussian elimination reconstructs a feasible solution on that support, using reflection symmetry to limit fill-in. The independent standard-library verifier then checks every triangle domain, all piecewise-linear point and modulus projections at both endpoint limits of every cell, and the Taylor bounds on the objective, exactly as described in the inherited manuscript.

The executed independent verifier reports:

```
PASS: all triangle domains and positive rational masses
PASS: exact coverage density = 1 on every cell
PASS: modulus marginal <= 1 on every cell
B = 960 triangles = 3151
cost lower = 0.9862701936108922564507979912595158915131421857556986682
cost upper = 0.9862701936108926048779958339198926312112937765773293666
```

The upper value is an exact rational bound obtained from the sixth-order even Taylor expansion of the reciprocal. It is not asserted to be the exact objective, and the decimal shown is rounded for display. The rounding theorem supplies the integer upper bound for the infimum. For any number strictly larger than this rational value, all sufficiently large even lengths admit an integer cover below that number.

#### 4. Reproducibility and limitations

See `README.md` for commands. NumPy is used only to accelerate exact integer operations in the lower-bound computations; the continuum upper certificate verifier and the independent node verifier use the Python standard library. SciPy/HiGHS is used for discovery only. No optimality claim follows from solver termination, and in particular the larger primal searches at resolution 1920 timed out or stopped during warm-start crossover without a verified better certificate. The resolution-640 dual optimization did not completely converge; this is harmless since all its missed constraints were repaired by exact maximization at every mesh node. No claim is made about the unknown exact infimum, finite attainment, historical priority or independent human review. The previous rounding theorem is mathematical, not something established by the numerical certificate verifier.


## V15: four-band structure

*Original source: V15 archive, `note.md`. Full archived text follows; historical statements are preserved.*

### V15: quantitative concentration and finite-length exclusion for IRDCS

Research note, 27 November 2026. This is a new certificate and structural result, not a proof of exact global optimality. The continuum interpretation of the upper bound uses the V11/V13 rounding theorem; that analytical theorem has not been independently peer reviewed. All new numerical comparisons claimed below were checked exactly.

#### Results

Write H* for the infimum over finite IRDCS, C for the optimal continuum measure value, and H_n for the finite minimum (infinity when infeasible). The new exact certificates give

$$
0.98626858\le H_*\le C\le0.986269472693013
$$

The upper comparison uses the inherited rounding theorem. The exact repaired continuum upper value is 0.986269472693012260611610833754704702108939086... . The exact universal lower bound is 49313429/50000000. No IRDCS of length at most 1000 has heft at most 986269472693013/10^15. This finite exclusion is unconditional. In particular any finite global minimizer must have length greater than 1000, assuming the rounding theorem.

The principal new structural result is that every optimal continuum solution is close, in total variation of its rank-specific modulus marginals, to a simple four-band profile. For k=2,3,4,5 respectively use the intervals B_k=[.3954,.6134], [.2889,.3934], [.2464,.2836], [.1990,.2189]; other bands are empty. All endpoints are exact terminating rationals. Their total length is .3796. Write nu_k for the modulus marginal of the rank-k progression measure. Then

$$
\sum_k\|\nu_k-\mathbf{1}_{B_k}\,\mathrm{d}d\|_{\mathrm{TV}}<0.005821
$$

$$
\sum_k\nu_k(B_k)>0.3755627
$$

$$
\sum_k\nu_k([0,1]\setminus B_k)<0.0039156
$$

Here the total variation norm is the integral of the absolute density (no factor 1/2). At least 98.96% of the positive-normalized-modulus mass of any continuum optimizer lies in its correct rank band. At least 98.93% of the four reference bands are filled by the corresponding rank. The uniform background c is less than .00011772 and the mass of rank >=6 classes is less than .00178. These are concentration bounds, not exact statements of the support of an optimizer.

#### Proof of concentration

Use the V14 continuum primal-dual notation. A feasible dual pair consists of a continuous point weight w, with I=int w<=1, and nonnegative modulus penalty p, such that g_k(a,d)=1/d+p(d)-sum_j w(a+jd)>=0 on each full-progression polygon. Let V=I-int p. If (c,mu_k) is a feasible primal measure, its cost C' satisfies the exact nonnegative deficit identity

C'-V = c(1-I) + int p(d)(dd-sum_k nu_k) + sum_k int g_k dmu_k.

This follows by expanding the right side, substituting the point marginal equality and the modulus pushforward identity. Every summand is nonnegative. Let U=.986269472693013 and G=U-V. For any feasible solution of cost <= U the total deficit is at most G. In particular c<=G/(1-I). Our new exact dual has V=.9862685827324982... .

The point weight is even on [-1,1] and piecewise linear at the 2560 half-interval knots. In the midpoint coordinates of the V14 verifier, the weight sum for a fixed spacing has its maximum at a domain boundary or a point-weight knot. On each interval between arrangement events the candidate lines are affine in spacing; their weight sums are affine as well. If M_k(l), M_k(r) are the exact rank-k endpoint maxima, the weight sum in the cell [l,r] is bounded by the linear interpolation of those maxima. Since the reciprocal chord error is at most (r-l)^2/(4 l^2 r), a valid lower bound on g_k throughout the cell is

s_k = max(0, min(1/l+p(l)-M_k(l),1/r+p(r)-M_k(r)) - (r-l)^2/(4 l^2 r)).

There is no rank-k feasible interior outside [1/(k+1),1/(k-1)]. Endpoints of the intervals have zero modulus mass by domination. For ranks 6..15 the exact high-rank verifier establishes absolute slack >=1/2000. For k>=16 it establishes the relative slack >=1/30000, hence absolute slack >=15/30000=1/2000. For the omitted interval from zero to 1/6 only those high ranks occur. The exact node maxima are generated in localize_nodes.py; no floating-point comparison is used to establish a bound. In localization_fast.py the grid is subdivided further at the eight band endpoints.

Write f_k(d) for the density of nu_k, with sum_k f_k<=1. At d in B_k, the L1 error density of the ideal profile is (1-sum f_j)+2 sum_{j!=k} f_j. Its local dual deficit is at least p(d)(1-sum f_j)+sum_{j!=k} s_j f_j. Outside all bands the L1 error is sum f_j with deficit at least sum s_j f_j. On a cell let A be a lower bound for p inside a band, or the minimum feasible slack outside; let B be the minimum wrong-rank slack inside. For any positive rational multiplier lambda, the integrated L1 error is therefore at most lambda*G plus the sum of cell lengths times max(0,1-lambda*A,2-lambda*B) inside bands and max(0,1-lambda*A) outside bands. This follows by considering the three choices unused, correct-rank used, wrong-rank used; fractional allocations are convex combinations of them. The identical argument with wrong-rank coefficient 1 gives the missing-reference-mass bound, and omitting the unused-capacity term gives the wrong/out-of-band-mass bound. Rational upper rounding at 10^-15 for each term ensures the final sum is rigorous. The choice of lambda may be guided by numerical search because every selected rational lambda gives a valid bound. Executed exact results are in localization_final.log. The high-rank absolute deficit also bounds total high-rank modulus mass by 2000G. These statements apply to every feasible continuum measure of cost <=U, not only to one computed certificate.

#### Universal lower and improved upper certificates

The new numerical optimization uses warm-started aggregate cuts, a small trust region, and concavity-based line searches between candidate dual potentials. The exact rational potential is trustdual_2560_61440.json. The node verifier and high-rank proof are as above; the nonnegative penalty uses the reciprocal chord correction from V14. The finite verifier checks all lengths 2..29329 and uses the V14 one-sided trapezoidal inequality for all n>=29330. Its final log reports 26495 directly certified lengths, 75 stored discrete certificates, and 2758 repaired cell-average certificates; zero failures. The new n=404 certificate was generated by discrete.py and exactly verified. The upper search reprices segment slopes of denominator up to 5; iterative refinement gives a nonnegative rational approximate certificate of 3122 segments. The exact residual is 8.372619047619...e-19 and V14's repair theorem gives the stated upper endpoint. No numerical solver status is a proof.

#### Exact finite exclusion with dual-budget profiles

For fixed n put S=10^12. Let W_x=floor(S*n*int over cell x of w); the formula in profile_cost.cpp uses integer antiderivatives of the piecewise-linear weight. For each modulus m put c_m=floor(n*S/m). Let M_{m,k} be the maximum sum of W_x over admissible full classes of size k and modulus m, excluding sizes with no such class. Set p_m=max(0,max_k M_{m,k}-c_m), and B=sum_x W_x-sum_m p_m. For any exact cover of heft <=U, its rounded scaled cost is <= floor(U*n*S). Its excess over B is exactly the sum of p_m over unused moduli and c_m+p_m-sum_{x in R} W_x over used moduli. Every term is nonnegative. Thus the total excess is at most the integer budget floor(U*n*S)-B.

If the budget is negative, exclude the length directly. Otherwise use a dynamic program over moduli to find the minimum possible excess with exactly n covered points, allowing for each m the unused option of size 0 and cost p_m, or a size k option of cost c_m+p_m-M_{m,k}. These are necessary conditions. If no profile fits the budget, no cover exists. For remaining profiles enumerate every ambiguous option using suffix minimum-cost dynamic programming; a cap aborts only to the UNRESOLVED outcome, never to an exclusion. For each complete profile additionally reject if sum c_m exceeds floor(U*n*S), or if its symmetric pairing distances violate sum of the j largest distances <=j(n-j) for any j. All distances are determined by m,k, and the inequality holds because the j upper and j lower positions must be disjoint distinct points of [1,n].

Finally for a fixed surviving profile of minimum slack C0, each candidate residue must have excess no more than its own minimum slack plus the residual budget. Make one bipartite vertex for each of the k positions of every selected modulus. Connect it to all interval points realizable by an individually admissible residue for that position. Any actual exact cover induces a perfect matching of this graph, so failure of the maximum matching is a sound exclusion. No converse is claimed. Two independent matching algorithms (layered augmenting paths and Kuhn augmenting paths) give identical logs. All calculations are bounded integer operations (128-bit intermediate antiderivatives and cost computations). The two programs exclude 1486 of 1599 lengths 2..1600. The only six unresolved lengths <=1000 are 782,808,839,923,985,994. Independently generated discrete dual point weights for those lengths give exact rational lower bounds when the penalties are recomputed without rounding:

```
782  0.9862701398670052...
808  0.9862703257822643...
839  0.9862704278290618...
923  0.9862695993863645...
985  0.9862696835370853...
994  0.9862699609218271...
```

verify_six.py recomputes these using Fraction, checks strict comparison against U and checks the replay accounting. Length 1 is impossible. This proves exclusion for every length up to 1000 and for 493 additional lengths in 1001..1600. It is not a finite cutoff for all possible optimizers: arbitrarily large lengths remain unbounded.

#### Limitations

The numerical gap is 8.92693013e-7, reduced by about 7.2% from V14. The global optimum is not known exactly; finite attainment remains unresolved. The new four-band theorem localizes all optimal continuum profiles but does not reduce their support to precisely the four stated intervals. The upper result is still nonconstructive for integer covers, relying on the earlier V11/V13 rounding arguments. The proof and code have not received independent human review. The higher-resolution direct dual attempt and larger trust-region run did not yield a verified improvement. The remaining finite lengths beyond 1000 cannot be excluded merely by the present results.

References: V14 strong duality and quantitative repair, V13 continuum limit, V11 asymptotic rounding, V6 positional majorization; Myerson, Poon and Simpson, *Incongruent restricted disjoint covering systems*, Discrete Mathematics 309 (2009), 4428–4434; Emanuel, *Odd Incongruent Restricted Disjoint Covering Systems*, INTEGERS 12A (2012), A8.


## V16: exact rational bands

*Original source: V16 archive, `note.md`. Full archived text follows; historical statements are preserved.*

### V16 — Algebraic band boundaries, exact saturation, and a positional dual correction

Research note. The exact global infimum is not yet known. This note verifies two distinct new facts: (1) a universal lower bound of 0.98626867 for all finite IRDCS; (2) an exactly saturated four-band continuum cover with zero positional defect and zero exceptional mass. Its objective has a closed form, but it is not optimal. The interpretation of the continuum cover as an asymptotic integer family uses the inherited V11/V13 rounding theorem, which still needs independent expert review.

#### 1. New universal bound

For an IRDCS of any length,

$$
h\ge\frac{98626867}{100000000}
$$

The corrected continuum dual has value 0.9862686729035559... . The previous V15 asymptotic upper certificate (conditional on the rounding theorem) remains 0.986269472693013. Hence the current interval is [0.98626867, 0.986269472693013], of width 0.000000802693013. This improves the previous lower endpoint by 9e-8 (a roughly 10.1% reduction of the remaining gap), not a new optimum.

##### 1.1. Positional hinge correction

Use the V15 symmetric point weight w(t), t in [-1,1], and define phi_r(t)=max(|t|-r,0). For a rank-k progression t_i=s+(2i-k+1)d, put A_k=floor(k/2), B_k=floor(k^2/4). Pair the first and last, second and penultimate, and so forth. By the triangle inequality and nonnegativity of phi,

$$
\sum_i\phi_r(t_i)\ge\max(0,2B_kd-2A_kr)
$$

Indeed each symmetric pair with index i contributes at least |t_{k-1-i}-t_i|-2r, and summing the distances gives 2 B_k d. Therefore for alpha in R, lambda>=0,

$$
w_{\mathrm{new}}(t)=w(t)+\alpha-\lambda\phi_r(t)
$$

$$
M_{\mathrm{new},k}(d)\le M_k(d)+k\alpha-\lambda\max(0,2B_kd-2A_kr)
$$

$$
I_{\mathrm{new}}=I+\alpha-\frac{\lambda(1-r)^2}{2}
$$

Here I denotes the integral of the point weight in normalized [0,1] coordinates, or equivalently half its integral on [-1,1]. This is a two-parameter correction that directly couples the dual weight to the positional theorem; numerical tuning used the displayed envelope majorant. The selected exact parameters are alpha=31733/10^8, lambda=73299/10^8, r=319/2560. Round the new knot values upwards to the original denominator 10^10, then **recompute the actual envelope** (not the approximate tuning bound). The new point weight may be signed near the endpoints, which causes no issue because the finite covers are exact partitions. All arithmetic proof checks use rational or bounded exact integer operations.

The node verifier `irdcs_v14/nodes_shift.py` recomputes all rank-2 through rank-5 maxima at the arrangement nodes, uses chord interpolation of their upper envelope and the reciprocal chord error, then constructs a nonnegative rational PL penalty p. The separate `high_rank_shift.py` verifies all ranks 6..15 and proves the tail k>=16 via the old quadrature majorant. The background integral is I=0.9924761534390625 <1. The penalty integral is 0.006207480535506642... . The one-sided trapezoid correction from V14 bounds finite heft by V-Tplus/(8 n^2), where Tplus=18.812008448. This certifies all n>=28459. For smaller n `finite_shift.py` checks the direct penalty sum, stored exact discrete duals, or a cell-average discrete dual with exact recomputed penalties. The two initially unresolved lengths 249 and 290 are covered by newly computed and exactly verified discrete bounds 0.986278125 and 0.986278374. The completed replay reports 25703 direct, 104 stored, 2650 cell-average, 0 failures (28457 lengths 2..28458). Length 1 is impossible. The proof of the one-sided quadrature bound and the old high-rank quadrature argument are in the inherited packages.

#### 2. Exact algebraic bands of the two dual potentials

Let the minimal rank-specific envelope be M_k(d)=max_s sum_i w(s+(2i-k+1)d), where 0<=s<=min(1-(k-1)d,(k+1)d-1), 1/(k+1)<=d<=1/(k-1). Symmetry allows s>=0. A maximum in s occurs at a domain boundary or a knot of a summand. On each arrangement cell in d, every candidate s is affine, and each candidate weight sum is affine. All coefficients are rational. M_k is the upper hull of these affine functions. In particular any isolated zero of M_k(d)-1/d on an affine hull piece A+B d is a root of

$$
Bd^2+Ad-1=0
$$

`exact_bands.py` proves the complete positive support for k=2,3,4,5 by using exact arrangement-node maxima. On cells far from zero, a Lipschitz bound 2 k^2 max|w'|+(k+1)^2 or the reciprocal chord error certifies the sign. On all remaining cells the code recomputes the full list of feasible affine candidates at both endpoints. A common maximizing line gives the exact hull directly; otherwise the exact rational upper hull is computed and every piece's quadratic sign is checked. The crossing roots are bisected 80 times with exact rational sign tests. The high-rank verifiers exclude all k>=6. This is a complete sign certificate for each of the two *computed potentials*, not a claim that either potential is optimal.

Original V15 boundaries (displayed rounded, see exact JSON and execution logs for isolating intervals and polynomials):

| k | lower | upper |
|---|---|---|
|2|0.395410035172333|0.613401218399664|
|3|0.288885665331596|0.393384376125852|
|4|0.246427766316225|0.283588221894793|
|5|0.198998493159244|0.218906127782355|

New V16 boundaries:

| k | lower | upper |
|---|---|---|
|2|0.395237430502871|0.613282876803398|
|3|0.288704426586085|0.393359374698744|
|4|0.246212856481639|0.283550887312118|
|5|0.198814491794500|0.218936349010398|

For the exact minimal penalty p(d)=max(0,max_k M_k(d)-1/d), equality of a feasible primal measure and dual value implies (by the V15 nonnegative deficit identity) that c=0, there is no high-rank mass, and each band is completely filled by its corresponding rank. Other ranks have strictly negative envelope there; outside the union every rank has negative envelope except finitely many endpoints, which have zero modulus mass by domination by Lebesgue measure. Thus such an equality would imply sum k(b_k-a_k)=1. The exact algebraic intervals give instead 0.99765849426725528047772569... for V15 and 1.00001714634043642237058922... for V16. Neither profile is a feasible saturated primal. The correction substantially reduces the mass discrepancy, but it does not produce a matching dual. The new profile also violates the necessary positional inequality if filled exactly, as explained below. The dual optimum is not attained by these potentials; this does not exclude other piecewise-linear potentials or a smooth optimal potential.

#### 3. Exact endpoint identities for a saturated four-band cover

Suppose a continuum cover has no uniform background, uses only ranks 2..5, and has rank-k modulus marginal 1_[a_k,b_k] dd. Define A_k=floor(k/2), B_k=floor(k^2/4), Q=sum A_k(b_k-a_k). Integration of the point-marginal equality gives

$$
\sum_k k(b_k-a_k)=1
$$

The lower paired endpoints of all progressions form a submeasure of Lebesgue measure of mass Q, and so do the upper endpoints. Their first moments differ by at most Q(1-Q): the minimum first moment of such a submeasure is Q^2/2 (fill [0,Q]) and the maximum is Q-Q^2/2 (fill [1-Q,1]). The difference of their moments is exactly the sum of symmetric pair distances,

$$
M=\frac12\sum_k B_k(b_k^2-a_k^2)\le Q(1-Q)
$$

Equality holds precisely when all lower endpoints fill [0,Q], all upper endpoints fill [1-Q,1], and the middle points of odd ranks fill [Q,1-Q], up to null sets. In particular the V16 saturated dual profile has defect Q(1-Q)-M = -0.0000026634243396678954..., another exact obstruction. The V15 defect was +0.0003816777270194739... .

If a saturated four-band cover exists, its cost depends **only on its endpoints**:

$$
C=\sum_k\log\frac{b_k}{a_k}=\log\left(\prod_k\frac{b_k}{a_k}\right)
$$

A true exact solution of the four-band hypothesis must satisfy the mass equation, the positional inequality (equality if zero defect is established), complete realizability of the point projections, and a matching feasible dual. Endpoint roots alone are insufficient. If those endpoints are algebraic and the global infimum is shown equal to this nonzero logarithm, the Lindemann theorem implies the infimum is transcendental, and hence is not attained by any finite IRDCS (every finite heft is rational). This is conditional, not a proof of nonattainment for the unknown optimum.

#### 4. A genuinely exact four-band continuum cover

The new feasible certificate has rational endpoints of common denominator B=960:

| rank | a_k B | b_k B | width B |
|---|---:|---:|---:|
|2|380|590|210|
|3|276|376|100|
|4|237|272|35|
|5|191|211|20|

Their point mass is 2*210+3*100+4*35+5*20=960. Their pair mass is Q=(210+100+2*35+2*20)/960=7/16. The exact moment equation holds: sum B_k((b_k B)^2-(a_k B)^2)=2*420*540=453600. The four bands are disjoint. Both modulus and point constraints are satisfied exactly, not just approximately. The measure consists of 816 positive rational segment orbits. Each is the uniform measure of mass z/960 along a segment with rational endpoints (A,M)/960 and (a,m)/960, divided equally between it and its reflection. A projection of that segment to a point or modulus interval of scaled length L has constant density z/L (or z/(2L) for each orbit member). Every point cell has density exactly 1, every modulus cell in the designated band has density exactly 1 for its specified rank, and every other modulus cell has density zero. There is no background mass and no rank outside 2..5. The segment endpoints satisfy the progression polygon inequalities and the lower/middle/upper zone constraints; midpoint inequalities are strict for the progression polygon, so the measure represents full progressions almost everywhere.

The independent standard-library verifier `verify_four_bands.py` uses rational difference arrays, tests each rank-specific modulus marginal (not only their sum), all 960 point cells, and the zero-defect identity. It gives the exact cost

$$
C_4=\log\frac{159148016}{59345037}
$$

$$
0.986466192442380950468254181425\le C_4
$$

$$
C_4\le0.986466192442380950468254181426
$$

The logarithm comparison uses the rational series log(b/a)=2 sum_{j>=0} t^(2j+1)/(2j+1), t=(b-a)/(b+a), with a geometric remainder bound. The cost is higher than the best V15 upper certificate; this is a structural existence result, not a numerical upper-bound improvement.

Discovery: for integer scaled widths w_k, mass fixes w_2 and the zero-defect moment condition is linear in the left endpoints. `enumerate_bands.py` enumerates nearby integer solutions to these two identities. `band_feas.py` searches for a nonnegative segment packing supported on the four bands and the zero-defect zones. The first 432-column floating solution failed exact reconstruction; it was not accepted. The enlarged support (`band_recover.py`) solved all point and used modulus cells as equalities. Exact GMP sparse elimination of the 842 selected basis variables recovered a nonnegative solution (26 zero variables, 816 positive). `verify_four_bands.py` independently checked the resulting rational certificate. Higher-resolution trials were incomplete or failed their feasibility tolerance; no claims about those profiles are made.

#### 5. Asymptotic family matching this feasible profile (conditional on V13 rounding)

The inherited V13 rounding construction can preserve the rank-specific modulus profile in the limit, not just upper-bound its cost. Here are the details for this fixed finite-rank measure. Smooth and discretize it as in V13, with L1 marginal errors tending to zero. The deletion, auxiliary mixing, spectral correction and reservoir steps can be chosen to change the normalized row mass by an arbitrarily small amount. In the V11 Section 1.5 budget-slot matching construction, partition the available rows into finitely many bins by **both rank and normalized modulus**, rather than modulus alone. For each bin use the same slot number ceil(S_i+gamma n), where S_i is its fractional row mass. The bounded-rank matching theorem and weighted-codegree proof are unchanged. Hence the normalized number of selected classes in each bin is at most its target mass plus a quantity tending to zero. Absorption changes only an arbitrarily small fraction of classes.

All rows in this application have a fixed uniform rank bound (original ranks <=5, auxiliary band m>=n/10, repair band m>=n/3, and reservoir pairs/triples). Thus the weighted sum of bin masses by rank is exactly 1 for the final cover, as it is for the target measure. Upper bounds for every bin imply lower bounds as well: any bin deficit of fixed positive size would force a compensating excess in some other bin. More precisely, the total rank-weighted deficits equal the total rank-weighted excesses, which tend to zero. Refining bins and taking a diagonal sequence of increasing lengths gives weak convergence of each empirical rank-specific modulus measure to its prescribed filled band, with all other rank masses tending to zero. All moduli in this construction are bounded below by a fixed positive multiple of n, since the four bands, auxiliary and repair bands, and absorbing gadget moduli have that property. Therefore the reciprocal objective is continuous and the integer-cover heft converges to C_4. Positional defect divided by n^2 also tends to zero by the same convergence. This gives an existence family matching the exact profile, not a family matching the unknown optimum, and does not provide an explicit list of finite residues or effective threshold length. It relies on the V11/V13 rounding proof and Kahn's weighted matching theorem; the arithmetic verification alone does not establish this analytical step.

#### 6. Reproduction

Run in the package root:

```
python verify_four_bands.py
python exact_bands.py
python exact_bands.py moment_shift.json rankmax_shift.npz
cd irdcs_v14
PYTHONPATH=../irdcs_v12 python nodes_shift.py moment_shift.json
python finite_shift.py v16_dual.json 0.98626867
```

The exact band and lower-bound verifiers use NumPy for bounded integer vectorization of the arrangement candidates; the independent saturated-profile verifier requires only Python's standard library. The supplied V15 archive contains the previous full proof chain and initial node arrays. The lower-bound certificate is unconditional given the stated and executed finite/analytical checks; the asymptotic interpretation remains conditional on the inherited rounding theorem pending expert review.

#### 7. Remaining obstacle

The exact optimal endpoints have not been determined. Saturation, zero positional defect, and absence of exceptional mass have been demonstrated simultaneously for a feasible continuum cover, not for the optimizer. The current two dual envelopes cannot match a saturated primal, as witnessed by exact mass/position defects. One must still find a dual whose equality set supports the full point marginal and matches a feasible primal; and distinguish the asymptotic optimum from a possible exceptional finite minimizer. No claim of global optimality, finite attainment or historical priority is made.


## V17: original isolated algebraic candidate

*Original source: V17 archive, `note.md`. Full archived text follows; historical statements are preserved.*

### An isolated algebraic candidate for the IRDCS infimum

#### Status

The universal lower bound is 0.98626919. The asymptotic lower bound is 0.98626919248130. Both follow from an explicit rational piecewise-quadratic weight and exact envelope and finite checks. The inherited upper bound 0.986269472693013 is conditional on the V11–V14 rounding and repair theorems. A separate verified finite construction of length 146 gives the unconditional upper bound 0.9865161837964590668... . The candidate below is exactly specified but has not been proved to be feasible or optimal.

#### 1. Algebraic candidate

Write the four saturated modulus bands as [a,b], [c,d], [e,f], [g,h], for ranks 2,3,4,5 respectively. Rank is the number of interval points in a full congruence. Split the rank-2 band at u and v. Define the folded point coordinate t=|2x-1| and six internal zone boundaries

$$
r=d-c+h-g,\qquad l=r+b-v
$$

$$
i=l+2(f-e),\qquad j=i+v-u
$$

$$
o=j+2(u-a)+2(h-g),\qquad z=1-b+v
$$

Let X=(a,b,c,d,e,f,g,h,u,v). The six necessary constraints E(X)=0 of the proposed seven-zone model are

$$
E_1=2(b-a)+3(d-c)+4(f-e)+5(h-g)-1
$$

$$
E_2=2v-r-z
$$

$$
E_3=\frac{i^2-l^2}{2}-(f^2-e^2)
$$

$$
E_4=\frac{o^2-j^2}{2}-(u^2-a^2)-2(h^2-g^2)
$$

$$
\begin{aligned}
E_5={}&\frac{z^2-o^2}{2}-\frac{3v^2-3u^2}{2}+(j+u)(v-u)\\
&-2(d^2-c^2)-3(f^2-e^2)-4(h^2-g^2)
\end{aligned}
$$

$$
\begin{aligned}
E_6={}&\frac{z^3-o^3-i^3+l^3-2r^3}{3}\\
&-\frac{8(d^3-c^3)+16(f^3-e^3)+32(h^3-g^3)}{3}\\
&-\frac{(3v-j-u)^3-(2u-j)^3}{9}
\end{aligned}
$$

Set F(X)=log(b/a)+log(d/c)+log(f/e)+log(h/g). The stationary system consists of E=0 and grad F=J_E^T lambda. Clear denominators in each of the first eight gradient equations by multiplying by the corresponding positive endpoint. This is a system of 16 polynomials over the rationals in X and six multipliers. `root.json` specifies the rational center of a box of radius 10^-40 in every coordinate. `certify_root.py` proves there is a unique root in this box. The proof uses a rational approximation M of the inverse Jacobian at the center X0 (including multipliers). It verifies ||I-M J_G||_infinity < 2.264e-34 throughout the box and ||M G(X0)||_infinity < 3.04e-70. Hence Z -> Z-MG(Z) maps the closed box strictly into itself and is a contraction. M is nonsingular since M J_G(X0) is within norm 1 of the identity. Its fixed point is exactly a root. All inequalities are evaluated with Fraction intervals; numerical inverse computation only proposes M. The isolated root has algebraic coordinates (a singleton semialgebraic set defined over Q consists of real algebraic numbers).

Define H_* to be F at this isolated root. Exact logarithm intervals computed by the atanh series give

$$
0.98626919248130224684213058411849<H_*
$$

$$
H_*<0.98626919248130224684213058411850
$$

It is a transcendental number: exp(H_*) is positive algebraic and different from 1. If this candidate is proved to be the global infimum, finite attainment will be impossible because finite heft is rational. No such optimality theorem is claimed here.

#### 2. Exact remaining feasibility problem

Use centered coordinates [-1,1] and let s>=0 be the absolute midpoint of a progression of spacing 2d. Reflection of each progression is given equal weight, so folded point density must be one on [0,1]. For rank 2, the folded endpoints are d-s,d+s; for rank 3 they are s,2d-s,2d+s; rank 4 has d-s,d+s,3d-s,3d+s; rank 5 has s,2d-s,2d+s,4d-s,4d+s. All use the full-progression inequalities 0<=s<=min(1-(k-1)d,(k+1)d-1), together with the zone restrictions below.

The proposed high rank-2 branch d in [v,b] has folded endpoints d+r-v and d+z-v. This assignment is forced if the two endpoint marginals fill [r,l] and [z,1]. Indeed the three shifted variables X,Y,D each have uniform marginal on [0,b-v] and X+Y=2D (by E2). Therefore E[(X-Y)^2]=2E[X^2+Y^2]-4E[D^2]=0. The proposed middle rank-2 branch d in [u,v] has endpoints j+u-d and 3d-j-u, as supplied by the stationary maximum of the quadratic weight on those zones. Its inner projection fills [i,j] and its outer projection has density 1/3 on [2u-j,3v-j-u].

Write mu2, mu3, mu4, mu5 for the remaining nonnegative joint measures in (d,s) with d-marginals Lebesgue on [a,u],[c,d_endpoint],[e,f],[g,h], respectively. For clarity d_endpoint means the right endpoint of the rank-3 band, not the integration variable. Their required point-marginal equations are

- (s)_*mu3 + (s)_*mu5 = Lebesgue restricted to [0,r].
- (d-s)_*mu4 + (d+s)_*mu4 = Lebesgue restricted to [l,i].
- sum of (d±s)_*mu2 and (2d±s)_*mu5 = Lebesgue restricted to [j,o].
- sum of (2d±s)_*mu3, (3d±s)_*mu4 and (4d±s)_*mu5 = Lebesgue restricted to [o,z], minus (1/3) Lebesgue restricted to [2u-j,3v-j-u].

Here the notation L_*mu means the pushforward of mu by L; ± means sum over both signs. The zone restrictions require each displayed image to lie within its designated zone almost everywhere, and full-progression inequalities must also hold. These four equalities and fixed modulus marginals would realize the candidate exactly; all other point zones are filled by the two deterministic rank-2 branches. E1–E6 are obtained by integrating masses, first moments, and the difference of second moments of these equations. In E6 the unknown s^2 contributions cancel because rank 4 contributes equally to inner and outer moments and rank 3/5 contribute equally after subtracting twice the central moment. These moment identities are necessary, not sufficient for the existence of the four joint measures. No exact solution to this measure feasibility system has been obtained.

#### 3. Independently rational dual certificate

`exact_analytic.json` gives the rational knots and coefficients of a continuous even piecewise quadratic w on [-1,1]. Let I=integral_0^1 w. Let Q(d) be the piecewise quadratic envelope on the six active pieces stored in that file. Set p0(d)=Q(d)-1/d on these pieces, and zero otherwise. The verifier proves that p0+eps (with eps=10^-16) dominates the necessary excess sum w-1/d for ranks 2..40, and p0>=-eps. Consequently a nonnegative penalty p=max(0,p0)+eps is valid, and its integral is at most integral p0+2eps. For larger ranks use the midpoint quadrature estimate from the total variation of w', with endpoint correction. The verifier reports a normalized bound below 0.994306<1 for all k>=41, and I<1. The certificate is therefore valid also for the uniform background term of the continuum problem.

For fixed rank k, partition the (d,s) region by all knot-crossing lines s=±t_j-(2i-k+1)d and its boundary lines. Along each vertical slice of a cell the sum is quadratic in s, so its maximum is at an endpoint or the stationary point (when the quadratic coefficient is negative). Their values are quadratic polynomials in d. Each is compared exactly to the chosen envelope, or to 1/d off the active bands after multiplication by d. Cubic signs are checked with rational Bernstein bounds and subdivision. All 10,201 candidate pieces pass. Integration of the rational quadratics and the rational lower logarithm series proves

$$
I-\int p_0-2\varepsilon>0.98626919248130
$$

For any integer cover, scale points by t_x=-1+2(x-1+u_shift)/n and integrate the shift from 0 to 1. Distinct moduli give h >= I -(1/n) sum_{m=1}^{n-1}p(m/n). A continuous endpoint-corrected version of p0 has derivative variation at most 35.483632; the trapezoidal rule error is at most TV/(8n^2). The correction is bounded by 2eps. This proves h>=0.98626919 for n>=42281, as checked by exact rational arithmetic. The same dual inequalities imply the continuum lower bound directly.

#### 4. All smaller lengths checked

For n=2,...,42280, `finite_analytic.py` applies the explicit rational penalty with upward fixed-point rounding and the cell-average weights with downward rounding. It uses exact integer reductions with int64 overflow bounds. The direct envelope excludes 39,345 lengths, inherited discrete rational certificates exclude 100, and recomputed discrete residue maxima exclude another 2,633. The remaining 201 lengths proceed to the next stage. `cardinality.py` uses exact integer dynamic programming over each distinct modulus and its two possible ranks, subject to the total point count n. Only 48 lengths survive. `profilecheck.py` enumerates all rank profiles within the exact cost budget, discarding those violating the positional bound sum floor(k^2/4)m <= Q(n-Q) (Q=sum floor(k/2)), those whose rational heft is already at least the threshold, or those whose maximal point weight is below the required total. Every surviving profile is eliminated. The final failure list is empty. n=1 admits no class with two points. Thus the bound holds universally, without using any continuum rounding theorem.

The upper certificate from V15 was replayed exactly. Its integer interpretation remains conditional on the inherited rounding and repair proofs. The new restricted 7680-resolution search reached its solver time limit without an improved feasible certificate. This is not a failure of the candidate, but it does not establish its feasibility either. Independent mathematical review of all new theorems remains advisable.

#### 5. Additional feasibility experiments

The new algebraic contact-marginal formulation was tested directly. At subdivisions 3 and 5, a finite segment model using affine forms in the independent endpoint variables produced 8,373 and 67,916 candidate edges respectively. Both numerical LPs were infeasible. This excludes neither general measures nor other segment supports. A coarser outer relaxation using projected cell masses at 50 subdivisions (20,732 columns, 402 constraints) was numerically feasible to residual 7.15e-16; this is only a necessary-condition test. A piecewise-constant density on 1,367 clipped polygons with a positive baseline had best maximum marginal discrepancy about 0.06086; it is not an exact realization. A larger dominated-density LP timed out. A numerical normalized contact Gram matrix exhibited eight near-zero modes and a ninth eigenvalue near 0.305, suggesting a potential repair argument on the complement of the moment modes, but no rigorous spectral bound or contact-preserving repair certificate has been established. Scripts and logs are included as exploratory material, not proof components.

The exact algebraic value H_* is a candidate, not an upper bound and not a proved lower bound at its full precision. The rational asymptotic certificate is strictly weaker by about 2e-16. To establish equality at H_* one must certify the exact limiting algebraic dual, exhibit a matching primal measure, and exclude all finite lengths from beating H_*. The numerical proximity of the certified lower value to H_* cannot replace these steps.


## V21: parity certificates and super-geometric exclusion

*Original source: V21 archive, `irdcs_v21/note.md`. Full archived text follows; historical statements are preserved.*

### V21: Odd-parity certificates for super-geometric finite exclusion

**Status.** This note extends the exact finite exclusion of V20 from $10^{27}$ to $10^{250}$. It uses the previously established algebraic dual, finite rigidity theorem and small-length exclusion, all supplied in `prior_v20.zip`. The upper bound and convergence continue to depend on the inherited positive-feasibility and asymptotic rounding theorems; these have not received independent specialist review. Exact global equality is **not** claimed.

Let $H_n$ denote minimum heft at interval length $n$, $H_{\inf}=\inf_n H_n$, and

$$
H_* = \log\frac{bdfh}{aceg},
\qquad X=(a,b,c,d,e,f,g,h),
$$

with the endpoints defined by the exact stationary equations in V19/V20. The new result is

$$
H_n>H_* \quad (1\le n\le 10^{250}),
\qquad H_{\inf}>H_*-4\cdot10^{-501}.
$$

With the inherited upper bound, $H_{\inf}\le H_*$, and both ends of this interval round to the same value at 499 decimal places, recorded in `rounded_499.txt`. This conclusion is a finite-width bound, not an equality.

#### 1. The necessary arithmetic conditions

V20 proves that any cover below $H_*$ of length $n\ge4001$ has four contiguous integer modulus bands, ranks 2 through 5, and zero positional defect. Put $q=(2L_2-1,2U_2+1,\ldots,2L_5-1,2U_5+1)$, so all eight entries are odd. Define

$$
K=(-2,2,-3,3,-4,4,-5,5)
$$

$$
A=(-1,1,-1,1,-2,2,-2,2)
$$

$$
B=(-1,1,-2,2,-4,4,-6,6)
$$

Writing $Q(x)=A\cdot x$, $P(x)=\tfrac12\sum_iB_i x_i^2-Q(x)(1-Q(x))$, and $F(x)=\log(x_2/x_1)+\cdots+\log(x_8/x_7)$ with one-based indices, the inherited necessary conditions are

$$
K\cdot q=2n,\quad K\cdot X=1,\quad P(X)=0,
\quad e=q-2nX,
$$

$$
\|e\|_1<9.6,\quad |e_i|<2.6,\quad \|e\|_2^2<13.76,
\quad |A\cdot e|^2<8/3,
$$

$$
|\nabla P(X)\cdot e|<23/n,\qquad |\nabla F(X)\cdot e|<100/n.
$$

These inequalities follow from the exact dual slack budget, positional equality, and midpoint reciprocal-sum estimates proved in V19/V20. They do not require the asymptotic rounding theorem. V20 also proves $H_n>H_*-2/(5n^2)$ for all $n\ge4001$.

#### 2. A certificate that needs no lattice enumeration

Fix a range $N\le n\le U$, and let $X_0$ be a rational enclosure center for $X$, with coordinate error at most $R=10^{-550}$. Set $g_P=\nabla P(X_0)$, $g_F=\nabla F(X_0)$, and $e_0=q-(K\cdot q)X_0$. Define the rational linear map

$$
v(q)=\left(\frac{K\cdot q}{2U},\frac{e_0}{4},\frac{N}{24}g_P\cdot e_0,
\frac{N}{101}g_F\cdot e_0,\frac{A\cdot e_0}{2}\right).
$$

All hypothetical finite improvements in this range satisfy $\|v(q)\|_2^2<5$. Indeed, the first coordinate is at most 1; the squared sum of the next eight is less than $14/16$; the next two coordinates have absolute value less than 1; the final one has absolute value less than $5/6$. The true-to-center coordinate error is at most $2UR$; the two linear-form errors are at most $(128U+600)R$ and $(96U+300)R$, respectively, by the V20 bounds on gradients. Multiplication by $N\le U\le10^{250}$ leaves both errors below 0.001. `verify_wide.py` checks the root transfer margins with rational arithmetic.

Let $M$ be the matrix whose eight rows are the images of the eight standard basis vectors under this linear map, and put $G=MM^{\mathsf T}$, a rational $8\times8$ Gram matrix. Thus $q^{\mathsf T}Gq=\|v(q)\|^2$.

**Odd-parity exclusion lemma.** If there is an integer vector $\ell\in\mathbb Z^8$ such that

$$
\sum_i\ell_i\equiv1\pmod2,\qquad G-5\ell\ell^{\mathsf T}\succ0,
$$

then the entire range $[N,U]$ contains no improvement. In fact $\ell\cdot q$ is an odd integer, so

$$
5>q^{\mathsf T}Gq>5(\ell\cdot q)^2\ge5,
$$

which is impossible. No lattice-point enumeration, search over modulus profiles, or residue-placement search is necessary in the verifier. Equivalently, if $G$ is positive definite, it suffices to check $\ell^{\mathsf T}G^{-1}\ell<1/5$, by the rank-one update identity (or Cauchy--Schwarz in the $G$-inner product).

#### 3. Executed computation

`refine_root.py` proposes a 570-digit rational center. `certify_root.py` independently checks a Banach contraction on the radius-$10^{-550}$ box, exactly evaluates the polynomial and Jacobian intervals, and checks that this box lies inside the previously isolated radius-$10^{-60}$ box. Thus this is the same algebraic root, not a numerically nearby stationary point. The numerical inverse Jacobian is only a proposal; all acceptance inequalities are rational. The logarithm is enclosed using directed integer rounding in its atanh series and a rigorously bounded geometric tail. The common rounding at 499 places is verified directly with rational numbers.

`wide_lattice.py` uses high-precision Gram LLL in the dual quadratic form $G^{-1}$ solely to propose integer vectors with odd coefficient sum. It tries the upper endpoint $U=\lfloor N^{7/4}\rfloor$, reducing the range if the candidate is too long. No correctness property of the approximate LLL calculation is assumed. The proposed vector is tested by exact rational linear algebra.

The five successive blocks in `wide_certificate.json` cover $(10^{27},10^{250}]$ with no gaps. The discovery log reports the following approximate dual squared norms; the proof uses the exact comparison with 1/5, not these decimal renderings.

| Block | Digits in upper endpoint | Dual squared norm (approx.) |
|---:|---:|---:|
| 1 | 38 | 0.00284349319 |
| 2 | 52 | 0.0000707399723 |
| 3 | 90 | 0.0318233068 |
| 4 | 157 | 0.000168849380 |
| 5 | 251 | 1.06230275e-14 |

`verify_wide.py` is an independent standard-library-only implementation. Instead of computing the dual norm using an inverse, it verifies positive definiteness of $G-5\ell\ell^{\mathsf T}$ by exact Schur complements. All 40 rational pivots are strictly positive. It checks the parity and contiguity of every block and the necessary root transfer bounds. The executed verification returns:

```
PASS block 28 to 38 digits; 8 positive rational pivots; odd coefficient sum
PASS block 38 to 52 digits; 8 positive rational pivots; odd coefficient sum
PASS block 52 to 90 digits; 8 positive rational pivots; odd coefficient sum
PASS block 90 to 157 digits; 8 positive rational pivots; odd coefficient sum
PASS block 157 to 251 digits; 8 positive rational pivots; odd coefficient sum
PASS independent verification: all 5 blocks cover (10^27, 10^250] with no gaps.
```

V20 covers all lengths through $10^{27}$. For larger lengths than the present exclusion, the inherited universal bound gives $H_n>H_*-2/(5n^2)$. The stated lower bound follows. To see the strict inequality for the infimum, use $n\ge10^{250}+1$ in the denominator, which supplies a common strictly stronger lower bound.

#### 4. A new analytical restriction on infinite exceptional sequences

The endpoint equations yield an additional exact rational relation. Define

$$
R_0=(4,0,6,-6,5,-7,10,-10).
$$

Then $R_0\cdot X=0$, since it equals $-2E_1+2E_2+E_3/(f-e)$ with the V19 equations. The division is valid since $f>e$. This is a true rational identity, not a numerically discovered relation accepted on tolerance. Its coefficient sum is even, so it does not by itself contradict odd endpoint integers.

Define two algebraic homogeneous linear forms by their coefficient rows

$$
\alpha=\nabla P(X)-Q(X)K,\qquad \beta=\nabla F(X).
$$

Here $\nabla P(X)\cdot X=Q(X)$ follows from $P(X)=0$, and $\nabla F(X)\cdot X=0$. Thus $\alpha\cdot q=\nabla P(X)\cdot e$ and $\beta\cdot q=\nabla F(X)\cdot e$. The exact interval check `verify_rank.py` proves that the minor of the three rows $R_0,\alpha,\beta$ using coordinates 2, 5 and 8 (one-based) lies strictly between 0.51 and 0.52. In particular $\alpha,\beta$ remain linearly independent on the rational hyperplane $R_0^\perp$.

**Proposition (all-scale restriction).** If there are infinitely many candidate endpoint vectors satisfying the V20 necessary conditions, then $X$ has a second rational linear relation independent of $R_0$. More precisely, if $S_{\min}$ is the smallest rational linear subspace containing $X$, then the restrictions of $\alpha$ and $\beta$ to $S_{\min}$ must be linearly dependent.

*Proof.* Suppose the restrictions are independent and there are infinitely many candidate vectors. For each fixed length the number of possibilities is finite, so an infinite sequence has unbounded $n$ and $q/(2n)\to X$. Choose a rational linear subspace $S\subseteq\mathbb R^8$ of least dimension containing infinitely many such vectors. Then $X\in S$, and hence $S_{\min}\subseteq S$. The two restrictions on $S$ are independent. If $s=\dim S$, the space of linear forms on $S$ vanishing on $X$ has dimension $s-1$. The forms $e_i(q)=q_i-X_i(K\cdot q)$ span that space; indeed the linear projection $q\mapsto q-X(K\cdot q)$ has kernel $\mathbb R X$. Extend $\alpha,\beta$ to a basis of that space by choosing $s-3$ of these error-coordinate forms. Together with $K$, they give $s$ independent algebraic linear forms on $S$. Their product in absolute value on candidate vectors is $O(n\cdot n^{-1}\cdot n^{-1})=O(n^{-1})$, using the bounded errors. In an integral lattice basis of $S\cap\mathbb Z^8$, the coordinate height is comparable to $n$, so for sufficiently large height this is within the Subspace Theorem inequality with exponent $1/2$. Schmidt's Subspace Theorem puts all these vectors in finitely many proper rational linear subspaces of $S$. At least one contains infinitely many candidates, contradicting minimality. Therefore independence on $S_{\min}$ is impossible for an infinite family. If the only rational relation were $R_0$, then $S_{\min}=R_0^\perp$, on which independence has just been certified. This proves the proposition. $\square$

The proposition does **not** prove that $R_0$ is the only rational relation. Neither does it furnish an explicit cutoff for a finite set of exceptional vectors: the general Subspace Theorem is ineffective with respect to the heights of exceptional rational subspaces. Even establishing finiteness would not exclude a single vector above $10^{250}$. It is important not to infer global equality from these facts.

References for the Subspace Theorem: W. M. Schmidt (1972); J.-H. Evertse, exposition at https://pub.math.leidenuniv.nl/~evertsejh/mahler-gn-17.pdf ; E. Bombieri and W. Gubler, *Heights in Diophantine Geometry*, chapter on the Subspace Theorem (including the ineffectivity discussion), https://www.cambridge.org/core/books/abs/heights-in-diophantine-geometry/subspace-theorem/CB771E73E324D62BA7A760E2FE6EDFDC . The theorem is used only for the new qualitative proposition, not the numerical exclusion.

#### 5. Remaining obstruction

The precise obstacle is still an all-length exclusion of candidate finite covers. The odd-parity certificate lemma proves each of the five enormous bounded ranges, but does not guarantee such a certificate at every later scale. The new rational-subspace proposition restricts possible infinite families but neither supplies an effective cutoff nor eliminates all finite exceptions. In particular, even if $H_*$ is the exact asymptotic optimum (the inherited rounding theorem remains a dependency), global equality and nonattainment remain unproved. No claim of historical priority or independent human review is made.

# Part VI — Reproduction instructions and source archive index

The commands here are preserved from the original archives. Extract each named archive and any nested `prior_*.zip` as required, run from the specified directory, and install listed libraries. The archived logs are historical execution records, not evidence that every program was rerun for this compilation.


## Exact-infimum reproduction instructions

*Original source: V22 archive, `README.md`. Full archived text follows; historical statements are preserved.*

### Exact global infimum

Read `note.md` for the theorem, algebraic definition and complete new all-length proof. The new proof excludes every hypothetical improvement at n >= 10^20 by a seven-zone sorting argument followed by an odd/even dichotomy. V20 already excludes n <= 10^27. Thus no finite length is left unaddressed. The inherited positive continuum certificate and rounding theorem supply the matching upper bound.

New rational checks (Python standard library):

    python verify_zones.py
    python verify_polygons.py

The two executed logs accompany the scripts. The first checks rational vertical cells, the second checks clipped polygons and their edges/interior stationary points. They share the algebraic data but independently implement the classification geometry. `root.json` is the certified V19 root center; replay the prior root and symbolic certificates for its proof.

`prior_v20.zip` contains the exact finite exclusion and its nested V19/V18 packages. Those include the earlier positive-measure and rounding arguments. Follow their READMEs to reproduce the checks. V21 is unnecessary. The earlier finite lattice range was deliberately reused rather than rerunning the whole chain for this release. The new verification was rerun on the final scripts.

This is a computer-assisted mathematical proof, not a proof-assistant formalization or an independently refereed paper. The existence of arbitrarily close finite covers uses the inherited nonconstructive rounding theorem. No finite optimizer can attain the transcendental infimum.


## Supremum reproduction instructions

*Original source: Supremum V1 archive, `README.md`. Full archived text follows; historical statements are preserved.*

### Supremum — exact rational certificates

Run `python verify_upper_tight.py` and `python verify_lower.py` in this directory. The first takes longer because it checks the exceptional finite lengths explicitly. Both require only Python's standard library. `note_max.md` gives the mathematical proof, including the proposed bidirectional rounding modification. The new upper bound 1.0823 does not require the prior rounding proof; the lower bound for integer covers does. The 712-orbit continuous construction is exactly feasible. No global optimum is claimed.


## V20 reproduction README

*Original source: V20 archive, `README.md`. Full archived text follows; historical statements are preserved.*

### V20 reproduction

Read `note.md` first. The new finite exclusion uses the previous exact algebraic dual and rigidity theorem; the full inherited V19 package is included as `prior_v19.zip`. Global equality is not claimed.

Independent lattice enumeration (standard library only):

    python verify_lattice.py certificate_small.json certificate_large.json
    python verify_profiles.py cross_profiles.txt

The independent enumeration returns five profiles, all excluded by the second command. It checks all 79 blocks, including the complete range from 4001 to 10^27. The small lengths 1..4000 and the band-gap/hinge and higher-rank checks are in V19.

To regenerate lattice basis certificates (SymPy):

    python lattice_scan.py 4001 100000000 certificate_small.json
    python lattice_scan.py 100000001 1000000000000000000000000000 certificate_large.json

To replay the root and exact dual-value checks (SymPy, mpmath):

    python certify_root_tight.py
    python exact_dual_value.py

The dual-value identity is independent of primal feasibility and rounding. The inherited V18/V11–V13 proofs are needed only for the upper bound and convergence statements. No new human peer review is implied.


## V19 reproduction README

*Original source: V19 archive, `irdcs_v19/README.md`. Full archived text follows; historical statements are preserved.*

### V19: exact asymptotic optimum; finite exclusions through 100,000,000

Read `note.md` first. The exact asymptotic claim uses the inherited V18 positive-feasibility and V11–V13 integer rounding arguments in `prior_v18.zip`. It is not a claim of the exact global infimum.

Reproduce the new checks (Python 3, SymPy, mpmath; NumPy for small-length search; C++17 compiler with int128 support):

```
python certify_root_tight.py
python exact_dual.py
python high_rank_gap4000.py
python hinge1000.py
python scan64_constants.py
python make_scan64_header.py
g++ -O3 -std=c++17 scan64.cpp -o scan64
./scan64 4001 10000000 > scan64_10m.txt
./scan64 10000001 100000000 > scan64_100m.txt
python verify_profiles.py scan64_10m.txt scan64_100m.txt
cd finite
python finite_analytic.py 0.986269192481303
python cardinality.py 0.986269192481303
python profilecheck.py 0.986269192481303
```

For a second, decimal fixed-point scan through 10 million, run `python band_gap1000.py`, `python make_scan_header.py`, compile `exact_scan.cpp`, and run `./exact_scan 4001 10000000`. The two exact fixed-point implementations agree on all nine surviving profiles. The 100-million scan uses the faster binary-scale integer implementation. The archived V18 package contains its own reproduction instructions for the positive primal and inherited rounding theorems. No approximate solver output is used as a proof of finite exclusion.


## V18 reproduction README

*Original source: V18 archive, `README.md`. Full archived text follows; historical statements are preserved.*

### IRDCS V18: exact candidate feasibility

Read `note.md` and `prior_candidate.md` first. The proof uses the inherited continuum interpretation, with the integer rounding theorem explicitly conditional on its correctness. No claim of global exact optimality is made.

Run from this directory:

```sh
python certify_root_tight.py       # sympy, mpmath; exact 10^-60 root isolation
python verify_kernel.py             # sympy; exact kernel and compatibility
OPENBLAS_NUM_THREADS=2 python certify_spectral.py  # numpy, scipy, sympy; exact-error PSD check
python verify_transfer.py           # standard library; exact scalar transfer bounds
g++ -O3 -std=c++17 verify_density.cpp -lgmpxx -lgmp -o verify_density
./verify_density density_exact.txt  # exact polynomial projection check, can take several minutes
python high_precision_dual.py       # standard library; independent exact lower certificate
```

The input to the density check is already included; the discovery scripts are not necessary for verification. The C++ program uses signed 64-bit coordinates, 128-bit clipping intermediates and GMP integers/rationals. Use a 64-bit Linux system with `long` 64 bits and a compiler supporting `__int128`. Do not compile with NDEBUG, which disables assertions. The spectral verifier assumes IEEE binary64 and ordinary accurate BLAS dot products (integer dot products below 2^52 are exact).

Inherited proofs are included for context. The V17 finite universal lower bound remains 0.98626919; exact asymptotic dual attainment and exceptional finite lengths remain unresolved.


## V17 reproduction README

*Original source: V17 archive, `README.md`. Full archived text follows; historical statements are preserved.*

### V17: isolated algebraic candidate and improved universal lower bound

Run in this directory (Python with SymPy, mpmath and NumPy):

```
python certify_root.py
python exact_envelope.py
python finite_analytic.py 0.98626919
python cardinality.py 0.98626919
python profilecheck.py 0.98626919
python verify_repaired.py inherited_upper.json 0.986269472693013
python verify_finite_upper.py
```

The first finite stage deliberately defers lengths for which its lower bound is too weak. The last two stages exclude those lengths. `finite_19.log`, `cardinality_19.log` and `profilecheck_19.log` record the original successful chain; the first log ended in a deliberate assertion because the deferred list was nonempty, not because any cover was found. The portable script now reports deferral normally. The 7680-grid search timed out without a feasible improvement (`price7zones.log`); its intermediate objective is not an upper bound.

Read `note.md` for the exact candidate, mathematical argument, and unresolved feasibility requirements. The upper bound from the continuum certificate depends on the earlier V11–V14 rounding and repair theorems; the exact arithmetic check alone does not establish those theorems. The direct finite upper bound requires no such theorem.


## V16 reproduction README

*Original source: V16 archive, `README.md`. Full archived text follows; historical statements are preserved.*

### V16 research package

- `note.md`: complete new results, derivations, exact verification methodology, limitations.
- `verify_four_bands.py`: independent standard-library verification of the exact saturated four-band continuum cover.
- `exact_band_recover_band_feasible_960_near_0.json`: 816 positive rational segment orbits.
- `exact_bands.py`, `exact_bands.log`, `exact_shift_bands.log`: algebraic endpoint isolation and exact mass/defect checks.
- `irdcs_v14/moment_shift.json`, `v16_dual.json`, `rankmax_shift.npz`, `nodes_shift.py`, `high_rank_shift.py`, `finite_shift.py`, `finite_shift_final.log`: universal bound of 0.98626867.
- `prior_v15.zip`: prior proof chain and certificate data.
- Other scripts and logs: discovery, failed/unfinished searches, exact reconstruction. Failed floating feasibility claims are not treated as verified.

The four-band cover has exact log cost 0.98646619244238..., which is NOT the current best upper bound. Its significance is exact saturation, zero exceptional mass, and zero positional defect. The asymptotic family interpretation relies on the previous analytical rounding proof; global optimality remains unresolved.


## V15 reproduction README

*Original source: V15 archive, `README.md`. Full archived text follows; historical statements are preserved.*

### Reproducibility

See note.md. Files in irdcs_v14 are the new scripts/data plus inherited dependencies. Run from that directory (Python with NumPy, SciPy, Numba for the accelerated computations; g++ for the finite search).

```
PYTHONPATH=../irdcs_v12 python localize_nodes.py trustdual_2560_61440.json
python high_rank_local.py trustdual_2560_61440.json
python finite.py v15_local_dual.json 0.98626858
python verify_repaired.py repaired_v15.json 0.986269472693013
OPENBLAS_NUM_THREADS=1 python localization_fast.py
g++ -O3 -std=c++17 profile_cost.cpp -o profile_cost
./profile_cost 1600 > profile_cost.log
g++ -O3 -std=c++17 profile_independent.cpp -o profile_independent
./profile_independent 1600 > profile_independent.log
python verify_six.py
```

The prior V14 zip contains proofs of the inherited rounding and repair theorems. Optimization scripts and failed-run logs are provided as discovery history; only exact certificates and mathematical arguments establish the stated results.


## V14 reproduction README

*Original source: V14 archive, `irdcs_v14/README.md`. Full archived text follows; historical statements are preserved.*

### IRDCS V14 — strong duality and quantitative repair

**Certified interval:** 0.98626852 ≤ global infimum ≤ 0.986269482054227. The upper endpoint uses the V13/V11 mathematical rounding theorem; see `note.md` for the precise statements, new proofs and limitations.

#### Reproduce the proofs' finite arithmetic checks

Extract the full ZIP; work in `irdcs_v14/` (the sibling `irdcs_v12/` contains the few inherited inputs needed by the scripts).

    python verify_spectral.py
    python verify_repaired.py repaired3840.json 0.986269482054227
    PYTHONPATH=../irdcs_v12 python certify_dual3.py dualcandidate3.json
    python finite.py certified_dualcandidate3.json 0.98626852

The first two use the Python standard library only. The lower-bound checks use NumPy to accelerate exact bounded-integer calculations. `certify_dual3.py` calls `high_rank_fine.py`. The final finite certificate uses inherited discrete weights and `extra_discrete.json` (new exact discrete weights). All checked coefficients are rational. The corresponding execution logs are supplied.

#### Optional discovery/reconstruction

The new quantitative repair theorem means exact Gaussian elimination is not needed. The numerical 3840-mesh segment support is `price3840.json`. Use `python refine_weights.py price3840.json repaired3840.json` (SciPy, NumPy) to reproduce its high-precision rational approximation; then check it with `verify_repaired.py`. The exact spectral factor is supplied; it was generated by `spectral.py` but checked independently by `verify_spectral.py`.

The numerical dual search uses successive aggregated cutting-plane runs (`coarse_dual.py`, `coarse2_dual.py`, `coarse3_dual.py`), with previous outputs supplied as seeds. The final candidate is exactly checked regardless of numerical solver status. The primal column generation was run at 1920 and 3840 (`price_segments.py`, logs). Some solver runs timed out; no optimum is claimed. `prior_v13.zip` contains the earlier measure-limit proof and the inherited rounding argument, as well as previous certificates. The new strong duality and quantitative repair theorems are fully stated and proved in `note.md`.


## V13 reproduction README

*Original source: V13 archive, `irdcs_v13/README.md`. Full archived text follows; historical statements are preserved.*

### IRDCS V13: measure limit theorem and singular-segment certificate

#### Results

- Exact characterization: the minimum heft H_n converges over all integer lengths to the optimum of the measure LP in `note.md`. Its proof extends the earlier rounding theorem to arbitrary finite measures, including singular measures, and handles loss of mass at zero normalized modulus.
- Improved upper bound: 0.986269593343820065830854074787258164536746501019488724704633... (rational upper certificate, rounded decimal).
- Inherited universal lower bound: 0.98626664. Global optimality and finite attainment remain unresolved.

#### Verify the new numerical certificate (standard library only)

    python3 verify_segments.py

This checks every domain, every point and modulus cell, positivity, and the exact rational objective, independently of numerical optimization. For a second implementation:

    python3 exact_segments.py verify exact_price1920.json

The numerical checks are not a formal verification of the measure-limit theorem; read `note.md` and `prior_rounding.md` for the mathematical argument. The inherited lower certificate and proof are in `prior_v12.zip`.

#### Reproduce the discovery

The supplied `segcol960.json` is the numerical seed for the fine segment solver. The following optional steps need NumPy, SciPy (including the native HiGHS Python extension), Numba, and, for reconstruction, a C++ compiler and GMP.

    python3 price_segments.py 1920 105 segcol960.json 4
    python3 export_system.py price1920.json sys1920.txt
    g++ -O3 -std=c++17 gmp_solve.cpp -lgmpxx -lgmp -o gmp_solve
    ./gmp_solve sys1920.txt sol1920.txt
    python3 import_system.py price1920.json sol1920.txt exact_price1920.json
    python3 verify_segments.py

The exact certificate is supplied so timing and solver-basis variation do not matter for verification. The numerical search terminated at its time limit after finding the certified improvement, and does not establish optimality at resolution 1920. The best explicit integer certificate remains the length-146 construction; the new upper bound is a nonconstructive consequence of rounding. The new theorem requires independent expert review.


## V12 reproduction README

*Original source: V12 archive, `irdcs_v12/README.md`. Full archived text follows; historical statements are preserved.*

### IRDCS V12: rigorous global bounds

The new bounds are 0.98626664 <= h_inf <= U, where U is the exact rational in `exact960_sym.json` (approximately 0.9862701936108926). The remaining gap is approximately 0.000003553610893. See `note.md` for the mathematical proof. The upper bound is asymptotic and nonconstructive, not a new explicit finite integer certificate. It relies on the mathematical rounding theorem in `irdcs_v11/note.md`, which has not been independently peer reviewed. The exact numerical certificate alone does not prove that theorem.

#### Verification

Run in the extracted `irdcs_v12` directory, using Python 3 (do not use `-O`):

```
# Verify the inherited high-k estimates (also verifies the previous bound):
python3 irdcs_v11/verify_lower_standalone.py
# Independent standard-library verification of new progression inequalities:
python3 verify_nodes.py certified_dual640_final.json
# Exact accelerated finite-length verification (requires NumPy):
python3 finite.py certified_dual640_final.json 0.98626664
# Independent standard-library verification of the upper certificate:
python3 irdcs_v11/verify_continuum.py exact960_sym.json
```

The high-k estimates are inherited, and their previous execution log is included. The new lower certificate can be reconstructed from `dual640_final.json` by `python3 certify_dual_onesided.py dual640_final.json`. Both checkers use integer or rational arithmetic; floating-point interpolation/indexing is used only for discovery or as a verified index hint. `finite.py` checks all 19223 lengths from 2 through 19224; the analytic bound covers all higher lengths.

#### Discovery (optional, requires SciPy and NumPy)

- `dual.py` searches a nonuniform arrangement of breakpoint constraints by cutting planes. `dual_fine2.py` refines that search. Neither is required to establish validity; all missed constraints are repaired exactly.
- `colgen.py 960 110` finds the finer triangle support using symmetric column generation. `exact_sym.py 960` reconstructs the rational weights. `triangles960.json` is the recorded numerical support; solver runs can select different supports.
- `discrete.py` builds exact dual certificates for individual lengths. `extra_discrete.json` contains the five new certificates used in this round.
- `colgen_fine.py` and `warm.py` are the unsuccessful finer primal experiments.

The package includes the previous rounding proof and high-k certificate, all required numerical data, source code and execution logs. No global optimum, finite attainment or historical priority is asserted.


## V21 reproduction README

*Original source: V21 archive, `irdcs_v21/README.md`. Full archived text follows; historical statements are preserved.*

### V21 reproducibility

Read `note.md`. The new exact finite exclusion is conditional on the mathematical and computational results of V20, supplied in `prior_v20.zip`. The upper bound additionally depends on the inherited rounding theorem.

Independent checks (standard-library Python):

    python verify_wide.py
    python verify_rank.py

Refined algebraic root and exact log enclosure (requires SymPy and mpmath):

    python certify_root.py

The approximate root and LLL computations are only used to propose certificates:

    python refine_root.py 550
    python wide_lattice.py 1000000000000000000000000001 $(python -c 'print(10**250)')

The five stored odd-parity integer vectors are sufficient for independent verification. `root_verification.log`, `independent.log`, `rank.log`, and `wide.log` record executed results. `rounded_499.txt` is the rounded value shared by the bounds, conditional on the inherited upper-bound proof.

The qualitative rational-subspace proposition in Section 4 is not an all-length cutoff. No exact global optimum claim is made.

## Original archive files in companion package

| Archive | Bytes | SHA-256 |
|---|---:|---|
| `irdcs_v22_exact_global_infimum.zip` | 4348186 | `0c7ab45a97d579bb86a83e12e501b1d6312f65619fb18fda07e872c01c7000ef` |
| `irdcs_supremum_v1.zip` | 2553916 | `d201d02e81ecae419f144b8f803add4836ec260a9e9595c6ddc325495029a462` |
| `irdcs_v13_measure_limit.zip` | 2625025 | `027c7ec0850e203e87fb3cc496d400df2f9f02f19d18b4787511d923f6c28fb7` |
| `irdcs_v14_quantitative_duality.zip` | 3688917 | `80bccdaab4574b35c2e79addd79e552a35d7bdec3553db0aad01bf691495a107` |
| `irdcs_v15_four_band.zip` | 5617270 | `7540c318b91f2d2190646938f32f7c75d1945a0918808b9792b85d4c83edd08b` |
| `irdcs_v16_exact_bands.zip` | 9526134 | `518ecd048fda2b74e6e4d6e3575fa8d05c2c0ca550eca0088f5a49b3052d58cd` |
| `irdcs_v17_exact_candidate.zip` | 337230 | `e11338947c4665a0a94b2ea68b99d42a197ea278eec592911c91069093e86302` |
| `irdcs_v21_parity_exclusion.zip` | 4346418 | `fd5f58f3be677492c805015c2ae4ab188cc161b26f7f874b3a5823e7a152ee75` |

All archived machine data are preserved, including raw rational arrays, exact root and weight data, and binary discovery artifacts. The manifest in the companion package indexes every unique extracted file by its source location and SHA-256.

## Exact-infimum stationary root center

The entries are rational decimals, not exact algebraic values. The proof isolates the exact root in a radius-10^-60 box around this center.

```json
{
  "x": [
    "0.3953057517666081998166745247045701990227847961151206034165446300171032",
    "0.6136863078636048748316695452632332866657494049691111829467884934321862",
    "0.2885011901382428318725924205998499788721307406727126345453955060227443",
    "0.3932092671411955271405753192156270623765927627122232189917538548793617",
    "0.246087020545733252578811946789092462994620435766716190638455922853352",
    "0.2835158301827802584097576593143442423208636874237038401282137948313113",
    "0.1989977066839667751667607783779872170717384614089334064496909265454928",
    "0.2188775903337588833352164609648543084508808033180407043779720742831218",
    "0.4885611829981935018685707248889570963148945656194817115516950661450201",
    "0.5109016527891399286047690359394108882178549589795066994278510031620602"
  ],
  "multipliers": [
    "2.943775739207487038906023256456574631064362294103290681051372408686352",
    "-0.167201239724646840702795349639376954923752468579103137756239730003705",
    "0.8351648506573153897829072330894292961725802237624733652259107996239131",
    "2.509580668743934132984485587318462415521951177954278211062391439636802",
    "4.809153369290263460382568006096515320511797937322113817012987894362059",
    "-1.910907499586765936199138274017752215444685796880973850848513771604376"
  ],
  "knots": [
    "0.0",
    "0.1245879606527448034364385812026441748836043639486178823746394965942463",
    "0.2273726157272097496633390905264665733314988099382223658935769868643724",
    "0.3022302350013037613252305155769701319839853132521976648730927308202909",
    "0.324570704792250188061428826627423923886945706612222652749248667837331",
    "0.5508413345550050085021325921699319012294499294391594648761118355684227",
    "0.897215344925535053773099490676177601552105554010395516481062509729874",
    "1.0"
  ],
  "params": [
    "1.85602106730435616500124202979909832217241811367030737941563901389006",
    "1.910907499586765936199138274017752215444685796880973850848513771604376",
    "1.626714022667232462650527630522857504748213400075449903496535082148986",
    "0.8351648506573153897829072330894292961725802237624733652259107996239128",
    "-1.406125920837350463686229083182463866423833753835222189043715625874407",
    "2.509580668743934132984485587318462415521951177954278211062391439636802",
    "4.80915336929026346038256800609651532051179793732211381701298789436206"
  ],
  "coeff": [
    [
      "1.85602106730435616500124202979909832217241811367030737941563901389006",
      "1.999367226276917950190240854937254997884691692673408555755986826900589",
      "1.918181301942824538398964959012677083923047007418597530232744638959842",
      "1.589891952150841822175925392683610550218046506271940800412966557117917",
      "2.256895398943279281791939624948666546427055196273519569294653931042638",
      "2.943775739207487038906023256456574631064362294103290681051372408686352",
      "1.626714022667232462650527630522857504748213400075449903496535082148986"
    ],
    [
      "0",
      "-1.626714022667232462650527630522857504748213400075449903496535082148986",
      "-0.8351648506573153897829072330894292961725802237624733652259107996239128",
      "1.406125920837350463686229083182463866423833753835222189043715625874407",
      "-2.509580668743934132984485587318462415521951177954278211062391439636802",
      "-4.80915336929026346038256800609651532051179793732211381701298789436206",
      "-1.626714022667232462650527630522857504748213400075449903496535082148986"
    ],
    [
      "-3.821814999173531872398276548035504430889371593761947701697027543208753",
      "0",
      "-1.910907499586765936199138274017752215444685796880973850848513771604376",
      "-5.732722498760297808597414822053256646334057390642921552545541314813129",
      "0",
      "1.910907499586765936199138274017752215444685796880973850848513771604376",
      "0"
    ]
  ]
}
```

## Latest recorded execution logs

### Exact infimum: `verification.log`

```text
PASS rank 2 allowed cells 293 excluded cells 775 minimum certified proxy gap 6.8845319168782306e-09
PASS rank 3 allowed cells 254 excluded cells 579 minimum certified proxy gap 1.9435921706999562e-08
PASS rank 4 allowed cells 123 excluded cells 564 minimum certified proxy gap 6.884570135028222e-09
PASS rank 5 allowed cells 178 excluded cells 601 minimum certified proxy gap 1.9435959925149555e-08
PASS exact slopes and budget; odd-middle slack lower bound 0.45145092879061494 budget upper 0.3879
PASS even-middle point quadrature lower 0.419208444158692 modulus quadrature upper 0.3879519167492649
PASS all constants for seven-zone proof at n >= 100000000000000000000
```

### Exact infimum: `independent.log`

```text
PASS exact slopes and budget; odd-middle slack lower bound 0.45145092879061494 budget upper 0.3879
PASS even-middle point quadrature lower 0.419208444158692 modulus quadrature upper 0.3879519167492649
PASS all constants for seven-zone proof at n >= 100000000000000000000
PASS folded prefix formulas (direct integer checks n<=100)
PASS polygon rank 2 allowed 72 excluded 160 min gap 6.8845319168782306e-09
PASS polygon rank 3 allowed 24 excluded 62 min gap 1.9435921706999562e-08
PASS polygon rank 4 allowed 15 excluded 82 min gap 6.884570135028222e-09
PASS polygon rank 5 allowed 18 excluded 98 min gap 1.9435959925149555e-08
```

### Supremum: `verify_upper_tight.log`

```text
PASS exact continuous constraints 1380378 vertex evaluations
PASS asymptotic upper < 1.08222081 and tail n >= 4070
PASS all 4069 small lengths; exceptional discrete certificates 755
PASS global upper bound <= 1.0823
```

### Supremum: `verify_lower.log`

```text
PASS 712 reflection orbits; exact point and modulus densities in all 960 cells
PASS continuum heft > 1.0815245285; rational lower bound 1.0815245285130322
```
