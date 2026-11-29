import IRDCS.MainCertificates
import IRDCS.Goals

/-! Exact proof of the original 0.98 objective from a rational polynomial dual.
    The finite checks concern only the penalty budget, not enumeration of covers. -/
namespace IRDCS.Main98
open scoped BigOperators
set_option maxHeartbeats 0
set_option maxRecDepth 10000

def bin (n m : ℕ) : ℕ := 40*m/n

def penaltyUnits (n : ℕ) : ℕ :=
  ∑ m ∈ Finset.range n, pNumer (bin n m)

theorem bin_bounds {n m : ℕ} (hn : 0<n) (hm : m<n) :
    bin n m < 40 ∧ bin n m*n ≤ 40*m ∧ 40*m < (bin n m+1)*n := by
  unfold bin
  have h1 := Nat.div_mul_le_self (40*m) n
  have h2 := Nat.mod_add_div (40*m) n
  have h3 := Nat.mod_lt (40*m) hn
  rw [Nat.mul_comm n (40*m/n)] at h2
  refine ⟨(Nat.div_lt_iff_lt_mul hn).2 (by omega),h1,?_⟩
  rw [Nat.add_mul,Nat.one_mul]
  omega

theorem fiber_card_le (n j : ℕ) (hn : 0<n) :
    ((Finset.range n).filter (fun m => bin n m=j)).card ≤ (n+39)/40 := by
  have hsub : ((Finset.range n).filter (fun m => bin n m=j)) ⊆
      Finset.Ico ((j*n+39)/40) (((j+1)*n+39)/40) := by
    intro m hm
    obtain ⟨hm,hj⟩ := Finset.mem_filter.mp hm
    obtain ⟨_,hl,hh⟩ := bin_bounds hn (Finset.mem_range.mp hm)
    rw [hj] at hl hh
    exact Finset.mem_Ico.mpr ⟨by omega,by omega⟩
  have hcard := Finset.card_le_card hsub
  rw [Nat.card_Ico] at hcard
  rw [show (j+1)*n=j*n+n by ring] at hcard
  omega

theorem pNumer_sum : (∑ j ∈ Finset.range 40, pNumer j) = 2359 := by
  decide +kernel

theorem penalty_units_le (n : ℕ) (hn : 0<n) :
    penaltyUnits n ≤ ((n+39)/40)*2359 := by
  unfold penaltyUnits
  calc
    (∑ m ∈ Finset.range n, pNumer (bin n m)) =
        ∑ m ∈ Finset.range n, ∑ j ∈ Finset.range 40,
          if bin n m=j then pNumer j else 0 := by
      apply Finset.sum_congr rfl
      intro m hm
      have hb := (bin_bounds hn (Finset.mem_range.mp hm)).1
      symm
      rw [Finset.sum_eq_single (bin n m)]
      · simp
      · intro j hj hne
        simp [Ne.symm hne]
      · intro hnot
        exact (hnot (Finset.mem_range.mpr hb)).elim
    _ = ∑ j ∈ Finset.range 40, ∑ m ∈ Finset.range n,
          if bin n m=j then pNumer j else 0 := Finset.sum_comm
    _ = ∑ j ∈ Finset.range 40,
          ((Finset.range n).filter (fun m => bin n m=j)).card*pNumer j := by
      apply Finset.sum_congr rfl
      intro j hj
      rw [← Finset.sum_filter]
      simp
    _ ≤ ∑ j ∈ Finset.range 40, ((n+39)/40)*pNumer j := by
      apply Finset.sum_le_sum
      intro j hj
      exact Nat.mul_le_mul_right _ (fiber_card_le n j hn)
    _ = ((n+39)/40)*2359 := by rw [← Finset.mul_sum,pNumer_sum]

theorem penalty_sum_eq (n : ℕ) :
    penaltySum n (fun m => penalty (bin n m)) = (penaltyUnits n:ℚ)/10000 := by
  simp [penaltySum,penalty,penaltyUnits,Finset.sum_div]

theorem mass_ge_I (d : ℚ) (hd0 : 0≤d) (hd1 : d≤1/3) : I ≤ mass 1 d 0 := by
  rw [point_mass_formula]
  have hmul := mul_nonneg (sub_nonneg.mpr hd1) (add_nonneg hd0 (by norm_num : (0:ℚ)≤1/3))
  have hd2 : d^2≤1/9 := by nlinarith only [hmul]
  have hp : 0≤(4441:ℚ)/15000-(26719:ℚ)/15000*d^2 := by linarith only [hd2]
  have hprod := mul_nonneg hp (sq_nonneg d)
  have h6 : 0≤(246977:ℚ)/105000*d^6 := by positivity
  nlinarith only [hprod,h6]

def goodBudget (n : ℕ) : Prop :=
  (98:ℚ)/100*C*(n:ℚ) ≤
    (n:ℚ)*mass 1 (1/(n:ℚ)) 0 - (penaltyUnits n:ℚ)/10000

instance (n : ℕ) : Decidable (goodBudget n) := by
  unfold goodBudget
  infer_instance

private theorem small_budget : ∀ n : Fin 150, 3≤n.val → goodBudget n.val := by
  decide +kernel

theorem good_budget (n : ℕ) (hn : 3≤n) : goodBudget n := by
  by_cases hsmall : n<150
  · exact small_budget ⟨n,hsmall⟩ hn
  · have hn150 : 150≤n := by omega
    have hnR : (150:ℚ)≤(n:ℚ) := by exact_mod_cast hn150
    have hnq : (0:ℚ)<(n:ℚ) := by linarith
    have hn0 : 0<n := by omega
    have hceil0 := Nat.div_mul_le_self (n+39) 40
    have hceil : ((((n+39)/40:ℕ):ℚ)*40)≤(n:ℚ)+39 := by exact_mod_cast hceil0
    have hpn0 := penalty_units_le n hn0
    have hpn : (penaltyUnits n:ℚ)≤(((n+39)/40:ℕ):ℚ)*2359 := by exact_mod_cast hpn0
    have hpen : (penaltyUnits n:ℚ)/10000 ≤ (n:ℚ)*(I-(98:ℚ)/100*C) := by
      unfold I C
      linarith only [hceil,hpn,hnR]
    have hd : (1:ℚ)/(n:ℚ)≤1/3 := (div_le_iff₀ hnq).2 (by linarith)
    have hmass := mul_le_mul_of_nonneg_left (mass_ge_I _ (by positivity) hd) hnq.le
    unfold goodBudget
    linarith only [hmass,hpen]

theorem dual_budget (n : ℕ) (hn : 3≤n) :
    (98:ℚ)/100*C*(n:ℚ) ≤ pointSum n (fun x => weight (coord n x)) -
      penaltySum n (fun m => penalty (bin n m)) := by
  have hn0 : 0<n := by omega
  have hnq : (n:ℚ)≠0 := by exact_mod_cast hn0.ne'
  have heq : pointSum n (fun x => weight (coord n x)) = (n:ℚ)*mass 1 (1/(n:ℚ)) 0 := by
    rw [← point_mass n hn0]
    field_simp [hnq]
    <;> ring
  rw [heq,penalty_sum_eq]
  exact good_budget n hn

theorem row_dual (n : ℕ) (r : Row)
    (hm : 0<r.modulus) (ha : r.residue<r.modulus) (hmn : r.modulus<n)
    (hk : 2≤(hits n r).card) :
    rowSum n r (fun x => weight (coord n x)) ≤
      C*(n:ℚ)*((1:ℚ)/(r.modulus:ℚ)) + penalty (bin n r.modulus) := by
  obtain ⟨k,s,hk',hd,hlo,hhi,hs1,hs2,hmass⟩ := row_parameters n r hm ha hmn hk
  have hn : 0<n := by omega
  have hnq : (0:ℚ)<(n:ℚ) := by exact_mod_cast hn
  have hmq : (0:ℚ)<(r.modulus:ℚ) := by exact_mod_cast hm
  obtain ⟨hj,hjl0,hjh0⟩ := bin_bounds hn hmn
  have hjl : ((bin n r.modulus:ℕ):ℚ)/40 ≤ (r.modulus:ℚ)/(n:ℚ) := by
    apply (div_le_div_iff₀ (by norm_num : (0:ℚ)<40) hnq).2
    exact_mod_cast (show bin n r.modulus*n≤r.modulus*40 by simpa [Nat.mul_comm] using hjl0)
  have hjh : (r.modulus:ℚ)/(n:ℚ)<((bin n r.modulus:ℕ):ℚ)/40+1/40 := by
    rw [show ((bin n r.modulus:ℕ):ℚ)/40+1/40=(((bin n r.modulus:ℕ):ℚ)+1)/40 by ring]
    apply (div_lt_div_iff₀ hnq (by norm_num : (0:ℚ)<40)).2
    exact_mod_cast (show r.modulus*40<(bin n r.modulus+1)*n by simpa [Nat.mul_comm] using hjh0)
  have hjh' : (r.modulus:ℚ)/(n:ℚ)<(((bin n r.modulus:ℕ):ℚ)+1)/40 := by linarith only [hjh]
  have hmass' := polynomial_row_bound k (bin n r.modulus) ((r.modulus:ℚ)/(n:ℚ)) s
    hk' hd hlo hhi hs1 hs2 hj hjl hjh'
  rw [← hmass] at hmass'
  have hdiv : rowSum n r (fun x => weight (coord n x)) -
      penalty (bin n r.modulus) ≤ C/((r.modulus:ℚ)/(n:ℚ)) := by
    apply (le_div_iff₀ hd).2
    rw [sub_mul]
    linarith only [hmass']
  have heq : C/((r.modulus:ℚ)/(n:ℚ)) = C*(n:ℚ)*((1:ℚ)/(r.modulus:ℚ)) := by
    field_simp [hnq.ne',hmq.ne']
  linarith only [hdiv,heq]

theorem valid_length_ge_three {n : ℕ} {rs : Finset Row} (hv : Valid n 2 rs) : 3≤n := by
  by_contra hn
  have hnge : 2 ≤ n := hv.1
  have hn2 : n=2 := by omega
  have hc : rs.card≤1 := Finset.card_le_one.mpr (by
    intro r hr s hs
    apply hv.2.2.2.1 r hr s hs
    have h1 := hv.2.2.1 r hr
    have h2 := hv.2.2.1 s hs
    omega)
  have hcge : 2 ≤ rs.card := hv.2.1
  omega

/-- The original research objective, with no geometric, arithmetic, rounding,
    or certificate hypotheses remaining. -/
theorem rational_lower98 {n : ℕ} {rs : Finset Row} (hv : Valid n 2 rs) :
    (98:ℚ)/100 ≤ heft rs := by
  have hn := valid_length_ge_three hv
  have hnq : (0:ℚ)<(n:ℚ) := by exact_mod_cast (show 0<n by omega)
  let w := fun x => weight (coord n x)
  let p := fun m => penalty (bin n m)
  have hsum : (∑ r ∈ rs, rowSum n r w) ≤
      ∑ r ∈ rs, (C*(n:ℚ)*((1:ℚ)/(r.modulus:ℚ)) + p r.modulus) := by
    apply Finset.sum_le_sum
    intro r hr
    obtain ⟨hm,ha,hmn,hk⟩ := hv.2.2.1 r hr
    exact row_dual n r hm ha hmn hk
  rw [exact_cover_weight_identity hv w,Finset.sum_add_distrib,← Finset.mul_sum] at hsum
  change pointSum n w ≤ C*(n:ℚ)*heft rs + ∑ r ∈ rs,p r.modulus at hsum
  have hp := modulus_penalty_le hv p (fun m => penalty_nonneg _)
  have hbudget := dual_budget n hn
  change (98:ℚ)/100*C*(n:ℚ) ≤ pointSum n w - penaltySum n p at hbudget
  have hscale : 0<C*(n:ℚ) := mul_pos (by norm_num [C]) hnq
  have hcost : C*(n:ℚ)*((98:ℚ)/100) ≤ C*(n:ℚ)*heft rs := by
    linarith only [hsum,hp,hbudget]
  by_contra h
  exact (not_lt_of_ge hcost) (mul_lt_mul_of_pos_left (lt_of_not_ge h) hscale)

theorem noBelow98 : NoBelow98 := by
  intro n rs hv
  unfold heftReal
  have hq := rational_lower98 hv
  have hr : (( (98:ℚ)/100 : ℚ):ℝ) ≤ (heft rs : ℝ) := by exact_mod_cast hq
  push_cast at hr
  exact hr

theorem original_question_proved : OriginalQuestionGoal := noBelow98

end IRDCS.Main98
