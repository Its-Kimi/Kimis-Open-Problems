import IRDCS.Basic

/-! Specification of the measure LP. Ranks are indexed by k+2 so that no
    unsupported rank 0 or 1 may accidentally be used. The measure and
    rounding theorems are not asserted in this file. -/
namespace IRDCS.Continuum
open MeasureTheory
open scoped ENNReal BigOperators

def domain (k : ℕ) : Set (ℝ × ℝ) :=
  {z | 0 ≤ z.1 ∧ z.1 ≤ z.2 ∧
    z.1 + ((k+1:ℕ):ℝ)*z.2 ≤ 1 ∧
    1 ≤ z.1 + ((k+2:ℕ):ℝ)*z.2}

noncomputable def unitMeasure : Measure ℝ := volume.restrict (Set.Icc (0:ℝ) 1)

noncomputable def pointMarginal (μ : ℕ → Measure (ℝ × ℝ)) : Measure ℝ :=
  Measure.sum (fun k : ℕ => Measure.sum (fun j : Fin (k+2) =>
    Measure.map (fun z : ℝ × ℝ => z.1 + ((j.val:ℕ):ℝ)*z.2) (μ k)))

noncomputable def modulusMarginal (μ : ℕ → Measure (ℝ × ℝ)) : Measure ℝ :=
  Measure.sum (fun k => Measure.map Prod.snd (μ k))

def Feasible (c : ℝ≥0∞) (μ : ℕ → Measure (ℝ × ℝ)) : Prop :=
  (∀ k, μ k (domain k)ᶜ = 0) ∧
  c • unitMeasure + pointMarginal μ = unitMeasure ∧
  modulusMarginal μ ≤ unitMeasure

noncomputable def cost (c : ℝ≥0∞) (μ : ℕ → Measure (ℝ × ℝ)) : ℝ≥0∞ :=
  c + ∑' k : ℕ, ∫⁻ z, ENNReal.ofReal (1/z.2) ∂(μ k)

/-- The main rounding claim, deliberately a proposition, not a proof.
    Restrict to finite cost. This is the objective-preserving version. -/
def RoundingGoal : Prop := ∀ c μ, Feasible c μ → cost c μ < ∞ →
  ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N,
    ∃ rs, IRDCS.Valid n 2 rs ∧ |IRDCS.heftReal rs - (cost c μ).toReal| < ε

/-- V18 exact primal feasibility at the algebraic candidate is another
    independent analytic proof obligation. -/
def PrimalGoal (H : ℝ) : Prop := ∃ c μ, Feasible c μ ∧ cost c μ < ∞ ∧ (cost c μ).toReal = H

end IRDCS.Continuum
