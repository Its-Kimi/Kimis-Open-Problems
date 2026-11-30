# Verification audit

[Back to the problem](README.md) · [Canonical proof](latin-square-transversals-paper.md)

<!-- SPDX-License-Identifier: CC-BY-4.0 -->

## Scope and provenance

The objective is Conjecture 3 of [Ghafari and Wanless (arXiv:2607.17547v1)](https://arxiv.org/abs/2607.17547v1), not every question in that article. It is an existence statement for every even order at least 28. The published constructions cover order 28 and even orders 32 through 10,000. The present alternative construction covers the entire specified range, including 30 and orders above 10,000. A literature search on 30 November 2026 did not identify an earlier complete resolution; this is not a priority guarantee.

## Mathematical checks

The proof review checked the deviation congruence, strict bounds on the sum, the three distinguished row maxima, the finite trade identities, the parity insertion maps and the unbounded affine identities. The latter certify row, column and symbol coverage for every nonnegative integer parameter. For non-pinning, a nonidentical pair of affine functions has at most one possible equality parameter; exact rational arithmetic excludes simultaneous equality in every row. The exceptional order 30 has a separate direct trade construction and three explicit transversals.

## Fresh computational replay

On 30 November 2026, both programs were run using CPython 3.13.18:

- [Exact verifier](verify.py): local trade identities, extremal sums, affine threshold assignments and coefficients, finite reduction for deviation stability, and exclusion of common entries for all parameters. Expanded instances cover every even order 28–200 and the selected orders 10,000, 10,002, 10,004, 10,006, 100,000 and 100,002; these are additional sanity checks, not an exhaustive search to 100,002.
- [Independent checker](audit_independent.py): does not import the first checker. It constructs the base Latin squares directly, checks the integer row and column multiset trades, certifies deviation stability at exact affine breakpoints, tiles the parity classes with affine intervals, and uses rational roots to check total intersection. It also constructs and checks order 30 directly.

The two programs use the same published exact certificate data but distinct implementations. Both passed; see the [fresh log](verification.log). As a negative control, each checker rejected a deliberately corrupted order-30 witness with a repeated column. The constructive argument and exact finite certificate identities establish the theorem; the programs replay these identities. The manuscript appendix reproduces all the certificate data for direct inspection. Neither program is a formal proof kernel.

Certificate data SHA-256: `cf953914adae0b78d808197a75985b33d550b123645bad23e73a842741375243`.

## Outstanding checks

- No Lean formalization or kernel audit was performed; Lean is not installed in the audit environment.
- Independent human specialist review and publication peer review remain outstanding.
- The other research questions in the source paper were not investigated. No extension status or formal coverage is claimed for them.

## Editorial and reproducibility re-audit

The 30 November 2026 editorial revision identifies the mathematical field, combinatorics, in the publication header rather than assigning a generic document-type label. The proof, scope and exact certificate data are unchanged. The definition of a pinned entry explicitly requires a nonempty transversal set; the theorem states at least two transversals, no disjoint pair, and no pinned entry. The original source’s larger-order result and the finite diagnostic sampling range are now distinguished precisely. All twelve witness permutations and their affine parameters are printed in the manuscript appendix. The appendix is generated from the same canonical JSON data; run `python verify.py --check-paper-appendix` to reject any divergence.
