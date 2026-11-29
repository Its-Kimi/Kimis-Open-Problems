import IRDCS.Dual

/-! A rational polynomial dual for the original 0.98 question.
    This is independent of the exact-infimum investigation. -/
namespace IRDCS.Main98
open scoped BigOperators

def weight (t : ℚ) : ℚ :=
  (18556 : ℚ)/10000 - (44080 : ℚ)/10000*t^2 +
    (41500 : ℚ)/10000*t^4 - (15934 : ℚ)/10000*t^6

def C : ℚ := 1001/1000

def I : ℚ := 103807/105000

/-- Scaled sum of the even sixth-degree polynomial over a centered progression.
    u = k*d, z = s². -/
def mass (u d z : ℚ) : ℚ :=
  u * ((18556 : ℚ)/10000 -
    (44080 : ℚ)/10000*(z+(u^2-d^2)/3) +
    (41500 : ℚ)/10000*(z^2+2*z*(u^2-d^2)+(u^2-d^2)*(3*u^2-7*d^2)/15) -
    (15934 : ℚ)/10000*(z^3+5*z^2*(u^2-d^2)+
      z*(u^2-d^2)*(3*u^2-7*d^2)+(u^2-d^2)*(3*u^4-18*u^2*d^2+31*d^4)/21))

theorem progression_mass (k : ℕ) (d s : ℚ) :
    d * (∑ i ∈ Finset.range k, weight (s+(2*(i:ℚ)-(k:ℚ)+1)*d)) =
      mass ((k:ℚ)*d) d (s^2) := by
  induction k generalizing s with
  | zero => simp [mass]
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add]
    have hsum : (∑ i ∈ Finset.range k, weight (s+(2*(i:ℚ)-((k+1:ℕ):ℚ)+1)*d)) =
        ∑ i ∈ Finset.range k, weight ((s-d)+(2*(i:ℚ)-(k:ℚ)+1)*d) := by
      apply Finset.sum_congr rfl
      intro i hi
      congr 1
      push_cast
      ring
    rw [hsum, ih (s-d)]
    push_cast
    unfold mass weight
    ring

def coord (n x : ℕ) : ℚ := (2*(x:ℚ)+1)/(n:ℚ)-1

theorem unitCoord {lo hi q : ℚ} (hl : lo ≤ q) (hh : q ≤ hi) :
    ∃ t : ℚ, 0 ≤ t ∧ t ≤ 1 ∧ q = lo+(hi-lo)*t := by
  by_cases he : hi = lo
  · have hq : q = lo := by linarith
    refine ⟨0, by norm_num, by norm_num, ?_⟩
    simp [hq]
  · have hp : 0 < hi-lo := sub_pos.mpr (lt_of_le_of_ne (le_trans hl hh) (Ne.symm he))
    refine ⟨(q-lo)/(hi-lo), div_nonneg (sub_nonneg.mpr hl) hp.le, ?_, ?_⟩
    · exact (div_le_iff₀ hp).2 (by linarith)
    · field_simp [hp.ne']
      <;> ring

/-- Exact enumeration of a full residue class by its successive hits. -/
theorem hits_progression (n : ℕ) (r : Row)
    (hm : 0 < r.modulus) (ha : r.residue < r.modulus) (hmn : r.modulus < n) :
    hits n r = (Finset.range ((n-1-r.residue)/r.modulus+1)).image
      (fun i => r.residue+i*r.modulus) := by
  have han : r.residue < n := lt_trans ha hmn
  ext x
  simp only [mem_hits_iff, Finset.mem_image, Finset.mem_range]
  constructor
  · rintro ⟨hx, hxmod⟩
    have hdecomp := Nat.mod_add_div x r.modulus
    rw [hxmod] at hdecomp
    have he : r.residue + x/r.modulus*r.modulus = x := by
      simpa [Nat.mul_comm] using hdecomp
    have hmul : x/r.modulus*r.modulus ≤ n-1-r.residue := by omega
    have hdiv := (Nat.le_div_iff_mul_le hm).2 hmul
    exact ⟨x/r.modulus, by omega, he⟩
  · rintro ⟨i, hi, rfl⟩
    have hle : i ≤ (n-1-r.residue)/r.modulus := by omega
    have hmul := Nat.mul_le_mul_right r.modulus hle
    have hdiv := Nat.div_mul_le_self (n-1-r.residue) r.modulus
    refine ⟨by omega, ?_⟩
    simp [Nat.add_mod, Nat.mod_eq_of_lt ha]

theorem progression_injective (a m : ℕ) (hm : 0 < m) :
    Function.Injective (fun i : ℕ => a+i*m) := by
  intro i j h
  exact Nat.eq_of_mul_eq_mul_right hm (Nat.add_left_cancel h)

/-- Every actual finite row has parameters in the closed progression domain.
    We keep strict endpoint inequalities to exclude impossible degenerate ranks. -/
theorem row_parameters (n : ℕ) (r : Row)
    (hm : 0 < r.modulus) (ha : r.residue < r.modulus) (hmn : r.modulus < n)
    (hk : 2 ≤ (hits n r).card) :
    ∃ k : ℕ, ∃ s : ℚ, 2 ≤ k ∧
      0 < (r.modulus:ℚ)/(n:ℚ) ∧
      1 < ((k:ℚ)+1)*((r.modulus:ℚ)/(n:ℚ)) ∧
      ((k:ℚ)-1)*((r.modulus:ℚ)/(n:ℚ)) < 1 ∧
      |s| ≤ 1-((k:ℚ)-1)*((r.modulus:ℚ)/(n:ℚ)) ∧
      |s| ≤ ((k:ℚ)+1)*((r.modulus:ℚ)/(n:ℚ))-1 ∧
      ((r.modulus:ℚ)/(n:ℚ))*rowSum n r (fun x => weight (coord n x)) =
        mass ((k:ℚ)*((r.modulus:ℚ)/(n:ℚ))) ((r.modulus:ℚ)/(n:ℚ)) (s^2) := by
  let q : ℕ := (n-1-r.residue)/r.modulus
  let k : ℕ := q+1
  let d : ℚ := (r.modulus:ℚ)/(n:ℚ)
  let s : ℚ := (2*(r.residue:ℚ)+1+(q:ℚ)*(r.modulus:ℚ))/(n:ℚ)-1
  have hhit := hits_progression n r hm ha hmn
  change hits n r = (Finset.range k).image (fun i => r.residue+i*r.modulus) at hhit
  have hinj := progression_injective r.residue r.modulus hm
  have hk' : 2 ≤ k := by
    rw [hhit, Finset.card_image_of_injective _ hinj, Finset.card_range] at hk
    exact hk
  have hlast0 := Nat.div_mul_le_self (n-1-r.residue) r.modulus
  change q*r.modulus ≤ n-1-r.residue at hlast0
  have han : r.residue < n := lt_trans ha hmn
  have hlast : r.residue+q*r.modulus+1 ≤ n := by omega
  have hdecomp := Nat.mod_add_div (n-1-r.residue) r.modulus
  change (n-1-r.residue)%r.modulus+r.modulus*q = n-1-r.residue at hdecomp
  rw [Nat.mul_comm r.modulus q] at hdecomp
  have hrem := Nat.mod_lt (n-1-r.residue) hm
  have hnext : n ≤ r.residue+(q+1)*r.modulus := by
    rw [Nat.add_mul, Nat.one_mul]
    omega
  have hnq : (0:ℚ)<(n:ℚ) := by exact_mod_cast (show 0<n by omega)
  have hd : 0<d := by unfold d; positivity
  have haq : (r.residue:ℚ)+1 ≤ (r.modulus:ℚ) := by exact_mod_cast (show r.residue+1≤r.modulus by omega)
  have hlastq : (r.residue:ℚ)+(q:ℚ)*(r.modulus:ℚ)+1 ≤ (n:ℚ) := by exact_mod_cast hlast
  have hnextq : (n:ℚ) ≤ (r.residue:ℚ)+((q:ℚ)+1)*(r.modulus:ℚ) := by exact_mod_cast hnext
  have h1 : s-((k:ℚ)-1)*d = (2*(r.residue:ℚ)+1)/(n:ℚ)-1 := by
    dsimp [s,k,d]; push_cast; ring
  have h2 : s+((k:ℚ)-1)*d = (2*((r.residue:ℚ)+(q:ℚ)*(r.modulus:ℚ))+1)/(n:ℚ)-1 := by
    dsimp [s,k,d]; push_cast; ring
  have h3 : s-((k:ℚ)+1)*d = (2*(r.residue:ℚ)+1-2*(r.modulus:ℚ))/(n:ℚ)-1 := by
    dsimp [s,k,d]; push_cast; ring
  have h4 : s+((k:ℚ)+1)*d = (2*((r.residue:ℚ)+((q:ℚ)+1)*(r.modulus:ℚ))+1)/(n:ℚ)-1 := by
    dsimp [s,k,d]; push_cast; ring
  have hfirst : -1<s-((k:ℚ)-1)*d := by
    rw [h1]
    have hp : 0<(2*(r.residue:ℚ)+1)/(n:ℚ) := by positivity
    linarith
  have hlast' : s+((k:ℚ)-1)*d<1 := by
    rw [h2]
    have hp : (2*((r.residue:ℚ)+(q:ℚ)*(r.modulus:ℚ))+1)/(n:ℚ)<2 :=
      (div_lt_iff₀ hnq).2 (by linarith)
    linarith
  have hprev : s-((k:ℚ)+1)*d< -1 := by
    rw [h3]
    have hp : (2*(r.residue:ℚ)+1-2*(r.modulus:ℚ))/(n:ℚ)<0 :=
      div_neg_of_neg_of_pos (by linarith) hnq
    linarith
  have hnext' : 1<s+((k:ℚ)+1)*d := by
    rw [h4]
    have hp : 2<(2*((r.residue:ℚ)+((q:ℚ)+1)*(r.modulus:ℚ))+1)/(n:ℚ) :=
      (lt_div_iff₀ hnq).2 (by linarith)
    linarith
  have hdlo : 1 < ((k:ℚ)+1)*d := by linarith only [hprev,hnext']
  have hdhi : ((k:ℚ)-1)*d < 1 := by linarith only [hfirst,hlast']
  have hs1 : |s| ≤ 1-((k:ℚ)-1)*d := abs_le.mpr ⟨by linarith only [hfirst],by linarith only [hlast']⟩
  have hs2 : |s| ≤ ((k:ℚ)+1)*d-1 := abs_le.mpr ⟨by linarith only [hnext'],by linarith only [hprev]⟩
  refine ⟨k,s,hk',hd,hdlo,hdhi,hs1,hs2,?_⟩
  change d * rowSum n r (fun x => weight (coord n x)) = mass ((k:ℚ)*d) d (s^2)
  rw [rowSum, hhit, Finset.sum_image]
  · have hsum : (∑ i ∈ Finset.range k, weight (coord n (r.residue+i*r.modulus))) =
        ∑ i ∈ Finset.range k, weight (s+(2*(i:ℚ)-(k:ℚ)+1)*d) := by
      apply Finset.sum_congr rfl
      intro i hi
      congr 1
      dsimp [coord,s,k,d]
      push_cast
      ring
    rw [hsum, progression_mass]
  · intro a ha b hb hab
    exact hinj hab

theorem point_mass (n : ℕ) (hn : 0<n) :
    (1/(n:ℚ))*pointSum n (fun x => weight (coord n x)) =
      mass 1 (1/(n:ℚ)) 0 := by
  have hnq : (n:ℚ) ≠ 0 := by exact_mod_cast hn.ne'
  unfold pointSum
  have hsum : (∑ i ∈ Finset.range n, weight (coord n i)) =
      ∑ i ∈ Finset.range n, weight (0+(2*(i:ℚ)-(n:ℚ)+1)*(1/(n:ℚ))) := by
    apply Finset.sum_congr rfl
    intro i hi
    congr 1
    unfold coord
    field_simp
    <;> ring
  rw [hsum, progression_mass]
  rw [show (n:ℚ)*(1/(n:ℚ))=1 by field_simp [hnq]]
  norm_num

theorem point_mass_formula (d : ℚ) :
    mass 1 d 0 = I + (4441:ℚ)/15000*d^2 -
      (26719:ℚ)/15000*d^4+(246977:ℚ)/105000*d^6 := by
  unfold mass I
  ring

end IRDCS.Main98
