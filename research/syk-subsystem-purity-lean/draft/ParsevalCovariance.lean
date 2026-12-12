module

public import SYK.PrefixChange
public import SYK.ParsevalPair
import Mathlib.Tactic.Ring

/-!
# From ambient ordered coefficients to local trace contractions

These statements give a route to the two matrix covariance laws in
purity (8). The three trace arguments use a pointwise extension of the
original orthonormal frame. No dependence on the extension remains.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix ComplexOrder

namespace SYK

variable {m n : ℕ}

theorem trace_frameReduction_list (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    (l : List (Fin (2*m))) :
    (frameReduction A (gamma ∘ v) * (l.map (majorana m)).prod).trace =
      if Even l.length then (A * (l.map (gamma ∘ v)).prod).trace else 0 := by
  obtain ⟨T, U, hU, ht⟩ := exists_frame_realization h hv
  have hu : U * Uᴴ = 1 := Unitary.mul_star_self_of_mem hU.unitary
  have ha (k : List (Fin (2*m))) : ActsOnPrefix h (k.map (majorana m)).prod
      (k.map (prefixMajorana h)).prod := by
    induction k with
    | nil =>
      simp only [ActsOnPrefix, List.map_nil, List.prod_nil,
        submatrix_one_equiv, one_kronecker_one]
    | cons i k ih =>
      simp only [List.map_cons, List.prod_cons]
      exact ActsOnPrefix.mul (show ActsOnPrefix h (majorana m i) (prefixMajorana h i)
        from majorana_joinSpin h i) ih
  have hb (k : List (Fin (2*m))) :
      U * (k.map (prefixMajorana h)).prod = (k.map (gamma ∘ v)).prod * U := by
    induction k with
    | nil => simp
    | cons i k ih =>
      rw [List.map_cons, List.map_cons, List.prod_cons, List.prod_cons,
        ← Matrix.mul_assoc, hU.prefix_intertwine h i, ht, Matrix.mul_assoc, ih,
        Matrix.mul_assoc]
  have hc (k : List (Fin (2*m))) :
      parity n * (k.map (gamma ∘ v)).prod =
        ((-1 : ℂ)^k.length) • ((k.map (gamma ∘ v)).prod * parity n) := by
    induction k with
    | nil => simp
    | cons i k ih =>
      rw [List.map_cons, List.prod_cons, List.length_cons, ← Matrix.mul_assoc,
        Function.comp_apply, parity_gamma, Matrix.neg_mul, Matrix.mul_assoc, ih,
        Matrix.mul_smul, pow_succ, mul_neg_one, neg_smul, Matrix.mul_assoc]
  have hd : (parity n * A * parity n * (l.map (gamma ∘ v)).prod).trace =
      (-1 : ℂ) ^ l.length * (A * (l.map (gamma ∘ v)).prod).trace := by
    rw [Matrix.mul_assoc, Matrix.mul_assoc, trace_mul_comm (parity n), hc,
      Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_assoc, Matrix.mul_assoc,
      parity_mul_self, Matrix.mul_one, trace_smul, smul_eq_mul]
  have he : frameReduction A (gamma ∘ v) = reduceSpin m n h (Uᴴ * parityAverage A * U) := by
    rw [← ht, hU.frameReduction_rotatedPrefix h _ hA]
  rw [he, (ha l).trace, Matrix.mul_assoc, Matrix.mul_assoc, hb, trace_mul_comm Uᴴ,
    Matrix.mul_assoc, Matrix.mul_assoc, hu, Matrix.mul_one, parityAverage, Matrix.smul_mul,
    Matrix.add_mul, trace_smul, trace_add, hd, smul_eq_mul, neg_one_pow_eq_ite]
  split <;> ring

theorem orderedCoeff_frameReduction (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    (l : List (Fin (2*m))) :
    orderedCoeff (frameReduction A (gamma ∘ v)) (majorana m) l =
      orderedCoeff A (gamma ∘ v) l := by
  rw [orderedCoeff, orderedCoeff, trace_frameReduction_list h hv A hA]
  by_cases he : Even l.length <;> simp [he]

theorem frameReduction_commute_parity (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef) :
    parity m * frameReduction A (gamma ∘ v) = frameReduction A (gamma ∘ v) * parity m := by
  let B := frameReduction A (gamma ∘ v)
  have hh : B.IsHermitian := (frameReduction_state h hv A hA).1.isHermitian
  have he : parity m * (((2 : ℂ) ^ m) • B) = (((2 : ℂ) ^ m) • B) * parity m := by
    rw [word_expansion, Matrix.mul_sum, Matrix.sum_mul]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [Matrix.mul_smul, Matrix.smul_mul]
    by_cases hs : Even s.card
    · rw [parity_word_of_even hs]
    have hz : (B * word s).trace = 0 := by
      have ht := trace_frameReduction_list h hv A hA (s.sort (· ≤ ·))
      rw [Finset.length_sort, ite_eq_right hs] at ht
      exact ht
    have hz' : ((word s)ᴴ * B).trace = 0 := by
      have he' := congrArg star hz
      rw [← trace_conjTranspose, conjTranspose_mul, hh.eq, star_zero] at he'
      exact he'
    rw [hz', zero_smul, zero_smul]
  rw [Matrix.mul_smul, Matrix.smul_mul] at he
  exact smul_right_injective _ (pow_ne_zero m (two_ne_zero : (2 : ℂ) ≠ 0)) he

theorem contractionX_frameReduction (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef) :
    contractionX A (gamma ∘ v) = contractionX (frameReduction A (gamma ∘ v)) (majorana m) := by
  apply Matrix.ext
  intro i j
  simp only [contractionX, Matrix.of_apply, frontCoeff, orderedCoeff_frameReduction h hv A hA]

theorem contractionL_frameReduction (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef) :
    contractionL A (gamma ∘ v) = contractionL (frameReduction A (gamma ∘ v)) (majorana m) := by
  apply Matrix.ext
  intro i j
  simp only [contractionL, Matrix.of_apply, pairCoeff, ← orderedCoeff_sort,
    orderedCoeff_frameReduction h hv A hA]

section Algebra
variable {σ : Type*} [Fintype σ] [DecidableEq σ]
    {P Q U : Matrix σ σ ℂ} (B : Matrix σ σ ℂ)

private lemma intertwine_left_mul (h : U * P = Q * U) (hp : P.IsHermitian)
    (hq : Q.IsHermitian) : P * (Uᴴ * B * U) = Uᴴ * (Q * B) * U := by
  have he := congrArg Matrix.conjTranspose h
  rw [conjTranspose_mul, conjTranspose_mul, hp.eq, hq.eq] at he
  rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, he, Matrix.mul_assoc Uᴴ Q B]

private lemma intertwine_right_mul (h : U * P = Q * U) :
    Uᴴ * B * U * P = Uᴴ * (B * Q) * U := by
  rw [Matrix.mul_assoc _ U P, h, ← Matrix.mul_assoc, Matrix.mul_assoc Uᴴ B Q]

theorem halfComm_conjugate (h : U * P = Q * U) (hp : P.IsHermitian)
    (hq : Q.IsHermitian) :
    halfComm P (Uᴴ * B * U) = Uᴴ * halfComm Q B * U := by
  rw [halfComm, halfComm, intertwine_left_mul B h hp hq, intertwine_right_mul B h,
    Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_sub, Matrix.sub_mul]

theorem halfAnti_conjugate (h : U * P = Q * U) (hp : P.IsHermitian)
    (hq : Q.IsHermitian) :
    halfAnti P (Uᴴ * B * U) = Uᴴ * halfAnti Q B * U := by
  rw [halfAnti, halfAnti, intertwine_left_mul B h hp hq, intertwine_right_mul B h,
    Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_add, Matrix.add_mul]

theorem trace_conjugate_product (hu : U * Uᴴ = 1) (A : Matrix σ σ ℂ) :
    (Uᴴ * B * U * (Uᴴ * A * U)).trace = (B * A).trace := by
  have hc (D : Matrix σ σ ℂ) : U * (Uᴴ * D) = D := by
    rw [← Matrix.mul_assoc, hu, Matrix.one_mul]
  calc
    _ = (Uᴴ * (B * A) * U).trace := by simp only [Matrix.mul_assoc, hc]
    _ = _ := by rw [trace_mul_cycle, hu, Matrix.one_mul]

end Algebra

theorem halfComm_gamma (r : V m) (B : Matrix (Spin m) (Spin m) ℂ) :
    halfComm (gamma r) B = ∑ i, r i • halfComm (majorana m i) B := by
  simp only [halfComm, gamma_eq_sum_real, Matrix.sum_mul, Matrix.mul_sum, Matrix.mul_smul,
    Matrix.smul_mul, ← Finset.sum_sub_distrib, Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← smul_sub, smul_comm]

theorem halfAnti_gamma (r : V m) (B : Matrix (Spin m) (Spin m) ℂ) :
    halfAnti (gamma r) B = ∑ i, r i • halfAnti (majorana m i) B := by
  simp only [halfAnti, gamma_eq_sum_real, Matrix.sum_mul, Matrix.mul_sum, Matrix.mul_smul,
    Matrix.smul_mul, ← Finset.sum_add_distrib, Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← smul_add, smul_comm]

theorem halfAnti_gamma_halfComm (r q : V m) (B : Matrix (Spin m) (Spin m) ℂ) :
    halfAnti (gamma q) (halfComm (gamma r) B) =
      ∑ i, ∑ j, (r i * q j) • halfAnti (majorana m j) (halfComm (majorana m i) B) := by
  rw [halfComm_gamma]
  have he (P : Matrix (Spin m) (Spin m) ℂ) (F : Fin (2*m) → Matrix (Spin m) (Spin m) ℂ) :
      halfAnti P (∑ i, r i • F i) = ∑ i, r i • halfAnti P (F i) := by
    simp only [halfAnti, Matrix.sum_mul, Matrix.mul_sum, Matrix.mul_smul,
      Matrix.smul_mul, ← Finset.sum_add_distrib, Finset.smul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← smul_add, smul_comm]
  rw [he]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [halfAnti_gamma, Finset.smul_sum]
  exact Finset.sum_congr rfl fun j _ => (smul_smul _ _ _)

end SYK
