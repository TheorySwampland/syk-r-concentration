module

public import SYK.MomentProjection
public import SYK.RotationForm
public import Mathlib.Data.Fin.VecNotation

/-!
# Two leading slots of the antisymmetric Majorana form

Fix an orthonormal tail `v` and write `P` for projection onto its orthogonal
complement. Alternation first removes the components of both free inputs
along the tail. The bivector formula for the projected pair then holds
even when the two remaining inputs are not orthogonal to one another.
-/

@[expose] public section

noncomputable section

open Matrix Real ResearchAtlas.Foundation.SYK
open scoped InnerProductSpace Matrix Matrix.Norms.L2Operator ComplexOrder

namespace SYK.Quadratic

variable {n k : ℕ}

/-- Span of the fixed input directions. -/
def frozen (v : Fin k → V n) : Submodule ℝ (V n) := Submodule.span ℝ (Set.range v)

lemma frozen_finrank (v : Fin k → V n) : Module.finrank ℝ (frozen v) ≤ k := by
  simpa only [frozen, Set.finrank, Fintype.card_fin] using
    finrank_range_le_card (R := ℝ) v

lemma first_pair_swap (f : V n [⋀^Fin (k+2)]→ₗ[ℝ] ℝ) (v : Fin k → V n) (x y : V n) :
    f (vecCons x (vecCons y v)) = -f (vecCons y (vecCons x v)) := by
  have h : (0 : Fin (k+2)) ≠ 1 := Fin.zero_ne_one'
  simpa only [Matrix.cons_cons_comp_swap_zero_one] using
    f.map_swap (vecCons y (vecCons x v)) h

lemma first_slot_zero (f : V n [⋀^Fin (k+2)]→ₗ[ℝ] ℝ) (v : Fin k → V n)
    (x y : V n) (hx : x ∈ frozen v) :
    f (vecCons x (vecCons y v)) = 0 := by
  unfold frozen at hx
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨i, rfl⟩ := hx
    exact f.map_eq_zero_of_eq _ (i := 0) (j := i.succ.succ)
      (by rw [cons_val_zero, cons_val_succ, cons_val_succ]) (Fin.succ_ne_zero _).symm
  | zero => exact f.map_coord_zero 0 (cons_val_zero _ _)
  | add x z hx hz ihx ihz => rw [f.map_vecCons_add, ihx, ihz, zero_add]
  | smul a x hx ih => rw [f.map_vecCons_smul, ih, smul_zero]

lemma first_slot_project (f : V n [⋀^Fin (k+2)]→ₗ[ℝ] ℝ) (v : Fin k → V n)
    (x y : V n) :
    f (vecCons ((frozen v)ᗮ.starProjection x) (vecCons y v)) =
      f (vecCons x (vecCons y v)) := by
  rw [Submodule.starProjection_orthogonal_val, sub_eq_add_neg, f.map_vecCons_add,
    first_slot_zero f v _ y ((frozen v).neg_mem ((frozen v).starProjection_apply_mem x)), add_zero]

lemma pair_project (f : V n [⋀^Fin (k+2)]→ₗ[ℝ] ℝ) (v : Fin k → V n) (x y : V n) :
    f (vecCons ((frozen v)ᗮ.starProjection x) (vecCons ((frozen v)ᗮ.starProjection y) v)) =
      f (vecCons x (vecCons y v)) := by
  rw [first_slot_project, first_pair_swap, first_slot_project, first_pair_swap f v y x, neg_neg]

lemma pairwise_prepend {v : Fin k → V n}
    (hv : Pairwise (fun i j ↦ ⟪v i, v j⟫_ℝ = 0))
    {x : V n} (hx : ∀ i, ⟪x, v i⟫_ℝ = 0) :
    Pairwise (fun i j ↦ ⟪vecCons x v i, vecCons x v j⟫_ℝ = 0) := by
  intro i j hij
  cases i using Fin.cases with
  | zero =>
    cases j using Fin.cases with
    | zero => exact (hij rfl).elim
    | succ j => rw [cons_val_zero, cons_val_succ, hx]
  | succ i =>
    cases j using Fin.cases with
    | zero => rw [cons_val_zero, cons_val_succ, real_inner_comm, hx]
    | succ j =>
      rw [cons_val_succ, cons_val_succ]
      exact hv (fun he ↦ hij (congrArg Fin.succ he))

lemma gammaProd_prepend (v : Fin k → V n) (x : V n) :
    gammaProd (vecCons x v) = gamma x * gammaProd v := by
  have h : vecCons x v ∘ Fin.succ = v := funext fun i ↦ cons_val_succ _ _ i
  rw [gammaProd_succ, cons_val_zero, h]

lemma generator_of_orthogonal {x y : V n} (hxy : ⟪x,y⟫_ℝ = 0) :
    generator x y = Complex.I • (gamma x * gamma y) := by
  have hyx : ⟪y,x⟫_ℝ = 0 := by rw [real_inner_comm, hxy]
  rw [generator, gamma_anticommute hyx, sub_neg_eq_add, smul_add, smul_add, ← add_smul,
    show (1/2:ℝ) + 1/2 = 1 by norm_num, one_smul]

/-- Hermitian tail word with its even phase, set to zero at odd degree. -/
def tailTest (v : Fin k → V n) : SpinMat n :=
  if Even k then (Complex.I ^ (k/2)) • gammaProd v else 0

lemma tailTest_hermitian {v : Fin k → V n} (hv : Orthonormal ℝ v) :
    (tailTest v).IsHermitian := by
  obtain ⟨hβ, _, ha⟩ := gamma_orthonormal hv
  unfold tailTest
  split_ifs
  · rw [Matrix.IsHermitian, gammaProd, List.ofFn_eq_map, conjTranspose_smul,
      word_conjTranspose_phase (gamma ∘ v) hβ ha _ (List.nodup_finRange k),
      List.length_finRange, smul_smul, Complex.star_def, map_pow, Complex.conj_I,
      ← mul_pow, neg_mul_neg, mul_one]
  · exact Matrix.isHermitian_zero

lemma tailTest_norm {v : Fin k → V n} (hv : Orthonormal ℝ v) : ‖tailTest v‖ ≤ 1 := by
  unfold tailTest
  split_ifs
  · rw [norm_smul, norm_pow, Complex.norm_I, one_pow, one_mul]
    exact (norm_gammaProd_le v).trans_eq (by simp [hv.1])
  · simp

lemma tailTest_mean (ρ : SpinMat n) {v : Fin k → V n} (hv : Orthonormal ℝ v) :
    Measurement.mean ρ (tailTest v) = angularForm ρ k v := by
  rw [angularForm_of_orthogonal ρ hv.2, tailTest]
  split_ifs
  · rw [Measurement.mean_apply, Matrix.mul_smul, trace_smul, smul_eq_mul]
  · rw [map_zero]

private lemma pair_orthogonal (ρ : SpinMat n) {v : Fin k → V n} (hv : Orthonormal ℝ v)
    {x y : V n} (hx : x ∈ (frozen v)ᗮ) (hy : y ∈ (frozen v)ᗮ)
    (hxy : ⟪x,y⟫_ℝ = 0) :
    angularForm ρ (k+2) (vecCons x (vecCons y v)) = pair ρ (tailTest v) x y := by
  have hvK (i) : v i ∈ frozen v := Submodule.subset_span (Set.mem_range_self i)
  have hy' : ∀ i, ⟪y,v i⟫_ℝ = 0 :=
    fun i ↦ ((frozen v).mem_orthogonal' _).mp hy _ (hvK i)
  have hx' : ∀ i, ⟪x,vecCons y v i⟫_ℝ = 0 := by
    intro i
    cases i using Fin.cases with
    | zero => rw [cons_val_zero, hxy]
    | succ i =>
      rw [cons_val_succ]
      exact ((frozen v).mem_orthogonal' _).mp hx _ (hvK i)
  rw [angularForm_of_orthogonal ρ (pairwise_prepend (pairwise_prepend hv.2 hy') hx'),
    gammaProd_prepend, gammaProd_prepend, pair_apply, tailTest]
  by_cases hk : Even k
  · have hk' : Even (k+2) := hk.add even_two
    rw [ite_eq_left hk, ite_eq_left hk', Measurement.mean_apply, generator_of_orthogonal hxy,
      Matrix.mul_smul, Matrix.smul_mul, smul_smul, ← pow_succ,
      show (k+2)/2 = k/2+1 by omega, Matrix.mul_smul, trace_smul, smul_eq_mul, Matrix.mul_assoc]
  · have hk' : ¬Even (k+2) := by rw [Nat.even_iff] at hk ⊢; omega
    rw [ite_eq_right hk, ite_eq_right hk', Matrix.mul_zero, map_zero]

private lemma pair_free (ρ : SpinMat n) {v : Fin k → V n} (hv : Orthonormal ℝ v)
    {x y : V n} (hx : x ∈ (frozen v)ᗮ) (hy : y ∈ (frozen v)ᗮ) :
    angularForm ρ (k+2) (vecCons x (vecCons y v)) = pair ρ (tailTest v) x y := by
  let c := ⟪x,y⟫_ℝ / ‖y‖^2
  let w := x + (-c) • y
  have hw : w ∈ (frozen v)ᗮ := (frozen v)ᗮ.add_mem hx ((frozen v)ᗮ.smul_mem (-c) hy)
  have hwy : ⟪w,y⟫_ℝ = 0 := by
    by_cases hz : y = 0
    · rw [hz, inner_zero_right]
    rw [show w = x + (-c) • y by rfl, inner_add_left, real_inner_smul_left,
      real_inner_self_eq_norm_sq, neg_mul]
    unfold c
    rw [div_mul_cancel₀ _ (pow_ne_zero 2 (norm_ne_zero_iff.mpr hz)), add_neg_cancel]
  have hzero : angularForm ρ (k+2) (vecCons y (vecCons y v)) = 0 := by
    apply (angularForm ρ (k+2)).map_eq_zero_of_eq _ (i := 0) (j := (0 : Fin (k+1)).succ)
    · rw [cons_val_zero, cons_val_succ, cons_val_zero]
    · exact (Fin.succ_ne_zero _).symm
  have hγ : generator w y = generator x y := by
    rw [generator_swap w y, generator_swap x y]
    unfold w
    rw [generator_add, generator_smul, show generator y y = 0 by simp [generator],
      smul_zero, add_zero]
  have he := pair_orthogonal ρ hv hw hy hwy
  rw [pair_apply, hγ] at he
  unfold w at he
  rw [AlternatingMap.map_vecCons_add, AlternatingMap.map_vecCons_smul, hzero,
    smul_zero, add_zero] at he
  exact he

/-- Exact decomposition of the fully antisymmetric leading pair, at arbitrary
real inputs, in the orientation with those two slots first. -/
theorem angular_pair (ρ : SpinMat n) {v : Fin k → V n} (hv : Orthonormal ℝ v)
    (x y : V n) :
    angularForm ρ (k+2) (vecCons x (vecCons y v)) =
      pair ρ (tailTest v) ((frozen v)ᗮ.starProjection x) ((frozen v)ᗮ.starProjection y) := by
  rw [← pair_project]
  exact pair_free ρ hv (Submodule.starProjection_apply_mem _ _)
    (Submodule.starProjection_apply_mem _ _)

lemma angular_pair_two (ρ : SpinMat n) (x y : V n) :
    angularForm ρ 2 ![x,y] = Measurement.mean ρ (generator x y) := by
  have ha : Orthonormal ℝ (Matrix.vecEmpty : Fin 0 → V n) := by
    constructor
    · intro i; exact Fin.elim0 i
    · intro i; exact Fin.elim0 i
  have hf : frozen (Matrix.vecEmpty : Fin 0 → V n) = ⊥ := by simp [frozen]
  have h := angular_pair ρ ha x y
  rw [hf, Submodule.bot_orthogonal_eq_top] at h
  simpa [tailTest, pair_apply] using h

end SYK.Quadratic
