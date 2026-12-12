module

public import SYK.RotationBivector
public import SYK.MomentUpper
public import Mathlib.LinearAlgebra.Alternating.Curry
public import SYK.TiltTransport
public import Mathlib.Analysis.InnerProductSpace.Dual
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# From the actual variance cutoff to the projected two-slot estimate (draft)

This file uses the `Good` predicate of `SYK.MomentQuadraticState`, not an
independent smallness assumption on the residual. The ordering of the two
free inputs is the front-pair convention. Moving them back to their
original slots supplies a common sign and does not change the square.
-/

@[expose] public section
noncomputable section
open ResearchAtlas.Foundation.SYK Matrix
open scoped Matrix MatrixOrder ComplexOrder

namespace SYK

open Measurement

variable {n k : ℕ} {ι : Type*} [Fintype ι] [LinearOrder ι]

theorem variance_real_smul (ρ X : SpinMat n) (r : ℝ) :
    variance ρ (r • X) = r^2 * variance ρ X := by
  simp only [variance, Matrix.smul_mul, Matrix.mul_smul, map_smul, smul_eq_mul]
  ring

theorem upperQuadratic_coordinates (b : Fin (2*n) × Fin (2*n) → ℝ) :
    Quadratic.upperQuadratic n (fun i j => b (i,j)) =
      (Real.sqrt (2*(n:ℝ)))⁻¹ • ∑ p, b p • slotUpperQuadratic (coordinateVec n) p := by
  rw [Quadratic.upperQuadratic, Fintype.sum_prod_type]
  refine congrArg ((Real.sqrt (2*(n:ℝ)))⁻¹ • ·)
    (Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_)
  by_cases h : i < j <;>
    simp [slotUpperQuadratic, quadraticLetter, coordinateVec, gamma_single, h]

/-- Homogeneity restores the factor `N = 2n` removed by `Quadratic.upperQuadratic`. -/
theorem coordinate_variance_of_good (hn : 0 < n) {ρ : Density n}
    (hg : Quadratic.Good n ρ) (b : Fin (2*n) × Fin (2*n) → ℝ) :
    variance ρ.val (∑ p, b p • slotUpperQuadratic (coordinateVec n) p) ≤
      (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) * ∑ p, (b p)^2 := by
  let N := 2 * (n : ℝ)
  let X := ∑ p, b p • slotUpperQuadratic (coordinateVec n) p
  let s := ∑ p, (b p)^2
  have hN : 0 < N := by unfold N; positivity
  have hs : 0 ≤ s := Finset.sum_nonneg fun _ _ => sq_nonneg _
  rcases eq_or_lt_of_le hs with hs0 | hs'
  · have hb : ∀ p, b p = 0 := by
      intro p
      have hp := (Finset.sum_eq_zero_iff_of_nonneg (s := Finset.univ)
        (f := fun p => (b p)^2) (fun p _ => sq_nonneg _)).mp hs0.symm p (Finset.mem_univ p)
      exact sq_eq_zero_iff.mp hp
    simp [hb, variance]
  let d := Real.sqrt s
  have hd : 0 < d := Real.sqrt_pos.mpr hs'
  have hd2 : d^2 = s := Real.sq_sqrt hs
  let B := fun p => d⁻¹ * b p
  have hB : Quadratic.upperSq n (fun i j => B (i,j)) ≤ 1 := by
    calc
      _ ≤ ∑ p, (B p)^2 := by
        rw [Quadratic.upperSq, Fintype.sum_prod_type]
        refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
        split
        · exact le_rfl
        · exact sq_nonneg _
      _ = 1 := by
        simp only [B, mul_pow, ← Finset.mul_sum, inv_pow, hd2]
        exact inv_mul_cancel₀ hs'.ne'
  have h := (Quadratic.good_iff_upper ρ).mp hg (fun i j => B (i,j)) hB
  have hsum : ∑ p, B p • slotUpperQuadratic (coordinateVec n) p = d⁻¹ • X := by
    simp only [B, X, Finset.smul_sum, smul_smul]
  have heq : X = (Real.sqrt N * d) • Quadratic.upperQuadratic n (fun i j => B (i,j)) := by
    rw [upperQuadratic_coordinates, hsum]
    change X = (Real.sqrt N * d) • (Real.sqrt N)⁻¹ • d⁻¹ • X
    rw [smul_smul, mul_comm (Real.sqrt N), mul_assoc,
      mul_inv_cancel₀ (Real.sqrt_pos.mpr hN).ne', mul_one, smul_inv_smul₀ hd.ne']
  change variance ρ.val X ≤ N * N ^ (-(1/8:ℝ)) * s
  rw [heq, variance_real_smul, mul_pow, Real.sq_sqrt hN.le, hd2]
  exact (mul_le_mul_of_nonneg_left h (mul_nonneg hN.le hs)).trans_eq
    (by change N * s * N^(-(1/8:ℝ)) = _; ring)

/-- The projected form of (6) in the angular manuscript, in every
orthonormal family orthogonal to the tail, conditional only on the
variance cutoff for the same state. -/
theorem slotResidual_frob_of_good (hn : 0 < n) {ρ : Density n}
    (hg : Quadratic.Good n ρ) {K : Fin k → V n} (hk : Even k)
    (hK : Orthonormal ℝ K) {E : ι → V n} (he : Orthonormal ℝ E)
    (heo : ∀ i j, inner ℝ (E i) (K j) = 0) :
    ∑ i, ∑ j, slotResidual ρ.val K (E i) (E j) ^ 2 ≤
      2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) := by
  have hδ : 0 ≤ (2 * (n : ℝ))^(-(1/8:ℝ)) := by positivity
  exact slotResidual_frob_le ρ.property.1 ρ.property.2 hk hK he heo hδ
    (variance_orthogonal_transport
      (mul_nonneg (mul_nonneg zero_le_two (Nat.cast_nonneg _)) hδ)
      (coordinate_variance_of_good hn hg) he)

end SYK

end

/-!
## Cost of removing the complementary projection (draft)

In a basis consisting of the tail directions and a complementary frame,
the projected estimate controls the complement-complement entries. Every
remaining row or column from the tail is a scalar multiple of a row or
column of the two-point form. Its squared length is at most one.
-/

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix ComplexOrder

namespace SYK

variable {n k : ℕ} {ι : Type*} [Fintype ι]

/-- Bessel in a form which does not require a Riesz representative. -/
theorem slot_linear_sum_sq_le_one (L : V n →ₗ[ℝ] ℝ) (hL : ∀ x, |L x| ≤ ‖x‖)
    {v : ι → V n} (hv : Orthonormal ℝ v) :
    ∑ i, (L (v i))^2 ≤ 1 := by
  let c := fun i => L (v i)
  let x := ∑ i, c i • v i
  have hx : ‖x‖ ^ 2 = ∑ i, c i ^ 2 := by
    rw [← real_inner_self_eq_norm_sq]
    simpa only [sq, starRingEnd_apply, star_trivial] using hv.inner_sum c c Finset.univ
  have he : L x = ∑ i, c i ^ 2 := by
    simp only [x, map_sum, map_smul, smul_eq_mul, c, sq]
  have hb := (le_abs_self (L x)).trans (hL x)
  rw [he, ← hx] at hb
  change ∑ i, c i ^ 2 ≤ 1
  rw [← hx]
  nlinarith only [hb, sq_nonneg (‖x‖ - 1)]

def twoFormAtLeft (ρ : SpinMat n) (x : V n) : V n →ₗ[ℝ] ℝ where
  toFun y := angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n))
  map_add' y z := ((angularForm ρ 2).curryLeft x).map_vecCons_add _ y z
  map_smul' r y := ((angularForm ρ 2).curryLeft x).map_vecCons_smul _ r y

def twoFormAtRight (ρ : SpinMat n) (y : V n) : V n →ₗ[ℝ] ℝ where
  toFun x := angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n))
  map_add' x z := (angularForm ρ 2).map_vecCons_add (Matrix.vecCons y 0) x z
  map_smul' r x := (angularForm ρ 2).map_vecCons_smul (Matrix.vecCons y 0) r x

theorem abs_twoForm_le (ρ : SpinMat n) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    (x y : V n) :
    |angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n))| ≤ ‖x‖ * ‖y‖ := by
  refine (abs_angularForm_le ρ hρ ht _).trans_eq ?_
  simp only [Fin.prod_univ_two, prependPair, Fin.cons_zero, Fin.cons_one]

theorem slotResidual_left_tail (ρ : SpinMat n) (K : Fin k → V n)
    (i : Fin k) (y : V n) :
    slotResidual ρ K (K i) y = -(angularForm ρ k K * twoFormAtLeft ρ (K i) y) := by
  have h : angularForm ρ (k + 2) (prependPair (K i) y K) = 0 := by
    apply (angularForm ρ (k + 2)).map_eq_zero_of_eq _ (i := 0) (j := i.succ.succ)
    · simp [prependPair]
    · exact (Fin.succ_ne_zero _).symm
  rw [slotResidual, h, zero_sub]
  rfl

theorem slotResidual_right_tail (ρ : SpinMat n) (K : Fin k → V n)
    (i : Fin k) (x : V n) :
    slotResidual ρ K x (K i) = -(angularForm ρ k K * twoFormAtRight ρ (K i) x) := by
  have h : angularForm ρ (k + 2) (prependPair x (K i) K) = 0 := by
    apply (angularForm ρ (k + 2)).map_eq_zero_of_eq _
      (i := Fin.succ (0 : Fin (k+1))) (j := i.succ.succ)
    · simp [prependPair]
    · exact (Fin.succ_injective _).ne (Fin.succ_ne_zero _).symm
  rw [slotResidual, h, zero_sub]
  rfl

theorem slotResidual_left_row {ρ : SpinMat n} (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    {K : Fin k → V n} (hK : Orthonormal ℝ K) {v : ι → V n} (hv : Orthonormal ℝ v)
    (i : Fin k) :
    (∑ j, slotResidual ρ K (K i) (v j) ^ 2) ≤ 1 := by
  have hL : ∀ y, |twoFormAtLeft ρ (K i) y| ≤ ‖y‖ := fun y =>
    (abs_twoForm_le ρ hρ ht (K i) y).trans_eq (by rw [hK.1, one_mul])
  have ha : |angularForm ρ k K| ≤ 1 :=
    (abs_angularForm_le ρ hρ ht K).trans_eq (by simp [hK.1])
  have ha' : (angularForm ρ k K)^2 ≤ 1 := by
    simpa using pow_le_pow_left₀ (abs_nonneg _) ha 2
  simp only [slotResidual_left_tail, neg_sq, mul_pow, ← Finset.mul_sum]
  exact mul_le_one₀ ha' (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (slot_linear_sum_sq_le_one _ hL hv)

theorem slotResidual_right_column {ρ : SpinMat n} (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    {K : Fin k → V n} (hK : Orthonormal ℝ K) {v : ι → V n} (hv : Orthonormal ℝ v)
    (i : Fin k) :
    (∑ j, slotResidual ρ K (v j) (K i) ^ 2) ≤ 1 := by
  have hL : ∀ y, |twoFormAtRight ρ (K i) y| ≤ ‖y‖ := fun y =>
    (abs_twoForm_le ρ hρ ht y (K i)).trans_eq (by rw [hK.1, mul_one])
  have ha : |angularForm ρ k K| ≤ 1 :=
    (abs_angularForm_le ρ hρ ht K).trans_eq (by simp [hK.1])
  have ha' : (angularForm ρ k K)^2 ≤ 1 := by
    simpa using pow_le_pow_left₀ (abs_nonneg _) ha 2
  simp only [slotResidual_right_tail, neg_sq, mul_pow, ← Finset.mul_sum]
  exact mul_le_one₀ ha' (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (slot_linear_sum_sq_le_one _ hL hv)

variable [LinearOrder ι]

/-- The projected estimate plus the exact price of the extra rows
and columns. A complete concatenated frame gives the full Frobenius norm. -/
theorem full_slotResidual_frob_of_good (hn : 0 < n) {ρ : Density n}
    (hg : Quadratic.Good n ρ) {K : Fin k → V n} (hk : Even k)
    {E : ι → V n} (hfull : Orthonormal ℝ (Sum.elim K E)) :
    ∑ i, ∑ j, slotResidual ρ.val K (Sum.elim K E i) (Sum.elim K E j) ^ 2 ≤
      2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) + 2 * k := by
  have hK : Orthonormal ℝ K := hfull.comp Sum.inl Sum.inl_injective
  have hE : Orthonormal ℝ E := hfull.comp Sum.inr Sum.inr_injective
  have heo : ∀ i j, inner ℝ (E i) (K j) = 0 := fun i j =>
    hfull.2 (show Sum.inr i ≠ Sum.inl j by simp)
  let R := slotResidual ρ.val K
  have hll : ∑ i : Fin k, ∑ j, R (K i) (Sum.elim K E j) ^ 2 ≤ k := by
    refine (Finset.sum_le_sum fun i _ =>
      slotResidual_left_row ρ.property.1 ρ.property.2 hK hfull i).trans_eq ?_
    simp
  have hrl : ∑ i : ι, ∑ j, R (E i) (K j) ^ 2 ≤ k := by
    rw [Finset.sum_comm]
    refine (Finset.sum_le_sum fun j _ =>
      slotResidual_right_column ρ.property.1 ρ.property.2 hK hE j).trans_eq ?_
    simp
  have hrr := slotResidual_frob_of_good hn hg hk hK hE heo
  rw [Fintype.sum_sum_type]
  refine (add_le_add hll ?_).trans_eq (show (k : ℝ) + (k +
    2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ)))) = _ by ring)
  simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, Finset.sum_add_distrib]
  exact add_le_add hrl hrr

end SYK

end

/-!
## A two-slot residual as a test of a random column (draft)

The sign associated with any fixed permutation is retained in the raw
coefficient and in its factorized part. It cancels from their squared
difference. The tail and its test operator must be fixed on the
conditional probability space.
-/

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
  rw [slotResidual, ← Real.norm_eq_abs, two_mul (‖x‖ * ‖y‖)]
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
