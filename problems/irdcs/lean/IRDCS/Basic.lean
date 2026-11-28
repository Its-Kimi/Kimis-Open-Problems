import Mathlib

/-! The finite problem, with the whole residue class (not an arbitrary AP).
    The interval is {0,...,n-1}; translate by one for the paper's convention.
    We explicitly exclude trivial one-row covers. -/
namespace IRDCS
open scoped BigOperators

structure Row where
  residue : ℕ
  modulus : ℕ
  deriving DecidableEq, Repr

def Contains (r : Row) (x : ℕ) : Prop := x % r.modulus = r.residue

instance (r : Row) (x : ℕ) : Decidable (Contains r x) :=
  inferInstanceAs (Decidable (x % r.modulus = r.residue))

def hits (n : ℕ) (r : Row) : Finset ℕ :=
  (Finset.range n).filter (Contains r)

def multiplicity (rs : Finset Row) (x : ℕ) : ℕ :=
  (rs.filter (fun r => Contains r x)).card

def Valid (n k : ℕ) (rs : Finset Row) : Prop :=
  2 ≤ n ∧ 2 ≤ rs.card ∧
  (∀ r ∈ rs, 0 < r.modulus ∧ r.residue < r.modulus ∧ r.modulus < n ∧ k ≤ (hits n r).card) ∧
  (∀ r ∈ rs, ∀ s ∈ rs, r.modulus = s.modulus → r = s) ∧
  (∀ x ∈ Finset.range n, multiplicity rs x = 1)

instance (n k : ℕ) (rs : Finset Row) : Decidable (Valid n k rs) := by
  unfold Valid
  infer_instance

def heft (rs : Finset Row) : ℚ :=
  ∑ r ∈ rs, (1 : ℚ) / (r.modulus : ℚ)

noncomputable def heftReal (rs : Finset Row) : ℝ := (heft rs : ℝ)

def HeftSet : Set ℝ := {h | ∃ n rs, Valid n 2 rs ∧ h = heftReal rs}

def UniversalLower (H : ℝ) : Prop := ∀ n rs, Valid n 2 rs → H ≤ heftReal rs

def StrictLower (H : ℝ) : Prop := ∀ n rs, Valid n 2 rs → H < heftReal rs

def UniversalUpper (H : ℝ) : Prop := ∀ n rs, Valid n 2 rs → heftReal rs ≤ H

def ApproachesFromAbove (H : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ n rs, Valid n 2 rs ∧ heftReal rs < H + ε

def ApproachesFromBelow (H : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ n rs, Valid n 2 rs ∧ H - ε < heftReal rs

def ArbitrarilyLargeMinModulus : Prop :=
  ∀ M : ℕ, ∃ n rs, Valid n 2 rs ∧ ∀ r ∈ rs, M < r.modulus

def MinHitsExist (k : ℕ) : Prop := ∃ n rs, Valid n k rs

theorem mem_hits_iff (n : ℕ) (r : Row) (x : ℕ) :
    x ∈ hits n r ↔ x < n ∧ x % r.modulus = r.residue := by
  simp [hits, Contains]

theorem valid_weaken {n k j : ℕ} {rs : Finset Row} (hj : j ≤ k)
    (h : Valid n k rs) : Valid n j rs := by
  rcases h with ⟨hn, hc, hr, hm, hx⟩
  refine ⟨hn, hc, ?_, hm, hx⟩
  intro r hmem
  obtain ⟨hpos, ha, hmod, hcard⟩ := hr r hmem
  exact ⟨hpos, ha, hmod, le_trans hj hcard⟩

theorem minHits_monotone {j k : ℕ} (hj : j ≤ k) :
    MinHitsExist k → MinHitsExist j := by
  rintro ⟨n, rs, h⟩
  exact ⟨n, rs, valid_weaken hj h⟩

/-- The arithmetic consequence of V11, without pretending to prove rounding. -/
theorem large_min_modulus_of_scaling
    (h : ∃ c : ℝ, 0 < c ∧ ∃ N : ℕ,
      ∀ n : ℕ, N ≤ n → n % 2 = 0 →
        ∃ rs, Valid n 2 rs ∧ ∀ r ∈ rs, c * (n : ℝ) ≤ (r.modulus : ℝ)) :
    ArbitrarilyLargeMinModulus := by
  obtain ⟨c, hc, N, hN⟩ := h
  intro M
  obtain ⟨k, hk⟩ := exists_nat_gt ((M : ℝ) / c)
  let n : ℕ := 2 * (N + k + 1)
  have hn : N ≤ n := by dsimp [n]; omega
  have he : n % 2 = 0 := by dsimp [n]; omega
  have hkn : k ≤ n := by dsimp [n]; omega
  obtain ⟨rs, hv, hmod⟩ := hN n hn he
  refine ⟨n, rs, hv, ?_⟩
  intro r hr
  have hkc : (M : ℝ) < (k : ℝ) * c := (div_lt_iff₀ hc).mp hk
  have hknR : (k : ℝ) ≤ (n : ℝ) := by exact_mod_cast hkn
  have hscale := mul_le_mul_of_nonneg_left hknR hc.le
  have hlt : (M : ℝ) < (r.modulus : ℝ) := by
    calc
      (M : ℝ) < c * (k : ℝ) := by simpa [mul_comm] using hkc
      _ ≤ c * (n : ℝ) := hscale
      _ ≤ (r.modulus : ℝ) := hmod r hr
  exact_mod_cast hlt

/-- If the lower and approximation lemmas are actually proved, the infimum
    follows, with no numerical-precision assumption. -/
theorem isGLB_of_lower_and_approaches {H : ℝ}
    (hl : UniversalLower H) (ha : ApproachesFromAbove H) : IsGLB HeftSet H := by
  constructor
  · intro x hx
    obtain ⟨n, rs, hv, rfl⟩ := hx
    exact hl n rs hv
  · intro b hb
    by_contra h
    have hbH : H < b := lt_of_not_ge h
    obtain ⟨n, rs, hv, hcost⟩ := ha (b - H) (sub_pos.mpr hbH)
    have hx : heftReal rs ∈ HeftSet := ⟨n, rs, hv, rfl⟩
    have hbound := hb hx
    linarith

theorem isLUB_of_upper_and_approaches {H : ℝ}
    (hu : UniversalUpper H) (ha : ApproachesFromBelow H) : IsLUB HeftSet H := by
  constructor
  · intro x hx
    obtain ⟨n, rs, hv, rfl⟩ := hx
    exact hu n rs hv
  · intro b hb
    by_contra h
    have hHb : b < H := lt_of_not_ge h
    obtain ⟨n, rs, hv, hcost⟩ := ha (H - b) (sub_pos.mpr hHb)
    have hx : heftReal rs ∈ HeftSet := ⟨n, rs, hv, rfl⟩
    have hbound := hb hx
    linarith

theorem unattained_of_strict {H : ℝ} (h : StrictLower H) : H ∉ HeftSet := by
  rintro ⟨n, rs, hv, heq⟩
  have hh := h n rs hv
  linarith

/-- This is the original 0.98 problem, phrased in the exact finite model. -/
def NoBelow98 : Prop := UniversalLower (98 / 100 : ℝ)

theorem noBelow98_of_lower {H : ℝ} (hH : (98 / 100 : ℝ) ≤ H)
    (hl : UniversalLower H) : NoBelow98 := by
  intro n rs hv
  exact le_trans hH (hl n rs hv)

end IRDCS
