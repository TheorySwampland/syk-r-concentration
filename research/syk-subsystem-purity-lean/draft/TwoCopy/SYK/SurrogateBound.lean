module

public import SYK.ColumnSurrogate
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# Finite error bound in the two-column variation

The remainder estimates enter before the small matrix entries are chosen.
The resulting bound applies to every ordered pair and hence to every
subsequent partition. The term involving X is retained.
-/

@[expose] public section

noncomputable section

namespace SYK.Tilt

open Finset
open scoped ComplexOrder

variable {m n : ℕ}

theorem active_card_le (j : Fin (2*m)) : Fintype.card (Active j) ≤ 2 ^ (2*m) := by
  refine (Fintype.card_subtype_le (fun s : Finset (Fin (2*m)) => j ∈ s ∧ Even s.card)).trans ?_
  rw [Fintype.card_finset, Fintype.card_fin]

variable (ρ : SpinMat n) (v : Fin (2*m) → V n) {i j : Fin (2*m)} {k : ℝ}

theorem abs_colAlpha_le (hv : Orthonormal ℝ v) (ht : ρ.trace = 1)
    (hk : 0 ≤ k) (j : Fin (2*m)) : |colAlpha ρ v k j| ≤ k := by
  have hx : 0 ≤ colVar ρ v j := sum_nonneg fun _ _ => sq_nonneg _
  have hd : 1 ≤ colMass ρ v + k * colVar ρ v j := by
    rw [colMass_split ρ v j]
    linarith [colFixed_one_le ρ v j hv ht, mul_nonneg hk hx]
  rw [colAlpha, abs_of_nonneg (div_nonneg hk (zero_le_one.trans hd))]
  exact div_le_self hk hd

theorem abs_colCoeff_le_one (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    (s : Finset (Fin (2*m))) : |colCoeff ρ v s| ≤ 1 := by
  obtain ⟨hh, hsq, _⟩ := gamma_orthonormal hv
  rw [colCoeff_eq ρ v hv]
  exact frameCoeff_abs_le_one ρ (gamma ∘ v) hρ ht hh hsq s

def colL (j : Fin (2*m)) (ℓ : Active j → ℝ) : ℝ :=
  ∑ s : Active j, colCoeff ρ v s.val * ℓ s

def colRemainder (i j : Fin (2*m)) (ℓ : Active j → ℝ) (Γ : V n → V n)
    (s : Active j) (x : V n) : V n :=
  colSlot ρ v i j s.val x - ℓ s • Γ x

theorem colRemainder_sum_le (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    (i j : Fin (2*m)) (ℓ : Active j → ℝ) (Γ : V n → V n)
    (g : V n) {ε : ℝ} (hε : 0 ≤ ε)
    (hr : ∀ s, ‖colRemainder ρ v i j ℓ Γ s g‖ ≤ ε) :
    ‖∑ s : Active j, colCoeff ρ v s.val • colRemainder ρ v i j ℓ Γ s g‖ ≤
      (2 : ℝ) ^ (2*m) * ε := by
  have hc : (Fintype.card (Active j) : ℝ) ≤ 2 ^ (2*m) := by exact_mod_cast active_card_le j
  calc
    _ ≤ ∑ s : Active j, ‖colCoeff ρ v s.val • colRemainder ρ v i j ℓ Γ s g‖ := norm_sum_le _ _
    _ ≤ ∑ _ : Active j, ε := by
      refine sum_le_sum fun s _ => ?_
      rw [norm_smul, Real.norm_eq_abs]
      exact (mul_le_mul_of_nonneg_right (abs_colCoeff_le_one ρ v hv hρ ht s.val)
        (norm_nonneg _)).trans (by rw [one_mul]; exact hr s)
    _ = (Fintype.card (Active j) : ℝ) * ε := by rw [sum_const, card_univ, nsmul_eq_mul]
    _ ≤ _ := mul_le_mul_of_nonneg_right hc hε

/-- A quantitative form of (17). With `k = 2*c`, take `T = 1 + k` using
the contraction estimate for the normalized column quadratic form. -/
theorem colSurrogate_error (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef)
    (ht : ρ.trace = 1) (hk : 0 ≤ k) (hij : i ≠ j)
    (ℓ : Active j → ℝ) (Γ : V n → V n)
    {T ε : ℝ} (hg : ‖colError ρ v k i‖ ≤ T) (hΓ : ‖Γ (colError ρ v k i)‖ ≤ T)
    (hε : 0 ≤ ε) (hr : ∀ s, ‖colRemainder ρ v i j ℓ Γ s (colError ρ v k i)‖ ≤ ε) :
    ‖colPred ρ v k j - colSurrogate ρ v k i j‖ ≤
      k * T * (|colL ρ v j ℓ| + |colX ρ v i j|) + k * (2 : ℝ) ^ (2*m) * ε := by
  let g := colError ρ v k i
  let L := colL ρ v j ℓ
  let X := colX ρ v i j
  let r := ∑ s : Active j, colCoeff ρ v s.val • colRemainder ρ v i j ℓ Γ s g
  have hmain : ‖L • Γ g - X • g‖ ≤ (|L| + |X|) * T := by
    refine (norm_sub_le _ _).trans ?_
    rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs, add_mul]
    exact add_le_add (mul_le_mul_of_nonneg_left hΓ (abs_nonneg _))
      (mul_le_mul_of_nonneg_left hg (abs_nonneg _))
  have hrest : ‖r‖ ≤ (2 : ℝ) ^ (2*m) * ε :=
    colRemainder_sum_le ρ v hv hρ ht i j ℓ Γ g hε hr
  rw [colPred_sub_surrogate ρ v k hij ℓ Γ, norm_smul, Real.norm_eq_abs]
  change |colAlpha ρ v k j| * ‖L • Γ g - X • g + r‖ ≤
    k * T * (|L| + |X|) + k * (2 : ℝ) ^ (2*m) * ε
  calc
    _ ≤ k * ((|L| + |X|) * T + (2 : ℝ) ^ (2*m) * ε) :=
      mul_le_mul (abs_colAlpha_le ρ v hv ht hk j)
        ((norm_add_le _ _).trans (add_le_add hmain hrest)) (norm_nonneg _) hk
    _ = _ := by ring

/-- Testable version of the estimate with a bounded surrogate. -/
theorem colSurrogateClip_error (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef)
    (ht : ρ.trace = 1) (hk : 0 ≤ k) (hij : i ≠ j)
    (ℓ : Active j → ℝ) (Γ : V n → V n)
    {T ε : ℝ} (hg : ‖colError ρ v k i‖ ≤ T) (hΓ : ‖Γ (colError ρ v k i)‖ ≤ T)
    (hε : 0 ≤ ε) (hr : ∀ s, ‖colRemainder ρ v i j ℓ Γ s (colError ρ v k i)‖ ≤ ε)
    (hb : ‖colPred ρ v k j‖ ≤ 2) :
    ‖colPred ρ v k j - colSurrogateClip ρ v k i j‖ ≤
      k * T * (|colL ρ v j ℓ| + |colX ρ v i j|) + k * (2 : ℝ) ^ (2*m) * ε :=
  (norm_sub_clipColumn_le hb _).trans
    (colSurrogate_error ρ v hv hρ ht hk hij ℓ Γ hg hΓ hε hr)

end SYK.Tilt
