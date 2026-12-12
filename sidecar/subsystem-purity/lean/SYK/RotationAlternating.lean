module

public import SYK.RotationMinor
public import Mathlib.Analysis.Normed.Module.Alternating.Basic
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Analysis.Complex.Order
public import Mathlib.Data.Fintype.Perm

/-!
# Alternating extension of the Majorana product

An orthogonal tuple gives a signed permutation law, obtained by testing the
Hilbert–Schmidt square of the difference against the determinant formula.
Antisymmetrization with the factor `1/k!` therefore agrees with the raw
ordered product on such tuples. The operator norm bound holds on all tuples.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix Matrix.Norms.L2Operator ComplexOrder

namespace SYK

variable {n k : ℕ}

/-- An orthogonal tuple may include zeros. No normalization is required. -/
theorem gammaProd_perm {v : Fin k → V n}
    (hv : Pairwise (fun i j => inner ℝ (v i) (v j) = 0)) (σ : Equiv.Perm (Fin k)) :
    gammaProd (v ∘ σ) = Equiv.Perm.sign σ • gammaProd v := by
  let M := Matrix.of fun i j => (inner ℝ (v i) (v j) : ℂ)
  let d : ℂ := Fintype.card (Spin n)
  have hw : Pairwise (fun i j => inner ℝ ((v ∘ σ) i) ((v ∘ σ) j) = 0) :=
    fun _ _ hij => hv (σ.injective.ne hij)
  have haa : ((gammaProd v)ᴴ * gammaProd v).trace = d * M.det :=
    trace_gammaProd_det v v hv
  have hbb : ((gammaProd (v ∘ σ))ᴴ * gammaProd (v ∘ σ)).trace = d * M.det :=
    (trace_gammaProd_det _ _ hw).trans (congrArg (d * ·) (Matrix.det_submatrix_equiv_self σ M))
  have hab : ((gammaProd v)ᴴ * gammaProd (v ∘ σ)).trace =
      d * (Equiv.Perm.sign σ * M.det) :=
    (trace_gammaProd_det _ _ hv).trans (congrArg (d * ·) (Matrix.det_permute' σ M))
  have hba : ((gammaProd (v ∘ σ))ᴴ * gammaProd v).trace =
      d * (Equiv.Perm.sign σ * M.det) :=
    (trace_gammaProd_det _ _ hw).trans (congrArg (d * ·) (Matrix.det_permute σ M))
  rw [← sub_eq_zero, ← Matrix.trace_conjTranspose_mul_self_eq_zero_iff]
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with hs | hs <;>
    simp [hs, Units.smul_def, Matrix.conjTranspose_sub, sub_mul, mul_sub, add_mul,
      mul_add, Matrix.trace_sub, Matrix.trace_add, haa, hab, hba, hbb]

theorem norm_gammaProd_le (v : Fin k → V n) :
    ‖gammaProd v‖ ≤ ∏ i, ‖v i‖ := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [gammaProd_succ, Fin.prod_univ_succ]
    refine (norm_mul_le _ _).trans ?_
    rw [norm_gamma]
    exact mul_le_mul_of_nonneg_left (ih (v ∘ Fin.succ)) (norm_nonneg _)

/-- The ordered product, linear in each real input separately. -/
def gammaMultilinear (n k : ℕ) : (Fin k → V n) →ₘₗ[ℝ] SpinMat n :=
  (MultilinearMap.mkPiAlgebraFin ℝ k (SpinMat n)).compLinearMap fun _ => gammaLin n

@[simp] theorem gammaMultilinear_apply (v : Fin k → V n) :
    gammaMultilinear n k v = gammaProd v := rfl

/-- Full antisymmetrization with the normalization of the angular manuscript. -/
def gammaAlt (n k : ℕ) : V n [⋀^Fin k]→ₗ[ℝ] SpinMat n :=
  ((k.factorial : ℝ)⁻¹) • (gammaMultilinear n k).alternatization

theorem gammaAlt_apply (v : Fin k → V n) :
    gammaAlt n k v = (k.factorial : ℝ)⁻¹ •
      ∑ σ : Equiv.Perm (Fin k), Equiv.Perm.sign σ • gammaProd (v ∘ σ) := by
  change (k.factorial : ℝ)⁻¹ • ((gammaMultilinear n k).alternatization v) = _
  rw [MultilinearMap.alternatization_apply]
  rfl

theorem gammaAlt_eq_gammaProd {v : Fin k → V n}
    (hv : Pairwise (fun i j => inner ℝ (v i) (v j) = 0)) :
    gammaAlt n k v = gammaProd v := by
  have hk : (k.factorial : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero _)
  rw [gammaAlt_apply]
  simp only [gammaProd_perm hv, smul_smul, Int.units_mul_self, one_smul, Finset.sum_const,
    Finset.card_univ, Fintype.card_perm, Fintype.card_fin]
  rw [← Nat.cast_smul_eq_nsmul ℝ, inv_smul_smul₀ hk]

theorem norm_gammaAlt_le (v : Fin k → V n) :
    ‖gammaAlt n k v‖ ≤ ∏ i, ‖v i‖ := by
  have hk : 0 < (k.factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
  rw [gammaAlt_apply, norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hk)]
  refine (inv_mul_le_iff₀ hk).mpr ?_
  refine (norm_sum_le _ _).trans ?_
  calc
    _ ≤ ∑ _σ : Equiv.Perm (Fin k), ∏ i, ‖v i‖ := by
      refine Finset.sum_le_sum fun σ _ => ?_
      have h : ‖Equiv.Perm.sign σ • gammaProd (v ∘ σ)‖ = ‖gammaProd (v ∘ σ)‖ := by
        rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with hp | hp <;> simp [hp, Units.smul_def]
      rw [h]
      exact (norm_gammaProd_le (v ∘ σ)).trans_eq (Equiv.prod_comp σ (fun i => ‖v i‖))
    _ = _ := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_perm, Fintype.card_fin,
                    nsmul_eq_mul]

theorem continuous_gammaAlt (n k : ℕ) : Continuous (gammaAlt n k) :=
  (gammaAlt n k).continuous_of_bound 1 fun v => by rw [one_mul]; exact norm_gammaAlt_le v

/-- Uniform variation estimate independent of the total number of spins. -/
theorem gammaAlt_sub_le (v w : Fin k → V n) :
    ‖gammaAlt n k v - gammaAlt n k w‖ ≤
      (k : ℝ) * (max ‖v‖ ‖w‖) ^ (k - 1) * ‖v - w‖ := by
  simpa only [Fintype.card_fin, one_mul] using
    (gammaAlt n k).norm_image_sub_le_of_bound (C := 1) zero_le_one
      (fun z => by rw [one_mul]; exact norm_gammaAlt_le z) v w

end SYK
