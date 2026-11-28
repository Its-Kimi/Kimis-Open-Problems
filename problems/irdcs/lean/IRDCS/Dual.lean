import IRDCS.Basic

/-! The elementary finite LP dual lemma shared by the infimum and supremum.
    The geometric certificates must separately establish the per-row bounds. -/
namespace IRDCS
open scoped BigOperators

def pointSum (n : ℕ) (w : ℕ → ℚ) : ℚ := ∑ x ∈ Finset.range n, w x

def rowSum (n : ℕ) (r : Row) (w : ℕ → ℚ) : ℚ := ∑ x ∈ hits n r, w x

def penaltySum (n : ℕ) (p : ℕ → ℚ) : ℚ := ∑ m ∈ Finset.range n, p m

theorem exact_cover_weight_identity {n k : ℕ} {rs : Finset Row}
    (hv : Valid n k rs) (w : ℕ → ℚ) :
    (∑ r ∈ rs, rowSum n r w) = pointSum n w := by
  classical
  simp only [rowSum, pointSum, hits, Finset.sum_filter]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro x hx
  rw [← Finset.sum_filter]
  have hcard : (rs.filter (fun r => Contains r x)).card = 1 := hv.2.2.2.2 x hx
  simp [Finset.sum_const, hcard]

theorem modulus_penalty_le {n k : ℕ} {rs : Finset Row}
    (hv : Valid n k rs) (p : ℕ → ℚ) (hp : ∀ m, 0 ≤ p m) :
    (∑ r ∈ rs, p r.modulus) ≤ penaltySum n p := by
  classical
  have hs : rs.image Row.modulus ⊆ Finset.range n := by
    intro m hm
    obtain ⟨r, hr, rfl⟩ := Finset.mem_image.mp hm
    exact Finset.mem_range.mpr (hv.2.2.1 r hr).2.2.1
  have hi : (∑ m ∈ rs.image Row.modulus, p m) = (∑ r ∈ rs, p r.modulus) := by
    apply Finset.sum_image
    intro a ha b hb hab
    exact hv.2.2.2.1 a ha b hb hab
  rw [← hi]
  exact Finset.sum_le_sum_of_subset_of_nonneg hs (by intro m hm hnot; exact hp m)

/-- Weak duality for minimization, in the unscaled finite convention. -/
theorem finite_lower_dual {n k : ℕ} {rs : Finset Row}
    (hv : Valid n k rs) (w p : ℕ → ℚ) (hp : ∀ m, 0 ≤ p m)
    (hrow : ∀ r ∈ rs, rowSum n r w ≤ (1 : ℚ) / (r.modulus : ℚ) + p r.modulus) :
    pointSum n w - penaltySum n p ≤ heft rs := by
  have hsum : (∑ r ∈ rs, rowSum n r w) ≤
      ∑ r ∈ rs, ((1 : ℚ) / (r.modulus : ℚ) + p r.modulus) :=
    Finset.sum_le_sum hrow
  rw [exact_cover_weight_identity hv w, Finset.sum_add_distrib] at hsum
  have hp' := modulus_penalty_le hv p hp
  unfold heft
  linarith

/-- Weak duality for maximization. Note the opposite signs on row constraints. -/
theorem finite_upper_dual {n k : ℕ} {rs : Finset Row}
    (hv : Valid n k rs) (w p : ℕ → ℚ) (hp : ∀ m, 0 ≤ p m)
    (hrow : ∀ r ∈ rs, (1 : ℚ) / (r.modulus : ℚ) ≤ rowSum n r w + p r.modulus) :
    heft rs ≤ pointSum n w + penaltySum n p := by
  have hsum : (∑ r ∈ rs, (1 : ℚ) / (r.modulus : ℚ)) ≤
      ∑ r ∈ rs, (rowSum n r w + p r.modulus) := Finset.sum_le_sum hrow
  rw [Finset.sum_add_distrib, exact_cover_weight_identity hv w] at hsum
  have hp' := modulus_penalty_le hv p hp
  unfold heft
  linarith

end IRDCS
