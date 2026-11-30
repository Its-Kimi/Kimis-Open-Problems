# IRDCS — Research revisions

[Problem overview](../README.md) · [Paper + extensions (PDF)](../IRDCS-paper.pdf) · [Verification audit](../AUDIT.md) · [Complete proof dossier](IRDCS_complete_proofs.md)

This index presents the archived research manuscripts by mathematical contribution. Original version IDs and source files are retained for provenance. A latest revision is not necessarily a completed or verified result.

## Current exact-infimum proof

**Exact global infimum — 30 November 2026 closure**

[Complete proof](exact-global-infimum/EXACT_GLOBAL_INFIMUM.md) · [Replay instructions](exact-global-infimum/REPRODUCE.md) · [Verification audit](../AUDIT.md#exact-infimum-closure)

The consolidated proof establishes the exact global and asymptotic infima, transcendence, nonattainment and arbitrarily large minimum modulus. It completes the V22 certificate chain and supplies the analytic upper-bound proof. Full formalization in Lean remains partial.

## Current supremum bounds

[Integer transfer and asymptotic characterization](supremum/ASYMPTOTIC_SUPREMUM.md) · [Fresh audit](../AUDIT.md#supremum-transfer)

The continuum maximum equals the asymptotic maximum of finite hefts and is attained in the measure LP. The strict lower bound transfers to finite covers. The exact numerical optimum and global attainment remain open.

## Latest archived revisions

**Exact global infimum — Latest archived revision**

[Exact global infimum — proposed all-length proof](IRDCS_complete_proofs.md#exact-global-infimum--proposed-all-length-proof) · [Original archive](archives/irdcs_v22_exact_global_infimum.zip)

Original ID: V22 · Manuscript dated 27 November 2026.

This is the historical all-length manuscript whose proof obligations are discharged in the current closure above. The original archive is retained unchanged.

**Supremum — Latest archived revision of a separate investigation**

[Supremum — current bounds and proposed proof](IRDCS_complete_proofs.md#supremum--current-bounds-and-proposed-proof) · [Original archive](archives/irdcs_supremum_v1.zip)

Original ID: Supremum V1 · Manuscript dated 27 November 2026.

The universal upper bound is established by the reproduced computational argument. The current supremum proof above discharges the proposed integer-transfer step; the exact supremum remains unfinished. Its version numbering is independent of the exact-infimum sequence.

## Current publication and later verification

The [published paper](../IRDCS-paper.md) preserves the standalone lower bound 0.9862616 and summarizes the exact-infimum closure. The [29 November 2026 Lean kernel audit](../lean/README.md#original-question) establishes the original 0.98 question independently. This is a later formal-verification milestone, not a new exact-infimum manuscript or a verification of the full latest archive. See [History](../../../HISTORY.md) for publication and verification dates.

<details>
<summary>Earlier revisions and inherited arguments</summary>

The following records are in descending version order within the infimum-related lineage; supporting arguments remain relevant where cited by later manuscripts. Older version numbers do not by themselves imply that a mathematical argument is obsolete.

| Research contribution | Original ID | Role |
| --- | --- | --- |
| [Odd-parity certificates and super-geometric finite exclusion](IRDCS_complete_proofs.md#v21-parity-certificates-and-super-geometric-exclusion) | V21 | Earlier finite-exclusion revision through 10²⁵⁰. |
| [Symbolic dual-value identity and exact lattice exclusion](IRDCS_complete_proofs.md#v20-symbolic-dual-value-identity-and-exact-lattice-exclusion) | V20 | Inherited exact dual and finite exclusion. |
| [Exact dual equality and finite rigidity](IRDCS_complete_proofs.md#v19-exact-dual-equality-and-finite-rigidity) | V19 | Supporting argument. |
| [Exact positive primal feasibility](IRDCS_complete_proofs.md#v18-exact-positive-primal-feasibility) | V18 | Supporting continuum construction. |
| [Isolated algebraic candidate](IRDCS_complete_proofs.md#v17-original-isolated-algebraic-candidate) | V17 | Earlier candidate; see inherited contact problem. |
| [Exact rational bands](IRDCS_complete_proofs.md#v16-exact-rational-bands) | V16 | Historical intermediate revision. |
| [Four-band structure](IRDCS_complete_proofs.md#v15-four-band-structure) | V15 | Historical intermediate revision. |
| [Strong duality and quantitative repair](IRDCS_complete_proofs.md#v14-strong-duality-and-quantitative-repair) | V14 | Inherited supporting argument. |
| [Measure LP, compactness and generalized rounding](IRDCS_complete_proofs.md#v13-measure-lp-compactness-and-generalized-rounding) | V13 | Historical rounding bridge; the required finite-rank case is established in the closure. |
| [Certified bounds](IRDCS_complete_proofs.md#v12-certified-bounds) | V12 | Historical bounds. |
| [Asymptotic rounding, spectral repair and absorption](IRDCS_complete_proofs.md#v11-asymptotic-rounding-spectral-repair-and-absorption) | V11 | Historical rounding argument; superseded for the infimum by the closure. |
| [Lower-bound certificate](IRDCS_complete_proofs.md#v11-lower-bound-certificate) | V11 | Supporting lower-bound argument. |

The [algebraic root and contact problem](IRDCS_complete_proofs.md#v17-candidate-as-inherited-by-v18-algebraic-root-and-contact-problem) is the inherited form of the V17 candidate used by V18.

</details>

## Source and reproduction

[Complete research dossier](IRDCS_complete_research.md) · [Source manifest](IRDCS_source_manifest.json) · [Original archives](archives/)

The source manifest records the original version IDs, paths and hashes. The dossier also preserves original reproduction instructions, code and logs. These are historical evidence, not newly verified results.
