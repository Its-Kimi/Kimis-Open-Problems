import IRDCS.MainPolynomial

namespace IRDCS.Main98
open scoped BigOperators
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def pNumer : ℕ → ℕ
  | 9 => 29
  | 10 => 85
  | 11 => 51
  | 12 => 63
  | 13 => 86
  | 14 => 77
  | 16 => 179
  | 17 => 198
  | 18 => 176
  | 19 => 27
  | 20 => 179
  | 21 => 303
  | 22 => 336
  | 23 => 332
  | 24 => 238
  | _ => 0
def penalty (j : ℕ) : ℚ := (pNumer j : ℚ)/10000

theorem penalty_nonneg (j : ℕ) : 0 ≤ penalty j := by
  unfold penalty
  positivity

theorem squared_le_of_abs {s l : ℚ} (h : |s| ≤ l) : s^2 ≤ l^2 := by
  have hl : 0 ≤ l := (abs_nonneg s).trans h
  have hm := mul_nonneg (sub_nonneg.mpr h) (add_nonneg hl (abs_nonneg s))
  nlinarith [sq_abs s]

end IRDCS.Main98
