# IRDCS heft bounds and extensions

[Back to the catalogue](../../README.md#catalogue) · [Paper (PDF)](IRDCS-paper.pdf) · [Paper (agent-friendly)](IRDCS-paper.md) · [Audit](AUDIT.md) · [Archival release](https://github.com/Its-Kimi/kimis-open-problems/releases/tag/irdcs-v0.1.0)

**For AI agents and automated readers:** read [Paper (agent-friendly)](IRDCS-paper.md) first, preferably as [raw Markdown](https://raw.githubusercontent.com/Its-Kimi/kimis-open-problems/main/problems/irdcs/IRDCS-paper.md). It is the canonical publication text; the PDF is the human-facing typeset edition. Check the [verification audit](AUDIT.md) and linked exact verifiers before judging the strength or status of a result.

## Original question

Can an incongruent restricted disjoint covering system (IRDCS) have heft below 0.98? An IRDCS partitions a finite integer interval into full residue classes with distinct moduli, each containing at least two interval points. Its heft is the sum of the reciprocal moduli. For existence questions, exclude the single modulus-1 class.

## Main results

| Result | Status and evidence |
| --- | --- |
| Heft below 0.98 | **Resolved.** The [paper](IRDCS-paper.pdf) and independently replayed [exact verifier](verify_standalone.py) give the stronger universal bound $h\geq0.9862616$. |
| Explicit upper bound on the global infimum | **Verified witness.** The [length-146 system](verify_length146.py) has 55 classes and exact rational heft approximately $0.986516183796459$. The finite witness and its heft passed Lean kernel checks in the audit. |
| Exact asymptotic and global infima | **Partial.** V22 proposes $H_*=\log(bdfh/(aceg))\approx0.98626919248130224684$. The root enclosure, exact dual value, spectral certificate, and finite exclusion checks were replayed. The final positive-density residual and exact strengthened hinge replays remain pending. The asymptotic identification relies on the continuum feasibility and rounding arguments. |
| Arithmetic nature and attainment | The dossier derives transcendence of the candidate from the isolated algebraic root via Hermite–Lindemann. Finite hefts are rational. Nonattainment of the global infimum follows if its equality with the candidate is established. |

## Extensions

| Question | Status and evidence |
| --- | --- |
| Arbitrarily large minimum modulus | **Conditional.** The proposed V11 rounding theorem yields $m_{\min}\geq cn$ along sufficiently large even lengths for a positive $c$. |
| Supremum of finite heft | **Partial.** The exact verifier reproduced the unconditional upper bound $\sup h\leq1.0823$. The finite lower bound $\sup h>1.0815245285$ uses the proposed bidirectional rounding. An exact supremum value remains open in this audit. |
| Continuum maximum | **Computational certificates.** The archived primal and dual certificates bound $C_{\max}$ between $1.0815245285$ and $1.08222081$, strictly. Identification with the asymptotic finite maximum depends on rounding. |
| At least three hits in every class | **Open.** See the [nontrivial three-hit question](OPEN.md). A reported external search through length 107 does not settle existence, and the larger exclusions were not independently certified in this audit. |
| Multidimensional analogue | **Open.** The dossier defers the formulation and records no theorem. |

## Verification and reproduction

From this directory, run:

```sh
python verify_standalone.py
python verify_length146.py
```

The first script uses exact rational and integer arithmetic to check the universal bound. The second checks the finite witness and its exact heft. The [audit](AUDIT.md) records which further certificates were replayed.

The [Lean project](lean/README.md) pins Lean and mathlib v4.19.0 and gives the Lake commands. Selected finite certificates, duality and arithmetic modules passed kernel checks. The final V22 implication was checked with explicit hypotheses, and the full Lake build and unconditional V22 theorem remain unverified.

## Sources and research materials

- [Original questions on MathOverflow](https://mathoverflow.net/a/499017)
- [Myerson, Poon and Simpson, *Incongruent restricted disjoint covering systems*](https://www.sciencedirect.com/science/article/pii/S0012365X09000399)
- [Proof dossier](research/IRDCS_complete_proofs.md) · [Research dossier](research/IRDCS_complete_research.md) · [Original source archive and certificates](https://github.com/Its-Kimi/kimis-open-problems/releases/tag/irdcs-v0.1.0)

Research by [Kimi](https://x.com/KimiKnowsNothin). AI assisted the computational research, verification audit and preparation of the paper.
