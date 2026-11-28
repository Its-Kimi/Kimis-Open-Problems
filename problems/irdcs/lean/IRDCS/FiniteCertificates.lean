import IRDCS.Dual

/-! A genuinely executable finite certificate format. It checks every admissible
    full residue class at a fixed length, not only rows from a witness. -/
namespace IRDCS
open scoped BigOperators

def extendByZero {n : ℕ} (f : Fin n → ℚ) (x : ℕ) : ℚ :=
  if h : x < n then f ⟨x,h⟩ else 0

@[simp] theorem extendByZero_fin {n : ℕ} (f : Fin n → ℚ) (x : Fin n) :
    extendByZero f x.val = f x := by simp [extendByZero, x.isLt]

theorem extendByZero_nonneg {n : ℕ} (f : Fin n → ℚ) (h : ∀ i, 0 ≤ f i) :
    ∀ x, 0 ≤ extendByZero f x := by
  intro x
  by_cases hx : x < n
  · simpa [extendByZero,hx] using h ⟨x,hx⟩
  · simp [extendByZero,hx]

def FiniteLowerCertificate (n : ℕ) (w p : Fin n → ℚ) (T : ℚ) : Prop :=
  (∀ m, 0 ≤ p m) ∧
  (∀ a m : Fin n, 0 < m.val → a.val < m.val →
    2 ≤ (hits n (⟨a.val,m.val⟩ : Row)).card →
    rowSum n ⟨a.val,m.val⟩ (extendByZero w) ≤
      (1 : ℚ)/(m.val:ℚ) + extendByZero p m.val) ∧
  T ≤ pointSum n (extendByZero w) - penaltySum n (extendByZero p)

instance (n : ℕ) (w p : Fin n → ℚ) (T : ℚ) :
    Decidable (FiniteLowerCertificate n w p T) := by
  unfold FiniteLowerCertificate
  infer_instance

def FiniteUpperCertificate (n : ℕ) (w p : Fin n → ℚ) (T : ℚ) : Prop :=
  (∀ m, 0 ≤ p m) ∧
  (∀ a m : Fin n, 0 < m.val → a.val < m.val →
    2 ≤ (hits n (⟨a.val,m.val⟩ : Row)).card →
    (1 : ℚ)/(m.val:ℚ) ≤ rowSum n ⟨a.val,m.val⟩ (extendByZero w) +
      extendByZero p m.val) ∧
  pointSum n (extendByZero w) + penaltySum n (extendByZero p) ≤ T

instance (n : ℕ) (w p : Fin n → ℚ) (T : ℚ) :
    Decidable (FiniteUpperCertificate n w p T) := by
  unfold FiniteUpperCertificate
  infer_instance

theorem finiteLowerCertificate_sound {n : ℕ} {w p : Fin n → ℚ} {T : ℚ}
    (hc : FiniteLowerCertificate n w p T) {rs : Finset Row} (hv : Valid n 2 rs) :
    T ≤ heft rs := by
  apply le_trans hc.2.2
  apply finite_lower_dual hv (extendByZero w) (extendByZero p) (extendByZero_nonneg p hc.1)
  intro r hr
  rcases hv.2.2.1 r hr with ⟨hm,ha,hn,hk⟩
  exact hc.2.1 ⟨r.residue,lt_trans ha hn⟩ ⟨r.modulus,hn⟩ hm ha hk

theorem finiteUpperCertificate_sound {n : ℕ} {w p : Fin n → ℚ} {T : ℚ}
    (hc : FiniteUpperCertificate n w p T) {rs : Finset Row} (hv : Valid n 2 rs) :
    heft rs ≤ T := by
  apply le_trans _ hc.2.2
  apply finite_upper_dual hv (extendByZero w) (extendByZero p) (extendByZero_nonneg p hc.1)
  intro r hr
  rcases hv.2.2.1 r hr with ⟨hm,ha,hn,hk⟩
  exact hc.2.1 ⟨r.residue,lt_trans ha hn⟩ ⟨r.modulus,hn⟩ hm ha hk

end IRDCS
