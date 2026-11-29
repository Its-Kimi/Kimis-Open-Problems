# Verification status

## Reproduced checks

- The standalone exact verifier reproduced the universal lower bound of 0.9862616.
- The small-length exclusion through 4000 and the 79-block lattice replay through 10^27 completed under the documented candidate constraints.
- Independent exact checks reproduced the stationary-root enclosure, the eight kernel compatibility identities, the exact dual-value identity, and the spectral certificate.
- The supremum upper-bound verifier reproduced 1.0823. The continuum lower certificate above 1.0815245285 passed, and its transfer to integer covers depends on the rounding argument.

## Lean 4.19

The finite model, finite duality, certificate soundness, and exact-infimum arithmetic modules compiled using a local subset of pinned mathlib. Switching three finite checks to `decide +kernel` verified the two length-23 certificates and exact length-146 heft. The stationary equations elaborated in an audit copy with explicitly typed operations. The abstract final exact-infimum implication passed with four proof obligations as hypotheses. The full Lake build remains unverified.

## Outstanding checks

The positive-density replay reached the final rank before interruption, leaving the combined residual check pending. The full exact strengthened hinge replay also remains pending. In Lean, `MainTheoremGoal` is a stated proposition. The finite exclusions, geometry, approximation, and nonrationality require end-to-end formal proofs.
