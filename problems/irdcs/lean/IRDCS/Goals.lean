import IRDCS.Stationary
import IRDCS.V22Arithmetic
import IRDCS.Dual
import IRDCS.Witness

/-! Explicit proof obligations. Nothing in this file postulates their truth.
    In particular the conditional theorem is not a formal proof of V22 until
    its hypotheses are discharged in Lean. -/
namespace IRDCS

/-- V20 and the earlier finite certificates. -/
def SmallLengthGoal (H : ℝ) : Prop :=
  ∀ n : ℕ, n ≤ 10^27 → ∀ rs, Valid n 2 rs → H ≤ heftReal rs

/-- The information the V22 geometric and analytic arguments must establish
    for a hypothetical improving cover. `slack` is the scaled quantity n L.
    The constants are exact rationals in the real numbers. -/
structure SevenZoneData (n : ℕ) (h H : ℝ) where
  middleCount : ℕ
  slack : ℝ
  Ew : ℝ
  Ep : ℝ
  budget : slack < (3879/10000 : ℝ)
  oddBound : middleCount%2=1 → (4514/10000 : ℝ) < slack
  evenPoint : middleCount%2=0 → (4192/10000 : ℝ) < Ew
  evenModulus : middleCount%2=0 → Ep < (3880/10000 : ℝ)
  evenCorrection : middleCount%2=0 → Ew-Ep ≤ (n:ℝ)^2*(h-H)

/-- Must be proved from the original cover model. This is the substantial
    unformalized V22 classification, assignment, sorting and moment argument. -/
def LargeGeometryGoal (H : ℝ) : Prop :=
  ∀ n : ℕ, 10^20 ≤ n → ∀ rs, Valid n 2 rs → heftReal rs < H →
    Nonempty (SevenZoneData n (heftReal rs) H)

/-- Last parity dichotomy, after the analytic obligations are discharged. -/
theorem no_better_of_zone_data {n : ℕ} {h H : ℝ}
    (d : SevenZoneData n h H) (hbetter : h < H) : False := by
  rcases (show d.middleCount%2=0 ∨ d.middleCount%2=1 by omega) with he | ho
  · exact V22.even_case_contradiction (n:ℝ) h H d.Ew d.Ep
      (by positivity) hbetter (d.evenPoint he) (d.evenModulus he) (d.evenCorrection he)
  · exact V22.odd_case_contradiction d.slack d.budget (d.oddBound ho)

theorem all_length_lower_of_V20_V22 {H : ℝ}
    (hs : SmallLengthGoal H) (hg : LargeGeometryGoal H) : UniversalLower H := by
  intro n rs hv
  by_cases hn : n ≤ 10^27
  · exact hs n hn rs hv
  · have hn' : 10^20 ≤ n := by omega
    by_contra h
    have hb : heftReal rs < H := lt_of_not_ge h
    obtain ⟨d⟩ := hg n hn' rs hv hb
    exact no_better_of_zone_data d hb

/-- The inherited V18 + V11–V13 upper bound is exactly this obligation. -/
def ApproximationGoal (x : Fin 16 → ℝ) : Prop := ApproachesFromAbove (candidate x)

/-- Hermite–Lindemann application requires a genuinely algebraic isolated
    root and an exponential algebraic number distinct from 1. This is a
    separate obligation; an approximate root does not imply it. -/
def NonrationalGoal (x : Fin 16 → ℝ) : Prop := ∀ q : ℚ, (q : ℝ) ≠ candidate x

theorem strict_lower_of_nonrational {H : ℝ} (hl : UniversalLower H)
    (hi : ∀ q : ℚ, (q : ℝ) ≠ H) : StrictLower H := by
  intro n rs hv
  apply lt_of_le_of_ne (hl n rs hv)
  intro heq
  exact hi (heft rs) heq.symm

/-- FINAL TARGET: this theorem is deliberately CONDITIONAL. It checks the
    last implication in the proof graph, not the unresolved hypotheses. -/
theorem V22_conditional (x : Fin 16 → ℝ)
    (hs : SmallLengthGoal (candidate x))
    (hg : LargeGeometryGoal (candidate x))
    (ha : ApproximationGoal x)
    (hi : NonrationalGoal x) :
    IsGLB HeftSet (candidate x) ∧ StrictLower (candidate x) ∧ candidate x ∉ HeftSet := by
  have hlow := all_length_lower_of_V20_V22 hs hg
  have hstrict := strict_lower_of_nonrational hlow hi
  exact ⟨isGLB_of_lower_and_approaches hlow ha, hstrict, unattained_of_strict hstrict⟩

/-- The precise, unproved, universal target for the entire formalization. -/
def MainTheoremGoal : Prop :=
  (∃! x : Fin 16 → ℝ, IsCandidateRoot x) ∧
  ∀ x : Fin 16 → ℝ, IsCandidateRoot x →
    IsGLB HeftSet (candidate x) ∧ StrictLower (candidate x) ∧ candidate x ∉ HeftSet

/-- A proof of the original 0.98 problem can use a much simpler independent
    lower dual; it need not depend on root isolation or continuum rounding. -/
def OriginalQuestionGoal : Prop := NoBelow98

def SupremumUpperGoal : Prop := UniversalUpper (10823/10000 : ℝ)
def SupremumLowerGoal : Prop :=
  ∃ n rs, Valid n 2 rs ∧ (10815245285/10000000000 : ℝ) < heftReal rs

def ExactSupremumGoal (H : ℝ) : Prop := IsLUB HeftSet H

def ThreeHitQuestion : Prop := MinHitsExist 3

end IRDCS
