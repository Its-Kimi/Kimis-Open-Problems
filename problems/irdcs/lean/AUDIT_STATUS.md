# Verification status — IRDCS Lean addendum

> Historical audit record. The compiler-unavailable statements below describe that earlier audit, not the current repository status. See the [later audit summary](../AUDIT.md) and [Lean overview](README.md) for subsequent local compilation, the successful full build, and the end-to-end original-question proof.

## Scope and trust boundary

The original research is preserved unchanged. The new Lean files are an attempt to express the claims precisely and prove elementary links in the proposed argument. The compiler was unavailable, so **zero Lean kernel-verified theorems are claimed**. The principal proposition `MainTheoremGoal` has not been proved. A successful build of the conditional theorem alone would not prove it either.

The finite model excludes trivial single-class covers; it uses {0,...,n-1}, which is equivalent to translating the original interval {1,...,n}. Every selected row is the entire residue class on that interval, not an arbitrary progression. Ranks of the continuous model are indexed by k+2. The Lean version was selected as v4.19.0. No extra axioms or proof placeholders have been introduced; major unfinished obligations are explicit propositions or theorem parameters. A text scan checks this convention, but is not a trusted proof check.

## Fresh executable audit (Python, exact arithmetic)

These are fresh executions in this turn of scripts recovered from the research archives. Exit status zero means the script's assertions passed, not that every surrounding argument is correct.

| Script | Fresh status | Scope |
|---|---|---|
| certify_root_tight.py | PASS | Exact algebraic enclosure, radius 10^-60 |
| verify_root.py | PASS | Earlier root verification |
| verify_kernel.py | PASS | Polynomial compatibility of the V18 contact kernel |
| verify_transfer.py | PASS | Transfer and correction inequalities |
| exact_dual_value.py | PASS | Symbolic dual value and envelope checks |
| high_rank_gap4000.py | PASS | Higher-rank inequalities (6–40) |
| hinge1000.py | PASS | Strengthened hinge inequalities |
| band_gap1000.py | PASS | Gap and quadrature budget inequalities |
| verify_zones.py | PASS | Seven-zone geometric classification inequalities |
| verify_polygons.py | PASS | Independent polygon classification; folded-prefix formulas tested for n≤100 |
| verify_length146.py | PASS | 55 classes, exact partition and exact rational heft |
| verify_profiles.py | PASS | Five surviving V20 profiles excluded |
| verify_lower.py | PASS | 712 reflection orbits; exact point and modulus densities in 960 cells; continuum heft >1.0815245285 |
| verify_lattice.py | TIMEOUT | No fresh completion of the full lattice scan; original archived pass not reclassified as fresh |
| verify_upper_tight.py | PARTIAL | 1,380,378 exact vertex evaluations passed; continuous upper and tail n≥4070 passed; fresh small-length phase not completed |

The V18 spectral and density certificates and V19 small-length exclusion were not freshly rerun in full. Their original logs remain in the research archive. No independent review of the entire analytic proof was completed. The finite witness and n=23 certificates were also checked using exact Python arithmetic before generating the Lean literals.

Fresh V22 margins: odd case lower 0.45145092879061494 vs budget 0.3879; even point correction lower 0.419208444158692 vs modulus correction upper 0.3879519167492649. These verify the numerical inequalities used by the final contradiction, not the unformalized theorem that all hypothetical improving covers yield those margins.

The length-146 witness has rational heft 141815007225717785884648616779831710277/143753350989097891060894451413015058880. The fresh supremum continuum lower bound is 1.0815245285130322 (rounded display). The fresh continuous upper check certifies <1.08222081. The archived discrete upper bound 1.0823 still requires the separate small-length phase, not completed freshly here.

## Remaining Lean obligations

1. Root isolation, algebraicity and nonzero log argument (V17–V20); connect exact certificates to these theorems.
2. Continuous dual validity and exact dual value, including all rank ranges and geometric partition exhaustiveness.
3. V18 positive continuum construction, contact-kernel and spectral right-inverse proofs.
4. V11–V13 weighted matching, reservoir/absorption, smoothing and rounding proofs; verify that the objective-preserving extension is valid for maximization. Formalize compactness for the claimed asymptotic optimum. These are crucial for the upper bound on the infimum and extension III, and for the supremum lower bound.
5. V19–V20 finite exclusions and the soundness/completeness of the lattice enumeration; replace Python checks with verified certificate reflection.
6. V22 finite-to-continuum rigidity, geometric classification, sorting and parity margins from the actual finite model (`LargeGeometryGoal`). The last scalar contradiction alone is insufficient.
7. Conclude the exact infimum, irrationality/transcendence (Hermite–Lindemann) and nonattainment without assuming the intended conclusion. Separately verify the original 0.98 universal bound, which does not need the primal or rounding theorem.
8. Formalize the supremum certificates and its still-open exact value. Three-hit existence and the multidimensional extension remain open.

**Conclusion:** fresh exact computations corroborate many of the archived certificate claims. They do not prove the entire V22 result, and the Lean source is currently uncompiled. There is no basis yet for describing the research as Lean-certified.
