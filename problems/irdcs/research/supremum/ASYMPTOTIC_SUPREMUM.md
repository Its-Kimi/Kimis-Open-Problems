# Supremum of IRDCS heft — integer transfer and asymptotic characterization

Research by Kimi ([GitHub](https://github.com/Its-Kimi) · [X/Twitter](https://x.com/KimiKnowsNothin)), with AI-assisted verification and exposition · 30 November 2026.

[Research index](../README.md) · [Original supremum archive](../archives/irdcs_supremum_v1.zip) · [Audit](../../AUDIT.md#supremum-transfer)

## Result

Let $M_n$ denote the maximum heft at length $n$, excluding the trivial modulus-one system. The [exact-infimum closure](../exact-global-infimum/EXACT_GLOBAL_INFIMUM.md) establishes existence at all sufficiently large lengths. Let $H_{\sup}$ be the supremum of finite hefts, omitting nonexistent lengths, and $C_{\max}$ the optimum of the V13 continuum measure LP. Then

$$
1.0815245285<\lim_{n\to\infty}M_n=C_{\max}<1.08222081,
$$

$$
1.0815245285<H_{\sup}\leq1.0823.
$$

The continuum maximum is attained. Neither its exact numerical value nor the exact global supremum is determined here. A finite exceptional maximizer is not excluded. The arithmetic certificates are computer-verified; the analytic argument is not formalized end to end in Lean and has not undergone independent specialist review.

## 1. Bidirectional rounding

Section 7 of the exact-infimum closure gives more than its one-sided lemma statement: simultaneous weighted matching controls absolute cost error. We record the strengthened form, including the small-deficit case of [V13](../IRDCS_complete_proofs.md#v13-measure-lp-compactness-and-generalized-rounding).

For each tolerance $\xi>0$ there is $\delta_0(\xi)>0$, independent of the finite rank bound, such that finitely supported-in-rank nonnegative measures $\mu_k$ on $P_k$ with point and modulus marginals dominated by Lebesgue measure and missing point mass at most $\delta_0$ can be rounded, at every sufficiently large integer length, to a nontrivial IRDCS with

$$
\left|h-\sum_k\int_{P_k}D^{-1}\,d\mu_k\right|<\xi.
$$

Follow §§7.1–7.5 of the closure. The initial smoothing and discretization preserve cost to arbitrary accuracy; the $L^1$ estimates use domination of each marginal, and the initial mean deficit is now $\delta+o(1)$ instead of $o(1)$. For any admissible row of rank $k$ and normalized modulus $D$, the polygon inequalities give $D^{-1}\leq k+1\leq 3k/2$. Consequently removing or scaling row weights by a total normalized point-incidence mass $\ell$ loses heft at most $3\ell/2$. This supplies an absolute cost-error estimate for the scaling and bad-set deletion steps, not merely a one-sided bound. The uniform fractional auxiliary cover has cost 1, so mixing a fraction $\beta$ changes cost by at most $O(\beta)$ with an absolute constant because the original cost is at most $3/2$.

After reservoir deletion the mean deficit is bounded by

$$
\bar b\leq\delta+O(\alpha)+o_s(1)+O_{k_0}(\rho)+o_n(1),
$$

in the notation of V13 and the closure. The repair in the fixed rank-two/three band changes heft in absolute value by $O(\sqrt{\bar b})$, with constants independent of the original rank bound; its positivity and modulus-slack conditions are also absolute. Choose $\beta$ first, then $\delta_0$ small enough for these absolute bounds and the desired tolerance. For the now fixed finite rank bound choose the scaling parameter and reservoir fractions sufficiently small; finally choose the smoothing error and bad-set fractions small relative to the reservoir capacity. The initial missing point mass need not fit into the reservoir: it is repaired fractionally on surviving points.

Apply the same two positive edge statistics $|R|$ and $n/m_R$ in Kahn's weighted matching theorem as in §7.4. The resulting matching covers all but $o(n)$ surviving points and changes repaired fractional heft by $o(1)$ in absolute value. The reservoir base partitions have cost $O(\epsilon)$ and each absorbed point changes heft by $O(1/n)$ in absolute value; the total is arbitrarily small. The selected parameters therefore make the sum of absolute cost errors less than $\xi$. This works for both parities.

In particular the exact rank-2 through rank-10 primal certificate in the original supremum archive satisfies the lemma with $\delta=0$, with normalized moduli at least $11/120$. Its exact rational lower certificate exceeds $1.0815245285$. Choosing an approximation tolerance smaller than the strict gap proves that for every sufficiently large $n$ there exists a genuine IRDCS with heft strictly above $1.0815245285$. This is an existence result, not an explicit finite witness.

## 2. Equality with the continuum maximum

Use the closed polygons

$$
P_k=\{(a,D):0\leq a\leq D,\ a+(k-1)D\leq1\leq a+kD\}.
$$

With $\lambda$ Lebesgue measure, the continuum LP has nonnegative measures $\mu_k$ on $P_k$ and a uniform background mass $c\geq0$. The point marginal is $c\lambda+\sum_{k,j}(a+jD)_*\mu_k=\lambda$; the total modulus marginal $\sum_kD_*\mu_k$ is dominated by $\lambda$. The objective is $C=c+\sum_k\int D^{-1}\,d\mu_k$. Its value is bounded by $3/2$, using $D^{-1}\leq3k/2$ and $c+\sum_k k\mu_k(P_k)=1$.

**Upper limit.** Choose finite maximizing covers along a subsequence realizing $\limsup M_n=H$. Assign mass $1/n$ to the normalized progression parameters of each selected class. Weak compactness on each compact $P_k$ and diagonal extraction give limit measures $\mu_k$ for every fixed rank. The sum of any finitely many point marginals is dominated by $\lambda$ in the limit because the whole discrete point marginal is uniform counting measure. The modulus domination follows in the same way from distinct moduli. Monotone convergence extends both dominations to all ranks. For fixed ranks the cost integrals converge, because $D^{-1}$ is continuous there. Thus $C_0=\sum_k\int D^{-1}d\mu_k\leq H$.

For a continuous test function $\phi$, put $I_\phi=\int_0^1\phi\,d\lambda$. Consecutive length-$D$ cells starting at progression points cover the unit interval up to endpoint pieces of total length at most $2D$. Constant extension outside the interval and a modulus of continuity $\omega_\phi$ give

$$
\left|D\sum_{j=0}^{k-1}\phi(a+jD)-I_\phi\right|
\leq (1+D)\omega_\phi(D)+2D\|\phi\|_\infty.
$$

For ranks $k>K$, $D\leq1/K$. Multiplying by the class heft and summing bounds the discrepancy between the high-rank point marginal and its total heft times $\lambda$ by the total heft times a quantity tending to zero uniformly as $K\to\infty$. Passing first to the subsequence limit for fixed $K$ and then to $K\to\infty$ proves that the missing point marginal is $(H-C_0)\lambda$. Taking $c=H-C_0$ gives a feasible continuum measure of cost exactly $H$. Hence $\limsup M_n\leq\sup C$.

**Lower limit.** For any feasible $(c,\mu_k)$, retain ranks $k\leq K$. The omitted point mass tends to zero, and so does the omitted cost, since $D^{-1}\leq3k/2$. Choose $0<u<v<\min(1/2,1/(K+1))$ with $\log(v/u)>1$ and replace the background by the density

$$
f(a,D)=\frac{c}{D\log(v/u)}\,\mathbf 1_{u<D<v,\ 0<a<D}.
$$

Assign each progression to its full rank. For fixed $D$ each point has a unique residue almost everywhere, so this band contributes point density $c$, modulus density $c/\log(v/u)\leq1$, and cost $c$. The band is disjoint from retained moduli. The resulting measures have finite rank support, dominated marginals, and deficit tending to zero as $K\to\infty$. Their costs tend to $C$. Apply the strengthened lemma of §1, choosing $K$ large enough for its absolute deficit threshold and the tail cost. This gives $\liminf M_n\geq C$. Taking the supremum over feasible measures proves equality of the upper and lower limits; the subsequential measure constructed in the upper-limit argument attains that value. This proves existence of $C_{\max}$ and the stated limit without presupposing an optimal contact set.

## 3. Exact bounds and remaining questions

The original archive supplies a strict lower certificate and a continuum dual bound $U<1.08222081$ (the latter also bounds the background because its point integral exceeds one). Its exact finite-exception argument establishes $H_{\sup}\leq1.0823$ independently of rounding. The fresh certificate logs are [primal](primal.log) and [dual](dual.log). Together with §§1–2 these yield the stated strict asymptotic bounds and global bracket.

The exact supremum objective remains **Partial**. Remaining tasks are the exact maximizing primal/dual contact structure, evaluation of $C_{\max}$, and exclusion or certification of exceptional finite maxima. The transfer from continuum to integer covers is no longer an outstanding analytic obligation. No conclusion about attainment of the global supremum follows merely from attainment of the continuum maximum.

## Reproduction

The archived inputs are unchanged (SHA-256 of the ZIP: d201d02e81ecae419f144b8f803add4836ec260a9e9595c6ddc325495029a462). Extract the archive in a temporary directory, then run with Python 3 and assertions enabled:

~~~sh
python verify_lower.py
python verify_upper_tight.py
~~~

Both exact verifiers use only the standard library. The first checks 712 reflection orbits and all 960 marginal cells. The second checks 1,380,378 progression evaluations and 4,069 small lengths, including 755 exceptional discrete certificates. These are certificate replays, not a substitute for the analytic proof of transfer above. The original source is [Supremum V1](../IRDCS_complete_proofs.md#supremum--current-bounds-and-proposed-proof). The shared rounding proof is in [the exact-infimum closure](../exact-global-infimum/EXACT_GLOBAL_INFIMUM.md#7-a-rounding-theorem-for-the-required-finite-rank-measures).
