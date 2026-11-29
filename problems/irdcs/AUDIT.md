# Verification status

## Reproduced checks

- The standalone exact verifier reproduced the universal lower bound of 0.9862616.
- The small-length exclusion through 4000 and the 79-block lattice replay through 10^27 completed under the documented candidate constraints.
- Independent exact checks reproduced the stationary-root enclosure, the eight kernel compatibility identities, the exact dual-value identity, and the spectral certificate.
- The supremum upper-bound verifier reproduced 1.0823. The continuum lower certificate above 1.0815245285 passed, and its transfer to integer covers depends on the rounding argument.

## Lean 4.19

The finite model, finite duality, certificate soundness, and exact-infimum arithmetic modules compiled using a local subset of pinned mathlib. Switching three finite checks to `decide +kernel` verified the two length-23 certificates and exact length-146 heft. The stationary equations elaborated in an audit copy with explicitly typed operations. The abstract final exact-infimum implication passed with four proof obligations as hypotheses. The full Lake build subsequently passed on 29 November 2026. [Preserved audit excerpt](lean/audit/original-question-kernel.log).

### Original question — end-to-end kernel verification

The [successful GitHub Actions audit](https://github.com/Its-Kimi/Kimis-Open-Problems/actions/runs/46302588208) checked commit `c8003f7a5c79ca542821225414fadb01ff266a5e` with Lean and mathlib v4.19.0. The complete independent polynomial-dual proof is in [Main98.lean](lean/IRDCS/Main98.lean). It uses exact rational identities, 87 Bernstein cells and an analytic tail and penalty estimate; finite checks use kernel reduction. The audited declarations `IRDCS.Main98.rational_lower98` and `IRDCS.Main98.original_question_proved` depend only on `propext`, `Classical.choice`, and `Quot.sound`. The placeholder scan passed. The latter theorem has type `IRDCS.OriginalQuestionGoal`, i.e. the universal lower bound 0.98 for nontrivial IRDCS. No additional hypotheses remain. This is a separate proof of the original question, not formal verification of the stronger 0.9862616 theorem or the exact-infimum extension.

The historical audit predates the repository's commit-metadata privacy rewrite. Its original run and preserved log remain historical evidence. The [equivalent rewritten commit](https://github.com/Its-Kimi/Kimis-Open-Problems/commit/6978ab31329ca49aae75f5b2cbd316e4fb3eb2ce) has the same Git tree as the audited commit; the current Lean source files, toolchain and Lake configuration were compared byte-for-byte against the audited versions. A metadata-only rewrite does not constitute a new kernel audit.

## Outstanding checks

The positive-density replay reached the final rank before interruption, leaving the combined residual check pending. The full exact strengthened hinge replay also remains pending. In Lean, `MainTheoremGoal` is a stated proposition. The finite exclusions, geometry, approximation, and nonrationality require end-to-end formal proofs.
