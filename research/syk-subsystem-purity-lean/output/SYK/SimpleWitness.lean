module

public import SYK.Spectrum
public import Mathlib.LinearAlgebra.Matrix.IsDiag

/-!
# A simple diagonal witness by separation of points

For each pair of coordinates it suffices to have *some* diagonal member of
the coefficient family separating it. This avoids encoding the signs as
powers of two, and does not impose any diagonal restriction on the random
ensemble. The restriction is used solely to find one matrix.
-/

@[expose] public section

noncomputable section

open Matrix MeasureTheory ProbabilityTheory

namespace SYK

variable {ι σ : Type*} [Fintype ι] [Fintype σ] [DecidableEq σ]

/-- Any family separating the diagonal coordinates has a real linear
combination with injective diagonal. -/
theorem exists_injective_diag (A : ι → Matrix σ σ ℂ)
    (hsep : ∀ x y, x ≠ y → ∃ i, A i x x ≠ A i y y) :
    ∃ J, Function.Injective (pencil A J).diag := by
  classical
  let μ : ι → Measure ℝ := fun _ => gaussianReal 0 1
  have hμ : ∀ i, NullSingletonClass (μ i) :=
    fun _ => nullSingletonClass_gaussianReal one_ne_zero
  have hae : ∀ᵐ J ∂(Measure.pi μ), ∀ x y : σ, x ≠ y →
      pencil A J x x ≠ pencil A J y y := by
    refine ae_all_iff.mpr fun x => ae_all_iff.mpr fun y => ?_
    by_cases hxy : x = y
    · exact Filter.Eventually.of_forall fun _ h => False.elim (h hxy)
    obtain ⟨i, hi⟩ := hsep x y hxy
    let P : MvPolynomial ι ℂ :=
      ∑ j, MvPolynomial.X j * MvPolynomial.C (A j x x - A j y y)
    have hP : P ≠ 0 := by
      have he : MvPolynomial.eval (fun j => if j = i then (1 : ℂ) else 0) P =
          A i x x - A i y y := by
        simp [P, ite_mul]
      intro h
      rw [h, map_zero] at he
      exact (sub_ne_zero.mpr hi) he.symm
    filter_upwards [@ae_complex_eval_ne_zero ι _ μ _ hμ P hP] with J hJ
    intro _
    apply sub_ne_zero.mp
    simpa only [P, map_sum, map_mul, MvPolynomial.eval_X, MvPolynomial.eval_C,
      mul_sub, Finset.sum_sub_distrib, pencil, Matrix.sum_apply, Matrix.smul_apply,
      smul_eq_mul] using hJ
  obtain ⟨J, hJ⟩ := hae.exists
  exact ⟨J, fun x y he => Classical.byContradiction fun h => hJ x y h he⟩

/-- The simultaneous witness is chosen in the span of just the diagonal
members. It belongs to the parameter space of the entire pencil. -/
theorem exists_simple_pencil_of_diagonal_separation (A : ι → Matrix σ σ ℂ)
    (hA : ∀ J, (pencil A J).IsHermitian)
    (hsep : ∀ x y, x ≠ y → ∃ i, (A i).IsDiag ∧ A i x x ≠ A i y y) :
    ∃ J, Function.Injective (hA J).eigenvalues₀ := by
  classical
  let B := fun i => if (A i).IsDiag then A i else 0
  have hB : ∀ x y, x ≠ y → ∃ i, B i x x ≠ B i y y := by
    intro x y h
    obtain ⟨i, hi, hi'⟩ := hsep x y h
    exact ⟨i, by simpa only [B, ite_eq_left hi] using hi'⟩
  obtain ⟨J, hJ⟩ := exists_injective_diag B hB
  have hdiag : (pencil B J).IsDiag := by
    intro x y h
    rw [pencil, Matrix.sum_apply]
    refine Finset.sum_eq_zero fun i _ => ?_
    by_cases hi : (A i).IsDiag
    · simp [B, hi, hi h]
    · simp [B, hi]
  let J' := fun i => if (A i).IsDiag then J i else 0
  have heq : pencil A J' = pencil B J := by
    refine Finset.sum_congr rfl fun i _ => ?_
    by_cases hi : (A i).IsDiag <;> simp [J', B, hi]
  exact ⟨J', simple_of_eq_diagonal (hA J') (heq.trans hdiag.diagonal_diag.symm) hJ⟩

end SYK
