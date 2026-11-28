# IRDCS — Lean 4 verification addendum

This project supplements, rather than replaces, the original IRDCS research dossier. The combined archive preserves the original Markdown and original research source archive byte for byte.

**Status: partial formalization.** The project pins Lean and mathlib v4.19.0. Selected modules and finite certificates passed a later kernel audit with the fixes in this repository. A full Lake build and the unconditional V22 theorem remain open verification items. See [the audit summary](../AUDIT.md) for the most recent verification and [the original audit notes](AUDIT_STATUS.md) for the archive's earlier checks.

## Proof graph

| Module | Contents | Status |
|---|---|---|
| `IRDCS/Basic.lean` | Full residue-class partition definition, rational heft, infimum/supremum logic, large-minimum-modulus corollary | Draft proof terms |
| `IRDCS/Dual.lean` | Finite weak duality, both directions | Draft proof terms |
| `IRDCS/FiniteCertificates.lean` | Soundness of finite rational certificates | Draft proof terms |
| `IRDCS/ExampleCertificates.lean` | Exact archived lower/upper certificates at n=23 | Draft proof terms; separately checked arithmetic |
| `IRDCS/Witness.lean` | Explicit 55-class length-146 witness | Draft decidable proof; separately verified |
| `IRDCS/Stationary.lean` | All sixteen exact stationary equations, root box, log candidate, endpoint relation | Definition + draft elementary proof; root existence/uniqueness open in Lean |
| `IRDCS/V22Arithmetic.lean` | Envelope identities, folded-grid moments, parity, signed moment algebra and final contradictions | Draft proof terms |
| `IRDCS/Continuum.lean` | Measure LP and rounding/primal specifications | Specifications, not proofs |
| `IRDCS/Goals.lean` | Conditional V22 theorem and unproved end-to-end goals | Conditional only |

`MainTheoremGoal` is a proposition, not a proved theorem. `V22_conditional` has explicit hypotheses encoding major outstanding proofs. None are asserted as axioms. The absence of `sorry` does not mean the main goal is discharged. The project does not formally prove the original 0.98 problem, the global infimum, or the supremum bounds.

## Build and inspect on a network-enabled Lean installation

From this directory:

```sh
lake update
lake exe cache get
lake build
lake env lean Audit.lean
python3 check_no_placeholders.py
```

The Lean workflow template records the intended CI steps for a checkout whose project is at the repository root. `Audit.lean` inspects axioms of draft theorems and exposes the remaining goal declarations. Inspect the types as well as the axiom lists: explicit hypotheses are not axioms, but still must be proved to establish the main theorem.

`generate_stationary.py` reproduces the exact stationary equations using `audit/v22/root.json`; it requires SymPy. The independent Python audit logs in `audit/` are evidence of arithmetic checks, not Lean proof objects. The full original scripts and numerical data are in the original research source archive.
