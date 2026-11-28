import IRDCS.Basic

/-! Algebraic and discrete steps of the final V22 argument.
    These theorems do not assert the missing analytic classification theorem. -/
namespace IRDCS.V22
open scoped BigOperators

def poly (A B C t : ℝ) : ℝ := A + B*t + C*t^2

theorem middle_envelope (A3 A5 W K R D t : ℝ) :
    poly A3 (-W + 4*K*R) (-3*K) t + poly A5 (-W) K (2*D-t) =
      A3+A5+2*K*R^2+(-2*W-4*K*R)*D+6*K*D^2-2*K*(t-(R-D))^2 := by
  unfold poly
  ring

theorem middle_envelope_bound (A3 A5 W K R D t : ℝ) (hK : 0 ≤ K) :
    poly A3 (-W+4*K*R) (-3*K) t + poly A5 (-W) K (2*D-t) ≤
      A3+A5+2*K*R^2+(-2*W-4*K*R)*D+6*K*D^2 := by
  rw [middle_envelope]
  have hs : 0 ≤ 2*K*(t-(R-D))^2 := by positivity
  linarith

theorem low_pair_envelope (A U D s : ℝ) :
    poly A (-U) 0 (D-s) + poly A (-U) 0 (D+s) = 2*A-2*U*D := by
  unfold poly
  ring

theorem high_pair_envelope (A1 A6 S D s : ℝ) :
    poly A1 (-S) 0 (D-s) + poly A6 (-S) 0 (D+s) = A1+A6-2*S*D := by
  unfold poly
  ring

theorem rank3_envelope (A0 A5 K W D s : ℝ) :
    poly A0 0 (-2*K) s + poly A5 (-W) K (2*D-s) +
      poly A5 (-W) K (2*D+s) = A0+2*A5-4*W*D+8*K*D^2 := by
  unfold poly
  ring

theorem rank4_envelope (A2 A5 K T W D s : ℝ) :
    poly A2 (-T) (-K) (D-s) + poly A2 (-T) (-K) (D+s) +
      poly A5 (-W) K (3*D-s) + poly A5 (-W) K (3*D+s) =
        2*A2+2*A5+(-2*T-6*W)*D+16*K*D^2 := by
  unfold poly
  ring

theorem rank5_envelope (A0 A4 A5 K U W D s : ℝ) :
    poly A0 0 (-2*K) s + poly A4 (-U) 0 (2*D-s) +
      poly A4 (-U) 0 (2*D+s) + poly A5 (-W) K (4*D-s) +
      poly A5 (-W) K (4*D+s) =
        A0+2*A4+2*A5+(-4*U-8*W)*D+32*K*D^2 := by
  unfold poly
  ring

/-! V22 equation (6): exact folded grid prefix sums.
    `odd=false`: 1,1,3,3,...; `odd=true`: 0,2,2,4,4,...
    These are the sorted absolute midpoint coordinates of even/odd intervals.
    The formulas below avoid subtraction in Nat. -/
def folded (odd : Bool) (x : ℕ) : ℕ :=
  match odd with
  | false => 2*(x/2)+1
  | true => 2*((x+1)/2)

def prefixMoment (odd : Bool) (B power : ℕ) : ℕ :=
  ∑ x ∈ Finset.range B, (folded odd x)^power

theorem prefix_succ (odd : Bool) (B power : ℕ) :
    prefixMoment odd (B+1) power = prefixMoment odd B power + (folded odd B)^power := by
  simp [prefixMoment, Finset.sum_range_succ]

theorem folded_even_first (B : ℕ) :
    2*prefixMoment false B 1 = B^2+B%2 := by
  induction B with
  | zero => simp [prefixMoment]
  | succ B ih =>
    change 2*prefixMoment false (B+1) 1 = (B+1)^2+(B+1)%2
    rw [prefix_succ]
    simp only [pow_one]
    rcases (show B%2=0 ∨ B%2=1 by omega) with hb | hb
    · have hnext : (B+1)%2=1 := by omega
      have hf : folded false B = B+1 := by simp only [folded]; omega
      rw [hnext,hf]
      rw [hb] at ih
      nlinarith
    · have hnext : (B+1)%2=0 := by omega
      have hf : folded false B = B := by simp only [folded]; omega
      rw [hnext,hf]
      rw [hb] at ih
      nlinarith

theorem folded_odd_first (B : ℕ) :
    2*prefixMoment true B 1 + B%2 = B^2 := by
  induction B with
  | zero => simp [prefixMoment]
  | succ B ih =>
    change 2*prefixMoment true (B+1) 1+(B+1)%2 = (B+1)^2
    rw [prefix_succ]
    simp only [pow_one]
    rcases (show B%2=0 ∨ B%2=1 by omega) with hb | hb
    · have hnext : (B+1)%2=1 := by omega
      have hf : folded true B = B := by simp only [folded]; omega
      rw [hnext,hf]
      rw [hb] at ih
      nlinarith
    · have hnext : (B+1)%2=0 := by omega
      have hf : folded true B = B+1 := by simp only [folded]; omega
      rw [hnext,hf]
      rw [hb] at ih
      nlinarith

theorem folded_even_second (B : ℕ) :
    3*prefixMoment false B 2 + B = B^3+3*(B%2)*B := by
  induction B with
  | zero => simp [prefixMoment]
  | succ B ih =>
    change 3*prefixMoment false (B+1) 2+(B+1) = (B+1)^3+3*((B+1)%2)*(B+1)
    rw [prefix_succ]
    rcases (show B%2=0 ∨ B%2=1 by omega) with hb | hb
    · have hnext : (B+1)%2=1 := by omega
      have hf : folded false B = B+1 := by simp only [folded]; omega
      rw [hnext,hf]
      rw [hb] at ih
      nlinarith
    · have hnext : (B+1)%2=0 := by omega
      have hf : folded false B = B := by simp only [folded]; omega
      rw [hnext,hf]
      rw [hb] at ih
      nlinarith

theorem folded_odd_second (B : ℕ) :
    3*prefixMoment true B 2+B+3*(B%2)*B = B^3+3*B := by
  induction B with
  | zero => simp [prefixMoment]
  | succ B ih =>
    change 3*prefixMoment true (B+1) 2+(B+1)+3*((B+1)%2)*(B+1) = (B+1)^3+3*(B+1)
    rw [prefix_succ]
    rcases (show B%2=0 ∨ B%2=1 by omega) with hb | hb
    · have hnext : (B+1)%2=1 := by omega
      have hf : folded true B = B := by simp only [folded]; omega
      rw [hnext,hf]
      rw [hb] at ih
      nlinarith
    · have hnext : (B+1)%2=0 := by omega
      have hf : folded true B = B+1 := by simp only [folded]; omega
      rw [hnext,hf]
      rw [hb] at ih
      nlinarith

/-- Integer divisibility step in the high and rank-four zone sorting. -/
theorem small_multiple_zero (N t d : ℤ) (hN : 4 < N) (hd0 : 0 ≤ d)
    (hd4 : d ≤ 4) (heq : N*t=d) : d=0 := by
  by_contra hn
  have hN0 : 0 ≤ N := by omega
  by_cases ht : t ≤ 0
  · have hh : N*t ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hN0 ht
    omega
  · have h1 : 1 ≤ t := by omega
    have hh := mul_le_mul_of_nonneg_left h1 hN0
    simp only [mul_one] at hh
    omega

theorem high_count_odd (n C L U N : ℕ) (hc : C%2=n%2)
    (hs : L+U=n+C) (hN : N+L=U+1) : N%2=1 := by omega

/-- Jump cost on the sorted folded grid: any nonzero even defect is ≥2. -/
theorem high_zone_defect_zero (d : ℕ) (hd : d%2=0) (slack c : ℝ)
    (hc : (1942/10000 : ℝ) ≤ c) (hs : slack < (3879/10000 : ℝ))
    (hcost : c*(d:ℝ) ≤ slack) : d=0 := by
  by_contra h0
  have h2 : 2 ≤ d := by omega
  have h2r : (2:ℝ) ≤ (d:ℝ) := by exact_mod_cast h2
  have hc0 : 0 ≤ c := by linarith
  have hmul := mul_le_mul_of_nonneg_left h2r hc0
  linarith

theorem low_zone_defect_le_four (d : ℕ) (hd : d%2=0) (slack c : ℝ)
    (hc : (687/10000 : ℝ) ≤ c) (hs : slack < (3879/10000 : ℝ))
    (hcost : c*(d:ℝ) ≤ slack) : d≤4 := by
  by_contra h0
  have h6 : 6 ≤ d := by omega
  have h6r : (6:ℝ) ≤ (d:ℝ) := by exact_mod_cast h6
  have hc0 : 0 ≤ c := by linarith
  have hmul := mul_le_mul_of_nonneg_left h6r hc0
  linarith

/-- Algebra behind the odd-middle signed-moment identity (Section 5). -/
theorem signed_moment_identity (σ b2 b3 b6 nv s : ℝ)
    (h : -σ*(b6+b2-b3)=3*σ*b3-2*(b3+nv)*σ-2*s) :
    2*s=σ*(b6+b2-2*nv) := by
  nlinarith only [h]

/-- Exact rational numerical margin, with deliberately outward-rounded data. -/
theorem odd_case_margin :
    (4514/10000 : ℚ) < 2*(19109074/10000000 : ℚ)*
      ((10278465/100000000 : ℚ)/2-1/100000)^2 /
      ((2234048/100000000 : ℚ)+1/100000) := by norm_num

theorem odd_case_contradiction (slack : ℝ)
    (hbudget : slack < (3879/10000 : ℝ))
    (hforced : (4514/10000 : ℝ) < slack) : False := by linarith

theorem even_case_contradiction (n h H Ew Ep : ℝ) (hn : 0 ≤ n)
    (hbetter : h < H) (hw : (4192/10000 : ℝ) < Ew)
    (hp : Ep < (3880/10000 : ℝ)) (hcorrection : Ew-Ep ≤ n^2*(h-H)) : False := by
  have hprod : n^2*(h-H) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (sq_nonneg n) (sub_nonpos.mpr hbetter.le)
  linarith

end IRDCS.V22
