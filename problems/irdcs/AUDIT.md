# Verification status

## Reproduced checks

- The standalone exact verifier reproduced the universal lower bound of 0.9862616.
- The small-length exclusion through 4000 and the 79-block lattice replay through 10^27 completed under the documented candidate constraints.
- Independent exact checks reproduced the stationary-root enclosure, the eight kernel compatibility identities, the exact dual-value identity, and the spectral certificate.
- The supremum upper-bound verifier reproduced 1.0823. The continuum lower certificate above 1.0815245285 passed. Its transfer to integer covers is established in the [supremum transfer proof](research/supremum/ASYMPTOTIC_SUPREMUM.md).

## Exact infimum closure

**30 November 2026 — computer-assisted mathematical proof.** The [consolidated proof](research/exact-global-infimum/EXACT_GLOBAL_INFIMUM.md) completes the proposed all-length exclusion and the matching-based rounding argument. It establishes the exact global and asymptotic infima, strict inequality for every finite cover, transcendence and arbitrarily large minimum modulus. The original V22 archive and historical logs are preserved.

| Evidence | Replay result |
| --- | --- |
| [Root isolation and dual geometry](research/exact-global-infimum/logs/dual_geometry.log) | PASS: exact inequalities, parity and seven-zone geometry |
| [Strengthened hinge](research/exact-global-infimum/logs/hinge.log) | PASS: all ranks |
| [Small lengths](research/exact-global-infimum/logs/independent_small.log) | PASS: independent exact check of 3,999 lengths |
| [Lattice exclusion](research/exact-global-infimum/logs/lattice.log) | PASS: 79 contiguous blocks through $10^{27}$; five residual profiles excluded |
| [Spectral certificate](research/exact-global-infimum/logs/spectral_hardened.log) and [transport](research/exact-global-infimum/logs/transport.log) | PASS: hardened fixed-point checks and perturbation estimates |
| [Positive density and marginal residual](research/exact-global-infimum/logs/density.log) | PASS: 997,152 intervals |
| [Closure interfaces](research/exact-global-infimum/fresh/closure_interfaces.log) | PASS: common inputs, exact margins, clipping arithmetic and lattice constants |

The previously pending density residual and strengthened hinge computations are complete. Sections 6–7 of the proof supply the analytic upper-bound argument, including exact positive feasibility, simultaneous weighted matching and exact completion for both parities. The lower-bound branch is independent of rounding. These are mathematical arguments supported by exact computations, not an end-to-end kernel proof or an independently refereed publication.

[Reproduction commands and environment](research/exact-global-infimum/REPRODUCE.md) · [Original V22 archive](research/archives/irdcs_v22_exact_global_infimum.zip).

## Supremum transfer

**30 November 2026 — mathematical proof and fresh exact replay.** The [current supremum proof](research/supremum/ASYMPTOTIC_SUPREMUM.md) establishes bidirectional rounding, equality of the asymptotic finite maximum and the attained continuum maximum, and the strict lower bound for sufficiently large finite systems. The [primal replay](research/supremum/primal.log) checked 712 reflection orbits and 960 cells; the [dual replay](research/supremum/dual.log) checked 1,380,378 continuous evaluations and 4,069 small lengths. The resulting global bracket is $1.0815245285<H_{\sup}\leq1.0823$. Exact optimality and finite attainment are unresolved; end-to-end Lean verification and independent specialist review have not been obtained.

## Lean 4.19

The finite model, finite duality, certificate soundness, and exact-infimum arithmetic modules compiled using a local subset of pinned mathlib. Switching three finite checks to `decide +kernel` verified the two length-23 certificates and exact length-146 heft. The stationary equations elaborated in an audit copy with explicitly typed operations. The abstract final exact-infimum implication passed with four proof obligations as hypotheses. The full Lake build subsequently passed on 29 November 2026. [Preserved audit excerpt](lean/audit/original-question-kernel.log).

### Original question — end-to-end kernel verification

The [successful GitHub Actions audit](https://github.com/Its-Kimi/Kimis-Open-Problems/actions/runs/46302588208) checked commit `c8003f7a5c79ca542821225414fadb01ff266a5e` with Lean and mathlib v4.19.0. The complete independent polynomial-dual proof is in [Main98.lean](lean/IRDCS/Main98.lean). It uses exact rational identities, 87 Bernstein cells and an analytic tail and penalty estimate; finite checks use kernel reduction. The audited declarations `IRDCS.Main98.rational_lower98` and `IRDCS.Main98.original_question_proved` depend only on `propext`, `Classical.choice`, and `Quot.sound`. The placeholder scan passed. The latter theorem has type `IRDCS.OriginalQuestionGoal`, i.e. the universal lower bound 0.98 for nontrivial IRDCS. No additional hypotheses remain. This is a separate proof of the original question, not formal verification of the stronger 0.9862616 theorem or the exact-infimum extension.

The historical audit predates the repository's commit-metadata privacy rewrite. Its original run and preserved log remain historical evidence. The [equivalent rewritten commit](https://github.com/Its-Kimi/Kimis-Open-Problems/commit/6978ab31329ca49aae75f5b2cbd316e4fb3eb2ce) has the same Git tree as the audited commit; the current Lean source files, toolchain and Lake configuration were compared byte-for-byte against the audited versions. A metadata-only rewrite does not constitute a new kernel audit.

## Outstanding checks

The exact-infimum and large-minimum-modulus research results are established by the closure proof. In Lean, however, the finite exclusions, root and geometry certificates, primal feasibility, approximation, and nonrationality still require end-to-end formal proofs. The original kernel-verified 0.98 theorem is unchanged. No new Lean kernel audit is claimed by this closure. Independent specialist review of the new mathematical argument has not yet been obtained.

The exact supremum, three-hit existence and multidimensional extension remain unfinished research objectives; see the [structured inventory](status.json).
