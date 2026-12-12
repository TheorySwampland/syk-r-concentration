module

public import SYK.Vacuum
public import SYK.VacuumCompare
public import SYK.SphereCoefficient
public import Mathlib.Topology.Instances.Matrix

/-!
# Exact stochastic extremality at one mode

For a fixed first unit direction, every density matrix gives a real linear
functional of norm at most one on the orthogonal complement. The vacuum has
norm exactly one there for every first direction. This compares the entire
distributions in finite dimension without evaluating any beta integrals.
-/

@[expose] public section
noncomputable section

open Matrix MeasureTheory Submodule ResearchAtlas.Foundation.SYK
open scoped ComplexOrder RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {n : ℕ}

/-- The bilinear observable before imposing orthogonality of the directions. -/
def twoPointReal (ρ : Matrix (Spin n) (Spin n) ℂ) (u v : V n) : ℝ :=
  (Complex.I * (ρ * (gamma u * gamma v)).trace).re

lemma twoPointReal_abs_le (ρ : Matrix (Spin n) (Spin n) ℂ)
    (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) (u v : V n)
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    |twoPointReal ρ u v| ≤ 1 := by
  have hm : gamma u * gamma v ∈ unitaryGroup (Spin n) ℂ :=
    (unitaryGroup _ _).mul_mem (gamma_unitary hu) (gamma_unitary hv)
  unfold twoPointReal
  refine (Complex.abs_re_le_norm _).trans ?_
  rw [norm_mul, Complex.norm_I, one_mul]
  refine norm_trace_mul_le_of_scaled_isometry ρ _ 1 hρ htr zero_le_one ?_
  rw [Complex.ofReal_one, one_pow, one_smul]
  exact Unitary.star_mul_self_of_mem hm

/-- Real linearity in the second direction, also for arbitrary mixed states. -/
def twoPointLinear (ρ : Matrix (Spin n) (Spin n) ℂ) (u : V n) : V n →ₗ[ℝ] ℝ where
  toFun := twoPointReal ρ u
  map_add' x y := by
    simp only [twoPointReal, gamma_add, mul_add, trace_add, Complex.add_re]
  map_smul' r x := by
    simp only [twoPointReal, gamma_smul, mul_smul_comm, trace_smul,
      Complex.smul_re, RingHom.id_apply]

theorem pairCoeff_twoPoint (ρ : Matrix (Spin n) (Spin n) ℂ) (x : Fin 2 → V n) :
    frameCoeff ρ (fun j => gamma (x j)) {0,1} = twoPointReal ρ (x 0) (x 1) := by
  have hs : ({0,1} : Finset (Fin 2)).sort (· ≤ ·) = [0,1] := by
    have hij : (0 : Fin 2) < 1 := by decide
    rw [Finset.sort_insert (· ≤ ·) (by simpa using hij.le) (by simp [hij.ne])]
    simp
  rw [frameCoeff, hs, Finset.card_pair (by decide : (0 : Fin 2) ≠ 1), ite_eq_left even_two,
    List.map_cons, List.map_cons, List.map_nil, List.prod_cons, List.prod_cons, List.prod_nil,
    mul_one, show 2 / 2 = 1 by decide, pow_one]
  rfl

theorem measurable_twoPointReal (ρ : Matrix (Spin n) (Spin n) ℂ) (X : Fin 2 → V n) :
    Measurable (fun L : V n → V n => twoPointReal ρ (L (X 0)) (L (X 1))) := by
  have h : Measurable (fun L : V n → V n => L ∘ X) :=
    Measurable.of_eval fun j => measurable_pi_apply (X := fun _ : V n => V n) (X j)
  have h' : Measurable (fun L : V n → V n =>
      frameCoeff ρ (fun j => gamma ((L ∘ X) j)) ({0,1} : Finset (Fin 2))) :=
    (measurable_frameCoeff_gamma ρ _).comp h
  simp_rw [pairCoeff_twoPoint] at h'
  exact h'

/-- One-mode identity on a pair of directions, with the empty word included. -/
theorem one_frame_sum (ρ : Matrix (Spin n) (Spin n) ℂ)
    (htr : ρ.trace = 1) (x : Fin 2 → V n) :
    (∑ s, frameCoeff ρ (fun i => gamma (x i)) s ^ 2) =
      1 + twoPointReal ρ (x 0) (x 1) ^ 2 := by
  have hu : (Finset.univ : Finset (Finset (Fin 2))) =
      {∅, {0}, {1}, {0, 1}} := by decide
  have ho (i : Fin 2) :
      frameCoeff ρ (fun j => gamma (x j)) {i} = 0 :=
    frameCoeff_of_not_even _ _ (by simp)
  have hp := pairCoeff_twoPoint ρ x
  rw [hu]
  norm_num [ho, hp, htr]

/-- In finite dimension the vacuum dominates the one-mode tail at *every*
threshold simultaneously, including thresholds outside the support. -/
theorem vacuum_one_domination (ρ : Matrix (Spin n) (Spin n) ℂ)
    (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) (X : Fin 2 → V n)
    (hX : Orthonormal ℝ X) (r : ℝ) :
    (orthogonalHaar (V n)).real
        {R | r < ∑ s, frameCoeff ρ (fun i => gamma (R (X i))) s ^ 2} ≤
      (orthogonalHaar (V n)).real
        {R | r < ∑ s, frameCoeff (vacuumDensity n) (fun i => gamma (R (X i))) s ^ 2} := by
  let K := ℝ ∙ X 0
  let v : Kᗮ := ⟨X 1, Submodule.mem_orthogonal_singleton_iff_inner_right.mpr
    (hX.2 (show (0 : Fin 2) ≠ 1 by decide))⟩
  let f : (V n → V n) → ℝ := fun L => twoPointReal ρ (L (X 0)) (L (X 1))
  let g : (V n → V n) → ℝ := fun L => ⟪vacuumDirection n (L (X 0)), L (X 1)⟫
  have hf : Measurable f := measurable_twoPointReal ρ X
  have hg : Measurable g :=
    Measurable.inner (𝕜 := ℝ) ((vacuumDirection n).continuous.measurable.comp
      (measurable_pi_apply (X := fun _ : V n => V n) (X 0))) (measurable_pi_apply (X := fun _ : V n => V n) (X 1))
  have hlin : LastLinear (fun R : V n ≃ₗᵢ[ℝ] V n => R) v f := by
    intro R
    let L : Kᗮ →ₗ[ℝ] ℝ :=
      (twoPointLinear ρ (R (X 0))).comp (R.toLinearMap.comp Kᗮ.subtype)
    have hnorm (y : Kᗮ) (hy : ‖y‖ = 1) : |L y| ≤ 1 :=
      twoPointReal_abs_le ρ hρ htr (R (X 0)) (R y) ((R.norm_map _).trans (hX.1 _))
        ((R.norm_map _).trans hy)
    obtain ⟨b,hb,he⟩ := exists_unit_riesz L hnorm
    refine ⟨b,hb,?_⟩
    intro T hT y hy
    change twoPointReal ρ (R (T (X 0))) (R (T (X 1))) = _
    rw [hT (X 0) (mem_span_singleton_self _), show T (X 1) = (y : V n) from hy]
    exact he y
  have hunit : ∀ R : V n ≃ₗᵢ[ℝ] V n, ∃ c : Kᗮ, ‖c‖ = 1 ∧
      ∀ T : V n ≃ₗᵢ[ℝ] V n, (∀ z ∈ K, T z = z) → ∀ y : Kᗮ, T v = (y : V n) →
        g (fun z => R (T z)) = ⟪c,y⟫ := by
    intro R
    have horth : R.symm (vacuumDirection n (R (X 0))) ∈ Kᗮ := by
      apply Submodule.mem_orthogonal_singleton_iff_inner_left.mpr
      rw [LinearIsometryEquiv.inner_map_eq_flip, LinearIsometryEquiv.symm_symm,
        vacuumDirection_orthogonal]
    refine ⟨⟨_,horth⟩, ?_, ?_⟩
    · change ‖R.symm (vacuumDirection n (R (X 0)))‖ = 1
      rw [R.symm.norm_map, (vacuumDirection n).norm_map, R.norm_map, hX.1]
    · intro T hT y hy
      change ⟪vacuumDirection n (R (T (X 0))), R (T (X 1))⟫ = _
      rw [hT (X 0) (mem_span_singleton_self _), show T (X 1) = (y : V n) from hy]
      exact (R.symm.inner_map_eq_flip _ _).symm
  have hcomp := haar_last_linear_domination (v := v) (show ‖v‖ = 1 from hX.1 1)
    hf hg hlin hunit r
  have hγ (R : V n ≃ₗᵢ[ℝ] V n) :
      (∑ s, frameCoeff ρ (fun i => gamma (R (X i))) s ^ 2) =
        1 + f (fun z => R z)^2 :=
    one_frame_sum ρ htr (fun i => R (X i))
  have hΩ (R : V n ≃ₗᵢ[ℝ] V n) :
      (∑ s, frameCoeff (vacuumDensity n) (fun i => gamma (R (X i))) s ^ 2) =
        1 + g (fun z => R z)^2 :=
    vacuum_one_purity (fun i => R (X i)) (hX.comp_linearIsometryEquiv R)
  simp_rw [hγ, hΩ]
  exact hcomp

end SYK
