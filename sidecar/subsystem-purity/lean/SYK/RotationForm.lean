module

public import SYK.RotationAlternating
public import SYK.TwoCopy

/-!
# Real angular forms for arbitrary states

The parity average annuls odd coefficients. At an even degree the phase
is `i^(k/2)` and the underlying word is fully antisymmetrized, also for
nonorthogonal real inputs. The norm and continuity estimates have no
constants depending on the ambient dimension or on the state.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix ComplexOrder

namespace SYK

variable {n k : ℕ}

/-- Degree-dependent real expectation, with odd coefficients set to zero. -/
def angularExpectation (ρ : SpinMat n) (k : ℕ) : SpinMat n →ₗ[ℝ] ℝ where
  toFun A := if Even k then (Complex.I ^ (k / 2) * (ρ * A).trace).re else 0
  map_add' A B := by
    by_cases h : Even k <;> simp [h, mul_add, Matrix.trace_add]
  map_smul' r A := by
    by_cases h : Even k <;>
      simp only [h, ite_true, ite_false, mul_smul_comm, Matrix.trace_smul,
        Complex.smul_re, RingHom.id_apply, smul_zero]

/-- Real alternating `k`-form of the parity-averaged state. -/
def angularForm (ρ : SpinMat n) (k : ℕ) : V n [⋀^Fin k]→ₗ[ℝ] ℝ :=
  (angularExpectation ρ k).compAlternatingMap (gammaAlt n k)

theorem angularForm_apply (ρ : SpinMat n) (v : Fin k → V n) :
    angularForm ρ k v =
      if Even k then (Complex.I ^ (k / 2) * (ρ * gammaAlt n k v).trace).re else 0 := rfl

theorem angularForm_of_orthogonal (ρ : SpinMat n) {v : Fin k → V n}
    (hv : Pairwise (fun i j => inner ℝ (v i) (v j) = 0)) :
    angularForm ρ k v =
      if Even k then (Complex.I ^ (k / 2) * (ρ * gammaProd v).trace).re else 0 := by
  rw [angularForm_apply, gammaAlt_eq_gammaProd hv]

theorem angularExpectation_gammaProd (ρ : SpinMat n) (v : Fin k → V n) :
    angularExpectation ρ k (gammaProd v) = frameCoeff ρ (gamma ∘ v) Finset.univ := by
  change (if Even k then (Complex.I ^ (k / 2) * (ρ * gammaProd v).trace).re else 0) = _
  simp only [gammaProd, List.ofFn_eq_map, frameCoeff, Finset.card_univ, Fintype.card_fin,
    Fin.sort_univ]

/-- Exact agreement with the coefficient used in the purity expansion. -/
theorem angularForm_eq_frameCoeff {ι : Type*} [LinearOrder ι]
    (ρ : SpinMat n) {f : ι → V n} (hf : Orthonormal ℝ f) (s : Finset ι) :
    angularForm ρ s.card (f ∘ (s.orderEmbOfFin rfl)) = frameCoeff ρ (gamma ∘ f) s := by
  have ho := hf.comp (s.orderEmbOfFin rfl) (s.orderEmbOfFin rfl).injective
  have hp : gammaProd (f ∘ (s.orderEmbOfFin rfl)) =
      ((s.sort (· ≤ ·)).map (gamma ∘ f)).prod := by
    rw [gammaProd, List.ofFn_eq_map, ← Finset.listMap_orderEmbOfFin_finRange _ rfl,
      List.map_map] <;> rfl
  rw [angularForm_of_orthogonal ρ ho.2, hp, frameCoeff]

theorem abs_angularExpectation_gammaProd_le (ρ : SpinMat n)
    (hρ : ρ.PosSemidef) (ht : ρ.trace = 1) (v : Fin k → V n) :
    |angularExpectation ρ k (gammaProd v)| ≤ ∏ i, ‖v i‖ := by
  rw [angularExpectation_gammaProd, ← rawFrameCoeff_re]
  refine (Complex.abs_re_le_norm _).trans
    (norm_rawFrameCoeff_le ρ (gamma ∘ v) (fun i => ‖v i‖) hρ ht
      (fun _ => norm_nonneg _) ?_ Finset.univ)
  intro i
  simp only [Function.comp_apply]
  rw [(gamma_hermitian _).eq, gamma_mul_self, RCLike.real_smul_eq_coe_smul (K := ℂ)]
  exact congrArg (fun z : ℂ => z • (1 : SpinMat n)) (Complex.ofReal_pow _ _)

/-- Uniform bound on arbitrary inputs, including repeated directions and zeros. -/
theorem abs_angularForm_le (ρ : SpinMat n) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    (v : Fin k → V n) : |angularForm ρ k v| ≤ ∏ i, ‖v i‖ := by
  have hk : 0 < (k.factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
  rw [angularForm, LinearMap.compAlternatingMap_apply, gammaAlt_apply, map_smul, map_sum,
    smul_eq_mul, abs_mul, abs_of_pos (inv_pos.mpr hk)]
  refine (inv_mul_le_iff₀ hk).mpr ?_
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _σ : Equiv.Perm (Fin k), ∏ i, ‖v i‖ := by
      refine Finset.sum_le_sum fun σ _ => ?_
      have h := (abs_angularExpectation_gammaProd_le ρ hρ ht (v ∘ σ)).trans_eq
        (Equiv.prod_comp σ (fun i => ‖v i‖))
      rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with hp | hp <;>
        simpa [hp, Units.smul_def] using h
    _ = _ := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_perm, Fintype.card_fin,
                    nsmul_eq_mul]

/-- The Lipschitz bound on the ball depends only on the degree and the radius. -/
theorem angularForm_sub_le (ρ : SpinMat n) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    (v w : Fin k → V n) :
    |angularForm ρ k v - angularForm ρ k w| ≤
      (k : ℝ) * (max ‖v‖ ‖w‖) ^ (k - 1) * ‖v - w‖ := by
  simpa only [Fintype.card_fin, one_mul, Real.norm_eq_abs] using
    (angularForm ρ k).norm_image_sub_le_of_bound (C := 1) zero_le_one
      (fun z => by rw [one_mul, Real.norm_eq_abs]; exact abs_angularForm_le ρ hρ ht z) v w

end SYK
