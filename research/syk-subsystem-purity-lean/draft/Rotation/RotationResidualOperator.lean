module

public import SYK.RotationFullResidual
public import SYK.TiltResidual
public import Mathlib.Analysis.InnerProductSpace.Dual
import Mathlib.Tactic.Positivity

/-!
# A two-slot residual as a test of a random column (draft)

The sign associated with any fixed permutation is retained in the raw
coefficient and in its factorized part. It cancels from their squared
difference. The tail and its test operator must be fixed on the
conditional probability space.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK InnerProductSpace MeasureTheory
open scoped Matrix ComplexOrder

namespace SYK

variable {n k : ℕ}

/-- First free input, with the second held fixed. -/
def angularFreeLeft (ρ : SpinMat n) (K : Fin k → V n) (y : V n) : V n →ₗ[ℝ] ℝ where
  toFun x := angularForm ρ (k+2) (prependPair x y K)
  map_add' x z := (angularForm ρ (k+2)).map_vecCons_add (Matrix.vecCons y K) x z
  map_smul' r x := (angularForm ρ (k+2)).map_vecCons_smul (Matrix.vecCons y K) r x

/-- Second free input, with the first held fixed. -/
def angularFreeRight (ρ : SpinMat n) (K : Fin k → V n) (x : V n) : V n →ₗ[ℝ] ℝ where
  toFun y := angularForm ρ (k+2) (prependPair x y K)
  map_add' y z := ((angularForm ρ (k+2)).curryLeft x).map_vecCons_add K y z
  map_smul' r y := ((angularForm ρ (k+2)).curryLeft x).map_vecCons_smul K r y

def residualFreeLeft (ρ : SpinMat n) (K : Fin k → V n) (y : V n) : V n →ₗ[ℝ] ℝ :=
  angularFreeLeft ρ K y - angularForm ρ k K • twoFormAtRight ρ y

def residualFreeRight (ρ : SpinMat n) (K : Fin k → V n) (x : V n) : V n →ₗ[ℝ] ℝ :=
  angularFreeRight ρ K x - angularForm ρ k K • twoFormAtLeft ρ x

/-- The sign convention is `inner x (R y) = R(x,y)`. -/
def residualVector (ρ : SpinMat n) (K : Fin k → V n) (y : V n) : V n :=
  (toDual ℝ (V n)).symm ((residualFreeLeft ρ K y).toContinuousLinearMap)

theorem residualVector_inner (ρ : SpinMat n) (K : Fin k → V n) (x y : V n) :
    inner ℝ (residualVector ρ K y) x = slotResidual ρ K x y := by
  rw [residualVector, toDual_symm_apply]
  rfl

def slotOperator (ρ : SpinMat n) (K : Fin k → V n) : V n →L[ℝ] V n :=
  LinearMap.toContinuousLinearMap {
    toFun := residualVector ρ K
    map_add' := by
      intro y z
      refine ext_inner_right ℝ fun x => ?_
      rw [inner_add_left, residualVector_inner, residualVector_inner, residualVector_inner]
      exact (residualFreeRight ρ K x).map_add y z
    map_smul' := by
      intro r y
      refine ext_inner_right ℝ fun x => ?_
      rw [RingHom.id_apply, real_inner_smul_left, residualVector_inner, residualVector_inner]
      exact (residualFreeRight ρ K x).map_smul r y }

theorem inner_slotOperator (ρ : SpinMat n) (K : Fin k → V n) (x y : V n) :
    inner ℝ x (slotOperator ρ K y) = slotResidual ρ K x y := by
  rw [real_inner_comm]
  exact residualVector_inner ρ K x y

theorem slotResidual_permutation (ρ : SpinMat n) (K : Fin k → V n) (x y : V n)
    (σ : Equiv.Perm (Fin (k+2))) :
    angularForm ρ (k+2) ((prependPair x y K) ∘ σ) -
      (Equiv.Perm.sign σ • angularForm ρ k K) *
        angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n)) =
      Equiv.Perm.sign σ • slotResidual ρ K x y := by
  rw [(angularForm ρ (k+2)).map_perm, slotResidual, smul_sub, smul_mul_assoc]

theorem slotResidual_abs_le (ρ : SpinMat n) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    {K : Fin k → V n} (hK : Orthonormal ℝ K) (x y : V n) :
    |slotResidual ρ K x y| ≤ 2 * (‖x‖ * ‖y‖) := by
  have hA : |angularForm ρ k K| ≤ 1 :=
    (abs_angularForm_le ρ hρ ht K).trans_eq (by simp [hK.1])
  have hC : |angularForm ρ (k+2) (prependPair x y K)| ≤ ‖x‖ * ‖y‖ := by
    refine (abs_angularForm_le ρ hρ ht _).trans_eq ?_
    simp only [prependPair, Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ,
      hK.1, Finset.prod_const_one, mul_one]
  rw [slotResidual, ← Real.norm_eq_abs, two_mul]
  refine (norm_sub_le _ _).trans ?_
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_mul]
  exact add_le_add hC ((mul_le_of_le_one_left (abs_nonneg _) hA).trans
    (abs_twoForm_le ρ hρ ht x y))

theorem slotOperator_norm_le (ρ : SpinMat n) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    {K : Fin k → V n} (hK : Orthonormal ℝ K) : ‖slotOperator ρ K‖ ≤ 2 := by
  refine (slotOperator ρ K).opNorm_le_bound zero_le_two fun y => ?_
  by_cases h : slotOperator ρ K y = 0
  · rw [h, norm_zero]
    positivity
  · have hp := norm_pos_iff.mpr h
    have hb := slotResidual_abs_le ρ hρ ht hK (slotOperator ρ K y) y
    rw [← inner_slotOperator, real_inner_self_eq_norm_sq, abs_of_nonneg (sq_nonneg _),
      sq, mul_left_comm (2 : ℝ)] at hb
    exact (mul_le_mul_iff_of_pos_left hp).mp hb

/-- A tail extension is used pointwise, with no measurable choice. -/
theorem exists_tail_basis {K : Fin k → V n} (hK : Orthonormal ℝ K) :
    ∃ b : OrthonormalBasis (Fin k ⊕ Fin (2*n - k)) ℝ (V n), ∀ i, b (.inl i) = K i := by
  let I := Fin k ⊕ Fin (2*n - k)
  let v : I → V n := Sum.elim K (fun _ => 0)
  let s := Set.range (Sum.inl : Fin k → I)
  have hs : Orthonormal ℝ (s.domRestrict v) := by
    constructor
    · rintro ⟨_, i, rfl⟩
      exact hK.1 i
    · rintro ⟨_, i, rfl⟩ ⟨_, j, rfl⟩ hij
      exact hK.2 (show i ≠ j from fun h =>
        hij (Subtype.ext (congrArg (Sum.inl : Fin k → I) h)))
  have hr : Module.finrank ℝ (V n) = 2 * n := by
    change Module.finrank ℝ (EuclideanSpace ℝ (Fin (2*n))) = 2*n
    rw [finrank_euclideanSpace, Fintype.card_fin]
  have hk := hK.linearIndependent.fintype_card_le_finrank
  rw [Fintype.card_fin, hr] at hk
  have hd : Module.finrank ℝ (V n) = Fintype.card I := by
    rw [hr]
    simp only [I, Fintype.card_sum, Fintype.card_fin]
    omega
  obtain ⟨b,hb⟩ := hs.exists_orthonormalBasis_extension_of_card_eq (v := v) hd
  exact ⟨b,fun i => hb (.inl i) ⟨i,rfl⟩⟩

/-- The full squared Hilbert–Schmidt bound in the actual row convention of
`ColumnSecondMoment.linear_image`. -/
theorem slotOperator_frob (hn : 0 < n) {ρ : Density n}
    (hg : Quadratic.Good n ρ) {K : Fin k → V n} (hk : Even k)
    (hK : Orthonormal ℝ K) :
    ∃ b : OrthonormalBasis (Fin k ⊕ Fin (2*n - k)) ℝ (V n),
      (∑ i, ‖ContinuousLinearMap.adjoint (slotOperator ρ.val K) (b i)‖^2) ≤
        2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) + 2 * k := by
  obtain ⟨b,hb⟩ := exists_tail_basis hK
  let E := fun i : Fin (2*n - k) => b (.inr i)
  have he : ⇑b = Sum.elim K E := by
    funext i
    cases i with
    | inl j => exact hb j
    | inr j => rfl
  have hfull : Orthonormal ℝ (Sum.elim K E) := he ▸ b.orthonormal
  refine ⟨b, ?_⟩
  refine le_trans ?_ (full_slotResidual_frob_of_good hn hg hk hfull)
  apply le_of_eq
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← b.sum_sq_inner_left]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [ContinuousLinearMap.adjoint_inner_left, inner_slotOperator, he]

/-- Parseval in the two argument slots. This removes any dependence of
the row estimate on the auxiliary completion of the tail. -/
theorem slot_row_sum_eq {ι κ : Type*} [Fintype ι] [Fintype κ]
    (L : V n →L[ℝ] V n) (b : OrthonormalBasis ι ℝ (V n))
    (c : OrthonormalBasis κ ℝ (V n)) :
    ∑ i, ‖ContinuousLinearMap.adjoint L (b i)‖^2 = ∑ j, ‖L (c j)‖^2 := by
  calc
    _ = ∑ i, ∑ j, inner ℝ (b i) (L (c j)) ^ 2 := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← c.sum_sq_inner_left]
      simp only [ContinuousLinearMap.adjoint_inner_left]
    _ = _ := by
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun j _ => b.sum_sq_inner_right _

/-- A fixed basis can be used for every tail and every good state. -/
theorem slotOperator_frob_in_basis (hn : 0 < n) {ρ : Density n}
    (hg : Quadratic.Good n ρ) {K : Fin k → V n} (hk : Even k)
    (hK : Orthonormal ℝ K) {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ (V n)) :
    (∑ i, ‖ContinuousLinearMap.adjoint (slotOperator ρ.val K) (b i)‖^2) ≤
      2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) + 2 * k := by
  obtain ⟨u,hu⟩ := slotOperator_frob hn hg hk hK
  rw [slot_row_sum_eq _ b b, ← slot_row_sum_eq _ u b]
  exact hu

/-- Residual estimate on the conditional probability space of one column.
The input is an actual uncentered test bound, without independence assumptions. -/
theorem slotOperator_column_tail {Ω : Type*} [MeasurableSpace Ω]
    {μ : Measure Ω} [IsFiniteMeasure μ] {g : Ω → V n} {C η : ℝ}
    (h : ColumnSecondMoment μ g C) (hC : 0 ≤ C) (hη : 0 < η)
    (hn : 0 < n) {ρ : Density n} (hg : Quadratic.Good n ρ)
    {K : Fin k → V n} (hk : Even k) (hK : Orthonormal ℝ K) :
    μ.real {ω | η < ‖slotOperator ρ.val K (g ω)‖} ≤
      C * (2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) + 2 * k) / η^2 := by
  obtain ⟨b,hb⟩ := slotOperator_frob hn hg hk hK
  exact (h.linear_image_tail b (slotOperator ρ.val K) hη).trans
    (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hb hC) (sq_nonneg _))

end SYK
