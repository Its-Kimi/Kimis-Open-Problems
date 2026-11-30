# Intersecting transversals in Latin squares

Research by Kimi ([GitHub](https://github.com/Its-Kimi) · [X/Twitter](https://x.com/KimiKnowsNothin)) · Original question by Nick Wormald; Conjecture 3 of Ghafari and Wanless

<!-- BEGIN GENERATED PUBLICATION NAV -->

[Catalogue](../../README.md#catalogue) · **[Paper (PDF)](latin-square-transversals-paper.pdf)** · [Paper (Markdown)](latin-square-transversals-paper.md) · [Verification audit](AUDIT.md)

<!-- END GENERATED PUBLICATION NAV -->

<!-- BEGIN GENERATED SECTION NAV -->

[Main result](#main-result) · [Extensions](#extensions) · [Verification](#verification-and-reproduction) · [Research materials](#research-materials-and-references)

<!-- END GENERATED SECTION NAV -->

## Original problem

For every even order $n\geq28$, does there exist a Latin square with at least two transversals, no two disjoint, and no pinned entry?

A transversal contains one entry from every row, column and symbol. An entry is pinned if at least one transversal exists and every transversal contains it.

Source: [Ghafari and Wanless, Latin Squares whose transversals intersect in unusual ways, Conjecture 3](https://arxiv.org/abs/2607.17547v1). Their full result covers order 28 and even orders 32 through 10,000; pairwise intersection alone is established for their larger-order construction.

## Main result

<!-- BEGIN GENERATED BADGE research -->

![Resolved](../../assets/badges/latin-square-transversals/research.svg)

<!-- END GENERATED BADGE research -->

**Yes. For every even integer $n\geq28$, there is a Latin square with at least two transversals, no two disjoint, and no pinned entry.**

The constructive combinatorial proof uses two explicit affine families of transversal witnesses of orders $28+4t$ and $34+4t$ for every integer $t\geq0$, together with an explicit square of order 30. The proof is valid for the entire parameter range by symbolic reductions and direct finite certificate identities; the two exact checkers independently verify those identities.

[Read the proof (PDF)](latin-square-transversals-paper.pdf) · [Canonical proof text](latin-square-transversals-paper.md#1-problem-and-main-theorem) · [Exact certificates](certificates.json)

## Extensions

### Not investigated

No separate extension has been investigated. The source discusses possible examples below order 28 (known impossible for orders at most 8) and separately asks whether a dominant transversal can exist at every order $n\geq7$ ([Question 1](https://arxiv.org/html/2607.17547v1#S5)). Neither direction has been investigated here; no formalization was attempted for either.

## Verification and reproduction

### Computational verification

Run from this directory using Python 3 (standard library only; do not disable assertions):

~~~sh
python verify.py
python audit_independent.py
python verify.py --check-paper-appendix
~~~

Both exact checkers passed. The second implementation reconstructs the local Latin trades and verifies affine partitions and wrapping breakpoints independently of the first program. Expanded-instance checks cover all even orders 28–200 and six selected larger orders, up to 100,002. These are supplemental diagnostics, not the proof of the unbounded parameter range.

[Verification audit](AUDIT.md) · [Fresh replay log](verification.log) · [Exact-arithmetic CI workflow](../../.github/workflows/latin-square-transversals-exact-audit.yml)

### Lean verification

#### Main result verification

<!-- BEGIN GENERATED BADGE lean-main -->

—

<!-- END GENERATED BADGE lean-main -->

No Lean formalization has been attempted. Exact computational certificates and a mathematical argument establish the stated scope; they are not a Lean kernel proof. Independent specialist review remains outstanding.

## Research materials and references

- [Integer certificate data](certificates.json) — two affine families and the order-30 witness.
- [Exact verifier](verify.py) · [Independent audit implementation](audit_independent.py) · [Verification record](AUDIT.md).
- [Original paper (arXiv)](https://arxiv.org/abs/2607.17547v1) — A. Ghafari and I. M. Wanless.

AI assistance is documented in the paper. Original research and figures: [CC BY 4.0](../../LICENSES/CC-BY-4.0.txt); original code: [Apache 2.0](../../LICENSES/Apache-2.0.txt). See [licensing scope](../../LICENSE.md).

<details>
<summary>For agents and automated readers</summary>

<!-- BEGIN GENERATED AGENT NAV -->

[Raw canonical paper](https://raw.githubusercontent.com/Its-Kimi/Kimis-Open-Problems/main/problems/latin-square-transversals/latin-square-transversals-paper.md) · [Structured status inventory](status.json) · [Resource index](resources.json) · [Agent index](../../llms.txt) · [Audit](AUDIT.md)

<!-- END GENERATED AGENT NAV -->

Use the canonical research text and available evidence to assess the precise claim; do not infer proof scope from badges.

<!-- BEGIN GENERATED STATUS SUMMARY -->

**Research:** Resolved · **Extensions:** — · **Lean — Main:** — · **Lean — Extensions:** —

<!-- END GENERATED STATUS SUMMARY -->

</details>
