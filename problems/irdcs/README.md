# IRDCS heft bounds

Research by Kimi ([GitHub](https://github.com/Its-Kimi) · [X/Twitter](https://x.com/KimiKnowsNothin)) · Original question by Gerry Myerson

<!-- BEGIN GENERATED PUBLICATION NAV -->

[Catalogue](../../README.md#catalogue) · **[Paper + extensions (PDF)](IRDCS-paper.pdf)** · [Paper + extensions (Markdown)](IRDCS-paper.md) · [Verification audit](AUDIT.md)

<!-- END GENERATED PUBLICATION NAV -->

<!-- BEGIN GENERATED SECTION NAV -->

[Main result](#main-result) · [Extensions](#extensions) · [Verification](#verification-and-reproduction) · [Research materials](#research-materials-and-references)

<!-- END GENERATED SECTION NAV -->

## Original problem

Can an incongruent restricted disjoint covering system (IRDCS) have heft below $0.98$?

An IRDCS partitions a finite integer interval into full residue classes with distinct positive moduli, each containing at least two points. Its heft is $h=\sum_R 1/m_R$, where $m_R$ is the modulus of class $R$. Exclude the single modulus-1 class for nontrivial existence questions.

Source: [Gerry Myerson's MathOverflow question](https://mathoverflow.net/a/499017); see also [Myerson, Poon and Simpson (2009)](https://doi.org/10.1016/j.disc.2009.02.002).

## Main result

<!-- BEGIN GENERATED BADGE research -->

![Resolved](../../assets/badges/irdcs/research.svg)

<!-- END GENERATED BADGE research -->

**No. Every IRDCS satisfies the stronger universal bound**

$$h\geq\frac{1232827}{1250000}=0.9862616>0.98.$$

The computer-assisted proof uses exact rational and integer arithmetic, independently of the exact-infimum proof or rounding theorem. The original $0.98$ bound also has an [unconditional Lean proof](#main-result-verification); the stronger $0.9862616$ bound is not yet formalized end to end.

[Read the proof (§§1–4)](IRDCS-paper.pdf) · [Canonical proof text](IRDCS-paper.md#1-problem-and-main-theorem) · [Exact verifier](verify_standalone.py)

## Additional established results

**Exact global and asymptotic infima.** Let $H_n$ denote the minimum heft at length $n$ (or $+\infty$ when no nontrivial cover exists). The [complete computer-assisted proof](research/exact-global-infimum/EXACT_GLOBAL_INFIMUM.md) establishes

$$
H_{\inf}=\inf_{n\ge1}H_n=\lim_{n\to\infty}H_n=\log\frac{bdfh}{aceg}.
$$

Here $a,b,c,d,e,f,g,h$ are isolated positive algebraic endpoints defined in the proof. The constant begins $0.98626919248130224684213058411849244247914821529935213573\ldots$. It is transcendental and no finite IRDCS attains it. The exact-infimum result is not yet formalized end to end in Lean. [Proof and certificates](research/exact-global-infimum/EXACT_GLOBAL_INFIMUM.md) · [Reproduce](research/exact-global-infimum/REPRODUCE.md).

- **Arbitrarily large minimum modulus.** For any $M>0$ there is a nontrivial IRDCS whose every modulus exceeds $M$. The rounding and exact-completion argument produces covers for all sufficiently large integer lengths, with every modulus at least $n/10$ and heft converging to the infimum. [Proof](research/exact-global-infimum/EXACT_GLOBAL_INFIMUM.md).

- **Explicit upper bound for the infimum.** A verified cover of length 146 with 55 classes has heft approximately $0.986516183796459$. Its exact rational value gives an upper bound for the global infimum. [Witness and exact heft](verify_length146.py) · [Lean witness](lean/IRDCS/Witness.lean).
- **Universal upper bound for the supremum.** The computer-assisted bound $H_{\sup}\leq1.0823$ was reproduced in the recorded audit. This bound does not require the proposed rounding theorem. [Supremum proof and certificates](research/IRDCS_complete_proofs.md#supremum--current-bounds-and-proposed-proof) · [Audit](AUDIT.md#reproduced-checks).

## Extensions

<!-- BEGIN GENERATED BADGE extensions -->

![Partial · 4/7](../../assets/badges/irdcs/extensions.svg)

<!-- END GENERATED BADGE extensions -->

The original question is resolved independently of these additional directions. Write $H_{\inf}$ and $H_{\sup}$ for the global infimum and supremum of finite hefts.

The exact infimum and arbitrarily large minimum modulus are established in the closure proof. The exact supremum, three-hit question and multidimensional generalization remain unfinished.

<details>
<summary>Extension objectives and supporting evidence</summary>

The separately scoped [additional established results](#additional-established-results) and the unfinished objectives below constitute the counted extension objectives. See the [structured inventory](status.json).

- **Exact supremum and continuum maximum — Partial.** Exact computational certificates bound the continuum maximum strictly between $1.0815245285$ and $1.08222081$. The proposed transfer of the lower bound to finite systems depends on objective-preserving rounding; exact optimality and attainment remain open. [Supremum research](research/IRDCS_complete_proofs.md#supremum--current-bounds-and-proposed-proof) · [Certificate archive](research/archives/irdcs_supremum_v1.zip).
- **At least three hits per class — Open.** A nontrivial three-hit cover has not been established here. The dossier records an external search reporting exclusion of primitive lengths through 107, without independently certified proof traces for its larger runs. [Open question](OPEN.md#three-hit-irdcs) · [Search evidence](research/IRDCS_complete_proofs.md#external-evidence-and-reduction) · [Exact finite model](research/IRDCS_complete_proofs.md#exact-finite-feasibility-model).
- **Multidimensional generalization — Open.** Candidate formulations are recorded, but no theorem or numerical certificate is claimed. [Extension VII](research/IRDCS_complete_proofs.md#vii-multidimensional-generalization).

</details>

## Verification and reproduction

### Computational verification

The main lower bound and finite witness use standalone, exact-arithmetic Python verifiers. Run from this directory (do not disable assertions):

~~~sh
python verify_standalone.py
python verify_length146.py
~~~

The [exact-arithmetic CI workflow](../../.github/workflows/irdcs-exact-audit.yml) runs the verifiers when their sources change or on manual dispatch. [Recorded verification audit](AUDIT.md) distinguishes completed checks, conditional arguments and outstanding tasks. Certificate checks do not substitute for the analytic implications on which a theorem depends.

The exact-infimum proof has its own full [replay instructions](research/exact-global-infimum/REPRODUCE.md), including the positive-density, strengthened hinge, finite-exclusion and spectral certificates, and independent checks of the proof interfaces.

### Lean verification

[Main](#main-result-verification) · [Extensions](#extension-verification) · [Lean project and build instructions](lean/README.md) · [Recorded audit](AUDIT.md#lean-419)

The full pinned Lean and mathlib 4.19 project passed the [29 November 2026 kernel audit](https://github.com/Its-Kimi/Kimis-Open-Problems/actions/runs/46302588208). Computational verification and the scope of each formal theorem remain separate.

#### Main result verification

<!-- BEGIN GENERATED BADGE lean-main -->

![Main · Resolved](../../assets/badges/irdcs/lean-main.svg)

<!-- END GENERATED BADGE lean-main -->

**Original 0.98 question — Resolved in Lean.** The unconditional theorem `IRDCS.Main98.original_question_proved : IRDCS.OriginalQuestionGoal` proves that every nontrivial IRDCS has heft at least 0.98, for every admissible length. The independent proof uses exact rational polynomial weights, 87 Bernstein certificate cells, a rank-independent tail bound, and a finite/analytic penalty budget. No exact-infimum, rounding or external arithmetic-checker hypotheses are required.

- [Main theorem](lean/IRDCS/Main98.lean) · [Polynomial moments and geometry](lean/IRDCS/MainPolynomial.lean) · [Progression certificates](lean/IRDCS/MainCertificates.lean) · [Successful kernel audit](https://github.com/Its-Kimi/Kimis-Open-Problems/actions/runs/46302588208).
- The full project builds under Lean and mathlib v4.19.0. The final theorem depends only on `propext`, `Classical.choice` and `Quot.sound`. The stronger computer-assisted bound 0.9862616 has not been formalized end to end.

#### Extension verification

<!-- BEGIN GENERATED BADGE lean-extensions -->

![Extensions · Partial · 1/4](../../assets/badges/irdcs/lean-extensions.svg)

<!-- END GENERATED BADGE lean-extensions -->

The length-146 witness is fully verified; the universal supremum upper bound, exact infimum and large-minimum-modulus theorem are not yet verified end to end in Lean. Unfinished research objectives are reported below for transparency, but do not enter the formal coverage denominator.

<details>
<summary>Individual extension verification and proof obligations</summary>

| Result or extension | Lean status and evidence |
| --- | --- |
| Length-146 witness (established) | **Resolved.** Validity and exact rational heft passed kernel checks. [Witness.lean](lean/IRDCS/Witness.lean) |
| Universal supremum upper bound (established) | **Partial.** The length-23 upper certificate is checked, but the universal bound 1.0823 is not formally proved. [Finite certificate](lean/IRDCS/ExampleCertificates.lean) · [Universal upper-bound goal](lean/IRDCS/Goals.lean) |
| Exact asymptotic and global infima; transcendence and nonattainment (established) | **Partial.** Arithmetic and final conditional implication checked; root isolation, primal feasibility, geometry, finite exclusions, approximation and nonrationality remain proof obligations. [Arithmetic](lean/IRDCS/V22Arithmetic.lean) · [Root definitions](lean/IRDCS/Stationary.lean) · [Exact-infimum goals](lean/IRDCS/Goals.lean) |
| Arbitrarily large minimum modulus (established) | **Partial.** A conditional scaling implication is present in the compiled finite-model module; its existence hypothesis and rounding argument are unproved in Lean. [Scaling lemma](lean/IRDCS/Basic.lean) · [Rounding specification](lean/IRDCS/Continuum.lean) |
| Supremum and continuum maximum | **Partial.** Upper certificate at length 23 checked; continuum and global bounds are not formally proved. [Finite upper certificate](lean/IRDCS/ExampleCertificates.lean) · [Continuum specification](lean/IRDCS/Continuum.lean) · [Supremum goals](lean/IRDCS/Goals.lean) |
| At least three hits per class | **Open (goal only).** `ThreeHitQuestion` is a proposition, not a proof of existence or impossibility. [Goal](lean/IRDCS/Goals.lean) |
| Multidimensional generalization | — No formalization attempted. [Research formulation](research/IRDCS_complete_proofs.md#vii-multidimensional-generalization) |

</details>

The full Lake build passed, but formal proofs of the other established extensions remain incomplete. In particular, `V22_conditional` does not discharge its four hypotheses, and `MainTheoremGoal` refers to the exact-infimum investigation, not the original 0.98 question. See [outstanding proof obligations](AUDIT.md#outstanding-checks) and the [historical Lean audit](lean/AUDIT_STATUS.md#remaining-lean-obligations).

## Research materials and references

- [Research revisions](research/README.md) — current proofs, archived manuscripts, earlier revisions and inherited arguments.
- [Proof dossier](research/IRDCS_complete_proofs.md) — exact infimum, supremum, extensions, inherited arguments and reproduction instructions.
- [Complete research dossier](research/IRDCS_complete_research.md) — experiments, intermediate results and historical investigations.
- [Source manifest](research/IRDCS_source_manifest.json) · [Certificate archives](research/archives/) · [Archival release](https://github.com/Its-Kimi/Kimis-Open-Problems/releases/tag/irdcs-v0.1.0).
- [Original MathOverflow discussion](https://mathoverflow.net/a/499017) · [Foundational paper (2009)](https://doi.org/10.1016/j.disc.2009.02.002).

AI assistance is documented in the paper. Original research and figures: [CC BY 4.0](../../LICENSES/CC-BY-4.0.txt); original code and Lean formalization: [Apache 2.0](../../LICENSES/Apache-2.0.txt). See [licensing scope](../../LICENSE.md).

<details>
<summary>For agents and automated readers</summary>

<!-- BEGIN GENERATED AGENT NAV -->

[Raw canonical paper + extensions](https://raw.githubusercontent.com/Its-Kimi/Kimis-Open-Problems/main/problems/irdcs/IRDCS-paper.md) · [Structured status inventory](status.json) · [Resource index](resources.json) · [Agent index](../../llms.txt) · [Audit](AUDIT.md)

<!-- END GENERATED AGENT NAV -->

Use the canonical research text and available evidence to assess the precise claim; do not infer proof scope from badges.

<!-- BEGIN GENERATED STATUS SUMMARY -->

**Research:** Resolved · **Extensions:** Partial · 4/7 · **Lean — Main:** Resolved · **Lean — Extensions:** Partial · 1/4

<!-- END GENERATED STATUS SUMMARY -->

</details>
