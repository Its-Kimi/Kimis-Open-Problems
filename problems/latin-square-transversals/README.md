# Intersecting transversals in Latin squares

Research by Kimi ([GitHub](https://github.com/Its-Kimi) · [X/Twitter](https://x.com/KimiKnowsNothin)) · Original question by Nick Wormald; Conjecture 3 of Ghafari and Wanless

<!-- BEGIN GENERATED PUBLICATION NAV -->

[Catalogue](../../README.md#catalogue) · **[Paper (PDF)](latin-square-transversals-paper.pdf)** · [Paper (Markdown)](latin-square-transversals-paper.md) · [Verification audit](AUDIT.md)

<!-- END GENERATED PUBLICATION NAV -->

<!-- BEGIN GENERATED SECTION NAV -->

[Main result](#main-result) · [Extensions](#extensions) · [Verification](#verification-and-reproduction) · [Research materials](#research-materials-and-references)

<!-- END GENERATED SECTION NAV -->

## Original problem

For every even order $n\geq28$, does there exist a Latin square whose transversals intersect pairwise but have empty total intersection?

A transversal contains one entry from every row, column and symbol. A pinned entry belongs to every transversal.

Source: [Ghafari and Wanless, Latin Squares whose transversals intersect in unusual ways, Conjecture 3](https://arxiv.org/abs/2607.17547v1). Their constructions establish order 28 and all even orders from 32 to 10,000.

## Main result

<!-- BEGIN GENERATED BADGE research -->

![Resolved](../../assets/badges/latin-square-transversals/research.svg)

<!-- END GENERATED BADGE research -->

**Yes. For every even integer $n\geq28$, there is a Latin square with nonempty, pairwise-intersecting transversals and no pinned entry.**

The constructive computer-assisted proof uses two affine certificate families of orders $28+4t$ and $34+4t$ for every integer $t\geq0$, together with an explicit square of order 30. The universal claim follows from exact finite identities and symbolic reductions, not from extrapolation of numerical searches.

[Read the proof (PDF)](latin-square-transversals-paper.pdf) · [Canonical proof text](latin-square-transversals-paper.md#1-problem-and-main-theorem) · [Exact certificates](certificates.json)

## Extensions

### Not investigated

No separate extension has been investigated. The smaller orders, odd orders and the separate dominant-transversal question in the source paper are outside the scope of this result.

## Verification and reproduction

### Computational verification

Run from this directory using Python 3 (standard library only; do not disable assertions):

~~~sh
python verify.py
python audit_independent.py
~~~

Both exact checkers passed. The second implementation reconstructs the local Latin trades and verifies affine partitions and wrapping breakpoints independently of the first program. The expanded-instance checks through order 100,002 are supplemental diagnostics, not the proof of the unbounded parameter range.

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
