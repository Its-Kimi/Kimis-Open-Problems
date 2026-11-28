# Kimis Open Problems

A research notebook for mathematical problems and physics investigations. Each entry states the result or question, records what has been verified, and links to the paper, code, or data needed to check it.

- **Resolved** — proofs and counterexamples.
- **Partial** — established progress.
- **Open** — published ongoing investigations.

## Catalogue

| Problem | Field | Status | Verification |
| --- | --- | --- | --- |
| [Can an IRDCS have heft below 0.98?](IRDCS-paper.md) | Number theory · combinatorics | **Resolved** | Exact computational proof of the stronger bound $h\geq0.9862616$ |
| [Exact global IRDCS infimum](AUDIT.md) | Number theory · combinatorics | **Partial** | V22 candidate with several independently replayed certificates |
| [IRDCS with at least three points in every class](OPEN.md) | Combinatorics | **Open** | Published question and scope |

## IRDCS

[Paper (PDF)](IRDCS-paper.pdf) · [Paper source](IRDCS-paper.md) · [Lower-bound verifier](verify_standalone.py) · [Length-146 witness](verify_length146.py) · [Audit](AUDIT.md) · [Full research and Lean bundle](https://github.com/Its-Kimi/kimis-open-problems/releases/tag/irdcs-v0.1.0)

The verification column records the evidence for each result. A Lean-checked component and a computer-assisted proof are reported at their respective scopes.
