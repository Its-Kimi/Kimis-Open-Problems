# Heft bounds for incongruent restricted disjoint covering systems

[**Kimi**](https://x.com/KimiKnowsNothin) · [@KimiKnowsNothin](https://x.com/KimiKnowsNothin) | 28 November 2026 | Computational research note

[Paper (PDF)](IRDCS-paper.pdf) · [Problem page](README.md) · [Verification audit](AUDIT.md)

This Markdown file is the canonical publication text for AI agents, automated readers, and mathematical analysis. The PDF is generated from this source and is intended for human reading. Use the [verification audit](AUDIT.md) and [exact lower-bound verifier](verify_standalone.py) / [exact finite-witness verifier](verify_length146.py) to assess evidence; do not treat the candidate exact infimum or pending extension proofs as established. The figures are optional vector links, not required to recover mathematical content.

## Abstract
An incongruent restricted disjoint covering system (IRDCS) partitions a finite interval into full residue classes with distinct moduli, each meeting the interval at least twice. We give a computer-assisted proof that its heft, the sum of its reciprocal moduli, is at least 0.9862616. This answers the MathOverflow question of whether the heft can be below 0.98. A 55-class system on 146 points gives an explicit upper bound of 0.986516183796459… on the global infimum. The computational inequalities and the finite witness can be checked with exact rational arithmetic.

## 1. Problem and main theorem
Write [n] for the integers from 1 to n. For a residue a modulo a positive integer m, use the full set of x in [n] with x congruent to a modulo m. An IRDCS selects such sets with distinct moduli and partitions [n], subject to each set having at least two points. The single modulus-1 class is excluded for nontrivial existence questions; the universal lower bound also holds if it is allowed. This is the finite model of Myerson, Poon, and Simpson [1]. The original question appears in Myerson’s MathOverflow post [2].

**Theorem 1.** Every IRDCS has heft at least 1232827/1250000 = 0.9862616.

The proof uses a weight on points and a nonnegative charge on moduli. The continuum inequality controls each progression. Shift averaging transfers it to finite intervals, and a rational calculation treats the exceptional small lengths. All proof-critical comparisons in the supplied standalone verifier use exact arithmetic.

## 2. A progression inequality
Let w be an even, nonnegative piecewise-linear function on [−1,1], extended by zero outside. Its knots on [0,1] lie on the mesh j/160. Let p be a nonnegative piecewise-linear penalty on [0,1] with knots j/5120 and zero endpoint values. The integer nodal arrays W and P, both scaled by D = 10⁷, are embedded in the verifier [3]. Define

$$
I = \frac{1}{2}\int_{-1}^{1}w(t)\,dt = \frac{1587772317}{1600000000},\quad B=\int_0^1p(t)\,dt=\frac{312115161}{51200000000}.
$$

Set C = 3977152223820889/3977152000000000. For a lattice of spacing 2d with at least two points in (−1,1), the certificate proves

$$
d\left(\sum_{t\in s+2d\mathbb{Z}} w(t)-p(d)\right)\leq C. \qquad (1)
$$

Figure 1. The certificate functions w(t) and p(d), reconstructed directly from the integer nodal arrays in the verifier. Both are piecewise linear; the panels use independent vertical scales.
[Vector figure](figures/certificate-functions.svg) · [Exact data (W, P, D)](verify_standalone.py). Data definition: $w(j/160)=W_j/D$ for $0\leq j\leq160$, extended evenly to $[-1,1]$ and by zero outside; $p(j/5120)=P_j/D$ for $0\leq j\leq5120$. Interpolate linearly between consecutive knots.

### 2.1. Verification of the progression inequality
If k lattice points lie in the interval, reflect them so the midpoint s of the extreme points is nonnegative. The points have coordinates s+(2i−k+1)d, for i = 0,…,k−1. The closure of the admissible domain satisfies

$$
\frac{1}{k+1}\leq d\leq\frac{1}{k-1},\qquad 0\leq s\leq\min\{1-(k-1)d,(k+1)d-1\}.
$$

For fixed d the point sum is piecewise linear in s, so a maximum occurs on a boundary or where one point crosses a knot of w. Restriction to each such line gives a piecewise quadratic objective in d after multiplication by d. The verifier checks segment endpoints and any interior critical point with rational comparisons. It uses p for k = 2,…,5, and zero penalty for k = 6,…,14, which gives a stronger inequality for those ranks.

For k ≥ 15, d ≤ 1/14. On cells of width 2d centered at the lattice points, a unit slope jump contributes at most (2d)²/8 to the absolute midpoint error of the corresponding hinge. Only downward slope jumps contribute to an upper error. The even weight has total absolute slope variation 36814/3125, with half due to downward jumps. Summing over cells and dividing by two gives

$$
d\sum_{t\in s+2d\mathbb{Z}}w(t)\leq I+\frac{36814/3125}{8\cdot14^2}<C.
$$

This covers the remaining ranks because p is nonnegative.

## 3. From progressions to finite covers
Map each integer x to −1+2(x−1+u)/n for 0 < u < 1. A class with modulus m maps to the points of a lattice of spacing 2m/n inside (−1,1). Apply (1) with d = m/n and divide by d. Sum over selected classes. Every point contributes once and each modulus is used at most once, so nonnegativity permits replacing the selected penalties by their sum over all m < n.

Averaging over u converts the total point weight to nI, since the shifted positions sweep n disjoint cells. The reciprocal-spacing terms sum to nh. Therefore

$$
h\geq \frac{I-\frac{1}{n}\sum_{m=1}^{n-1}p(m/n)}{C}. \qquad (2)
$$

## 4. Exact quadrature and exceptional lengths
Put L = 5120 and A_j = P_{j+1}−2P_j+P_{j−1}. For r = 0,…,L−1 define

$$
E_r=\sum_{j=1}^{L-1} A_j(rj\bmod L)\big(L-(rj\bmod L)\big).
$$

The trapezoid error of a unit hinge with corner b inside a cell [l,u] is (b−l)(u−b)/2. An affine function contributes zero. At j/L the slope jump of p is LA_j/D. Expanding p into affine and hinge terms and summing gives

$$
\frac{1}{n}\sum_{m=1}^{n-1}p(m/n)-B=\frac{E_{n\bmod L}}{2DLn^2}. \qquad (3)
$$

The verifier obtains max_r E_r/(2DL) = 5163162279/12800000000 by integer arithmetic. Substitution into (2) proves the theorem for n ≥ 4096.

For 2 ≤ n < 4096, exact evaluation of (3) suffices at 3459 lengths. Exact discrete dual certificates handle 62 lengths. At the remaining 573 lengths use the cell-average point weights b_x defined by

$$
b_x=n\int_{(x-1)/n}^{x/n}w(2t-1)\,dt.
$$

For each modulus charge the positive part of the maximum, over all admissible residue classes, of the sum of their b_x minus Cn/m. These charges make the per-class inequality valid by construction. A modulus with p(m/n) = 0 has zero charge by averaging (1) for its class. The verifier enumerates the other residue classes and rounds charges upward on a common integer scale. Summing the inequalities yields

$$
h\geq \frac{\sum_x b_x-\sum_m q_m}{Cn}.
$$

Every one of the 573 checks meets the target rational. No class on a one-point interval meets the two-hit condition. This completes the computer-assisted proof of Theorem 1.

## 5. An explicit cover on 146 points
The supplied witness uses 55 distinct moduli. Its verifier reconstructs full classes as well as checking the listed residue–modulus pairs directly. It checks that every point occurs exactly once and that every class has at least two points. Summing reciprocal moduli gives the fraction below, approximately 0.986516183796459.

$$
\frac{141815007225717785884648616779831710277}{143753350989097891060894451413015058880}.
$$

Figure 2. The verified 146-point cover. Each row represents one modulus m; dots mark class members and horizontal segments connect them. Each integer x from 1 to 146 appears exactly once. Unused moduli leave gaps.
[Vector figure](figures/finite-cover.svg) · [Exact residue-modulus pairs (PAIRS)](verify_length146.py). Data definition: the verifier uses zero-based integers $0,\ldots,145$; the figure and paper use one-based integers $1,\ldots,146$. For each pair $(a,m)$, the displayed row is the full class $\{x\in\{1,\ldots,146\}:x-1\equiv a\pmod m\}$.

## 6. Further results and extensions

The following directions are separate from Theorem 1. The original question is resolved by the universal lower bound; the proposed exact optima and rounding arguments are not required for that proof.

### 6.1. Exact asymptotic and global infima (partial)

The exact-infimum investigation proposes the value 0.98626919248130224684 (rounded), expressed exactly as the logarithm of a ratio of isolated algebraic endpoints. The recorded audit reproduced the root enclosure, dual-value identity, spectral certificate and finite-exclusion checks under the stated constraints. The positive-density residual and exact strengthened hinge replays remain pending, as do the end-to-end analytic dependencies and unconditional Lean proof. The dossier derives transcendence of the candidate from its algebraic definition; nonattainment of the infimum depends on establishing equality with that candidate. See the [Exact-infimum proof and obligations](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_proofs.md#exact-global-infimum--proposed-all-length-proof) and [verification audit](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/AUDIT.md).

### 6.2. Arbitrarily large minimum modulus (conditional)

The proposed V11 rounding theorem yields covers with every modulus at least cn, for a fixed positive c and all sufficiently large even n. This would give nontrivial covers with every modulus above any prescribed threshold. The repair and absorption argument still needs verification; no independent integer construction is supplied here. See [Extension III](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_proofs.md#iii-arbitrarily-large-minimum-modulus) and the [V11 rounding proof](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_proofs.md#v11-asymptotic-rounding-spectral-repair-and-absorption).

### 6.3. Supremum and continuum maximum (partial)

The recorded audit reproduced the computer-assisted universal upper bound 1.0823 for the finite supremum, independently of rounding. Exact computational certificates bound the continuum maximum strictly between 1.0815245285 and 1.08222081. The proposed transfer of the lower bound to finite covers requires objective-preserving rounding. The exact supremum and its attainment remain open. See [Supremum research](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_proofs.md#supremum--current-bounds-and-proposed-proof) and its [certificate archive](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/archives/irdcs_supremum_v1.zip).

### 6.4. At least three hits per class (open)

No nontrivial three-hit cover has been established here. The archived dossier records an external search reporting exclusion of primitive lengths through 107, with larger runs lacking independently certified proof traces. The earlier rounding construction uses two-hit classes and does not settle this question. See the [finite feasibility model](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_proofs.md#exact-finite-feasibility-model) and [open question](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/OPEN.md).

### 6.5. Multidimensional generalization (open)

Possible models using lattice cosets or coordinatewise congruence classes have been proposed. No theorem or computational certificate is claimed. See [Extension VII](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_proofs.md#vii-multidimensional-generalization).

## 7. Reproduction and scope
Run the following commands from the IRDCS problem directory. Do not disable Python assertions. The first script uses the Python standard library and replays the all-length lower bound. The second checks the cover of length 146 and its exact rational heft.
~~~sh
python verify_standalone.py
python verify_length146.py
~~~

The finite duality and exact-infimum arithmetic modules compiled under Lean 4.19 in a local mathlib subset. After switching the finite checks to kernel reduction, Lean also accepted the two length-23 certificates and the length-146 witness calculations. The universal bound in Theorem 1 is a computer-assisted mathematical proof using the verifier and the argument above. On 29 November 2026, the full Lean and mathlib 4.19 build and axiom audit passed for an independent proof of the original 0.98 question. The unconditional theorem `IRDCS.Main98.original_question_proved` establishes the universal bound 0.98 using rational polynomial and Bernstein certificates, not the stronger bound of Theorem 1. See the [formal proof](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/lean/IRDCS/Main98.lean) and [kernel audit](https://github.com/Its-Kimi/Kimis-Open-Problems/actions/runs/46302588208). The stronger bound and the extension goals remain unformalized end to end.

The [verification audit](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/AUDIT.md) records the scope of the completed computations and the outstanding obligations. The [full proof dossier](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_proofs.md) and [research dossier](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/research/IRDCS_complete_research.md) preserve the detailed extension arguments, experiments and archived evidence summarized in Section 6.

## References
[1] Gerry Myerson, Jacky Poon, and Jamie Simpson. Incongruent restricted disjoint covering systems. Discrete Mathematics 309 (2009), 4428–4434. https://www.sciencedirect.com/science/article/pii/S0012365X09000399

[2] Gerry Myerson et al. IRDCS questions in “Open problems which might benefit from computational experiments.” MathOverflow, answer 499017. https://mathoverflow.net/a/499017

[3] Kimi. IRDCS standalone exact lower-bound verifier (integer nodal arrays and rational certificates). Kimi’s Open Problems. https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/problems/irdcs/verify_standalone.py

## Acknowledgment
AI models developed by OpenAI and Anthropic assisted in the computational research, verification audit, and preparation of this manuscript. Responsibility for the mathematical claims and the stated scope of verification remains with the author.
