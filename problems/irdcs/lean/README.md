# IRDCS — Lean 4 verification addendum

This project supplements, rather than replaces, the original IRDCS research dossier. The combined archive preserves the original Markdown and original research source archive byte for byte.

**Main: Resolved. Extensions: Partial (1/2 established objectives verified).** The project pins Lean and mathlib v4.19.0. The [full build and kernel audit](https://github.com/Its-Kimi/Kimis-Open-Problems/actions/runs/46302588208) passed on 29 November 2026. The original 0.98 question is proved unconditionally; the stronger computer-assisted lower bound and the exact-infimum extension are not formalized end to end. See [the audit summary](../AUDIT.md) for the most recent verification and [the original audit notes](AUDIT_STATUS.md) for the archive's earlier checks.

## Original question

The theorem `IRDCS.Main98.original_question_proved : IRDCS.OriginalQuestionGoal` proves the universal bound

$$
h\geq 0.98.
$$

Its proof is independent of the exact-infimum candidate. [Main98.lean](IRDCS/Main98.lean) assembles the checked progression inequality and the penalty budget. [MainPolynomial.lean](IRDCS/MainPolynomial.lean) supplies the rational weight and moment identities; [MainCertificates.lean](IRDCS/MainCertificates.lean) combines the 87 generated Bernstein cells and the all-rank tail bound. [generate_main98.py](generate_main98.py) regenerates the certificate modules (SymPy and NumPy); every certificate identity and positivity claim is checked by Lean, not trusted from the generator. The audit reports only the standard axioms `propext`, `Classical.choice` and `Quot.sound`, with no proof placeholders or native-decision axioms.

## Proof graph

| Module | Contents | Status |
|---|---|---|
| `IRDCS/Basic.lean` | Full residue-class partition definition, rational heft, infimum/supremum logic, large-minimum-modulus corollary | Local compilation reported in the later audit |
| `IRDCS/Dual.lean` | Finite weak duality, both directions | Local compilation reported in the later audit |
| `IRDCS/FiniteCertificates.lean` | Soundness of finite rational certificates | Local compilation reported in the later audit |
| `IRDCS/ExampleCertificates.lean` | Exact archived lower/upper certificates at n=23 | Two length-23 certificates passed later kernel checks |
| `IRDCS/Witness.lean` | Explicit 55-class length-146 witness | Explicit finite witness and exact heft passed later kernel checks |
| `IRDCS/Stationary.lean` | All sixteen exact stationary equations, root box, log candidate, endpoint relation | Stationary equations elaborated in an audit copy; root existence/uniqueness open in Lean |
| `IRDCS/V22Arithmetic.lean` | Envelope identities, folded-grid moments, parity, signed moment algebra and final contradictions | Local compilation reported in the later audit |
| `IRDCS/Continuum.lean` | Measure LP and rounding/primal specifications | Specifications, not proofs |
| `IRDCS/Goals.lean` | Conditional exact-infimum theorem and formal goals | Conditional implication checked; extension obligations remain |
| [MainPolynomial](IRDCS/MainPolynomial.lean) | Exact rational moments and progression geometry | Kernel-verified |
| [MainCertificates](IRDCS/MainCertificates.lean) | Bernstein cells and universal progression bound | Kernel-verified |
| [Main98](IRDCS/Main98.lean) | Penalty budget and unconditional original theorem | Kernel-verified |

`MainTheoremGoal` is a proposition, not a proved theorem. `V22_conditional` has explicit hypotheses encoding major outstanding proofs. None are asserted as axioms. The absence of `sorry` does not mean the main goal is discharged. The project formally proves the original 0.98 problem, but not the stronger 0.9862616 bound, the global infimum, or the supremum bounds. The catalogue reports **Resolved** for the original result, **Resolved** for main Lean verification, and **Partial (1/2)** for extension Lean verification. The length-146 witness is fully checked; the established universal supremum upper bound is not. The five unfinished research objectives are excluded from formal coverage. Research completion is 2/7. These scopes are independent. See [main result verification](../README.md#main-result-verification) and [extension verification](../README.md#extension-verification) for the corresponding evidence and obligations.

## Build and inspect on a network-enabled Lean installation

From this directory:

```sh
lake update
lake exe cache get
lake build
lake env lean Audit.lean
python3 check_no_placeholders.py
```

The active [GitHub Actions workflow](../../../.github/workflows/irdcs-lean-audit.yml) runs the full build and audit. `Audit.lean` inspects axioms of proved theorems and exposes remaining extension goal declarations. Inspect the types as well as the axiom lists: explicit hypotheses are not axioms, but still must be proved to establish the main theorem.

`generate_stationary.py` reproduces the exact stationary equations using `audit/v22/root.json`; it requires SymPy. The independent Python audit logs in `audit/` are evidence of arithmetic checks, not Lean proof objects. The full original scripts and numerical data are in the original research source archive.
