module

public import SYK.SpinLift
public import SYK.ParsevalWord
import Mathlib.Tactic.NormNum

/-!
# Rotation preserves the quartic subspace

Conjugation by all Majoranas, summed over an orthonormal basis, acts on a
degree-`k` word by the scalar `(-1)^k (2n - 2k)`. This intrinsically isolates
the degree-four subspace, without computing minors or changing the ordering
of the four real coupling indices.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix

namespace SYK

variable {n : ℕ}

/-- The image of the ordered coordinate basis under the orthogonal map. -/
def rotatedBasis (R : V n ≃ₗᵢ[ℝ] V n) : OrthonormalBasis (Fin (2 * n)) ℝ (V n) :=
  (EuclideanSpace.basisFun (Fin (2 * n)) ℝ).map R

theorem rotatedBasis_apply (R : V n ≃ₗᵢ[ℝ] V n) (i : Fin (2 * n)) :
    rotatedBasis R i = R (EuclideanSpace.single i 1) := by
  rw [rotatedBasis, OrthonormalBasis.map_apply, EuclideanSpace.basisFun_apply]

/-- A contraction over the Majorana generators. -/
def gradeSum (A : SpinMat n) : SpinMat n := ∑ i, majorana n i * A * majorana n i

/-- Completeness of an orthonormal basis, transferred to the Clifford map. -/
theorem sum_smul_gamma_basis (b : OrthonormalBasis (Fin (2 * n)) ℝ (V n))
    (j : Fin (2 * n)) :
    ∑ i, (b i j) • gamma (b i) = majorana n j := by
  have he (v : V n) : inner ℝ v (EuclideanSpace.single j 1) = v j := by
    rw [real_inner_comm, EuclideanSpace.inner_single_left]
    simp
  have h := congrArg (gammaLin n) (b.sum_repr' (EuclideanSpace.single j 1))
  simpa only [map_sum, map_smul, he, gammaLin_apply, gamma_single] using h

/-- This contraction is independent of the orthonormal coordinates. -/
theorem gradeSum_basis (A : SpinMat n) (b : OrthonormalBasis (Fin (2 * n)) ℝ (V n)) :
    ∑ i, gamma (b i) * A * gamma (b i) = gradeSum A := by
  calc
    _ = ∑ i, ∑ j, (majorana n j * A) * ((b i j) • gamma (b i)) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      conv_lhs => lhs; lhs; rw [gamma_eq_sum_real]
      rw [Finset.sum_mul, Finset.sum_mul]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [smul_mul_assoc, smul_mul_assoc, mul_smul_comm]
    _ = gradeSum A := by
      rw [Finset.sum_comm]
      simp only [← Finset.mul_sum, sum_smul_gamma_basis, gradeSum]

variable {R : V n ≃ₗᵢ[ℝ] V n} {U : SpinMat n}

theorem IsPinLift.majorana_intertwine (h : IsPinLift R U) (i : Fin (2 * n)) :
    U * majorana n i = gamma (rotatedBasis R i) * U := by
  rw [rotatedBasis_apply, ← gamma_single i, h.intertwine]

theorem IsPinLift.majorana_intertwine_adjoint (h : IsPinLift R U) (i : Fin (2 * n)) :
    majorana n i * Uᴴ = Uᴴ * gamma (rotatedBasis R i) := by
  have he := congrArg Matrix.conjTranspose (h.majorana_intertwine i)
  rwa [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul,
    (majorana_hermitian _).eq, (gamma_hermitian _).eq] at he

theorem IsPinLift.gradeSum_conjugate (h : IsPinLift R U) (A : SpinMat n) :
    gradeSum (U * A * Uᴴ) = U * gradeSum A * Uᴴ := by
  rw [← gradeSum_basis _ (rotatedBasis R), gradeSum, Finset.mul_sum, Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← mul_assoc _ _ Uᴴ, ← mul_assoc _ U A, ← h.majorana_intertwine,
    mul_assoc _ Uᴴ, ← h.majorana_intertwine_adjoint]
  simp only [mul_assoc]

/-- The grade eigenvalue in an even-dimensional Clifford algebra. -/
def gradeEigen (n k : ℕ) : ℂ := (-1 : ℂ)^k * (2 * ((n : ℂ) - (k : ℂ)))

theorem gradeSum_word (s : Finset (Fin (2 * n))) :
    gradeSum (word s) = gradeEigen n s.card • word s := by
  have hsum : ∑ i : Fin (2 * n), ((1 : ℂ) - (if i ∈ s then 2 else 0)) =
      2 * ((n : ℂ) - s.card) := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_filter]
    simp [Finset.sum_const, nsmul_eq_mul, mul_sub, mul_comm]
  rw [gradeSum, gradeEigen, ← hsum, Finset.mul_sum, Finset.sum_smul]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [word, mul_wordOf_generator (majorana n) (@majorana_anticommute n)]
  have ht : (1 : ℂ) - 2 = -1 := by norm_num
  rcases Nat.even_or_odd s.card with he | ho
  · by_cases hi : i ∈ s <;>
      simp [hi, he, he.neg_one_pow, ht, mul_assoc]
  · have hne : ¬ Even s.card := by
      rw [Nat.even_iff]
      have hp := Nat.odd_iff.mp ho
      omega
    by_cases hi : i ∈ s <;>
      simp [hi, hne, ho.neg_one_pow, ht, mul_assoc]

/-- No degree other than four has the quartic eigenvalue. In odd degree
equality would force `k + 4 = 2n`. -/
theorem gradeEigen_eq_four {k : ℕ} (h : gradeEigen n k = gradeEigen n 4) : k = 4 := by
  unfold gradeEigen at h
  have heven : Even (4 : ℕ) := by decide
  rw [heven.neg_one_pow, one_mul] at h
  rcases Nat.even_or_odd k with he | ho
  · rw [he.neg_one_pow, one_mul, mul_right_inj' (two_ne_zero : (2 : ℂ) ≠ 0),
      sub_right_inj] at h
    exact_mod_cast h
  · rw [ho.neg_one_pow, neg_one_mul, ← mul_neg, neg_sub,
      mul_right_inj' (two_ne_zero : (2 : ℂ) ≠ 0), sub_eq_sub_iff_add_eq_add] at h
    have hk : k + 4 = n + n := by exact_mod_cast h
    have hp := Nat.odd_iff.mp ho
    omega

theorem gradeSum_quartet (a : Quartet n) :
    gradeSum (quartetProduct a) = gradeEigen n 4 • quartetProduct a := by
  rw [← word_quarticSupport, gradeSum_word, quarticSupport_card]

theorem gradeSum_trace (A B : SpinMat n) :
    ((gradeSum A)ᴴ * B).trace = (Aᴴ * gradeSum B).trace := by
  simp only [gradeSum, Matrix.conjTranspose_sum, Matrix.conjTranspose_mul,
    (majorana_hermitian _).eq, Matrix.sum_mul, Matrix.mul_sum, Matrix.trace_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← mul_assoc Aᴴ (majorana n i * B), Matrix.trace_mul_cycle Aᴴ]
  simp only [mul_assoc]

/-- Traces against other degrees vanish on the quartic eigenspace. -/
theorem trace_word_eq_zero_of_grade {A : SpinMat n}
    (hA : gradeSum A = gradeEigen n 4 • A)
    {s : Finset (Fin (2 * n))} (hs : s.card ≠ 4) :
    ((word s)ᴴ * A).trace = 0 := by
  have he := gradeSum_trace (word s) A
  have hstar : star (gradeEigen n s.card) = gradeEigen n s.card := by
    simp [gradeEigen]
  rw [gradeSum_word, Matrix.conjTranspose_smul, hstar, Matrix.smul_mul, Matrix.trace_smul,
    hA, Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul, smul_eq_mul] at he
  by_contra hne
  exact hs (gradeEigen_eq_four (mul_right_cancel₀ hne he))

/-- On the quartic eigenspace the complete expansion uses exactly the
increasing quartets, each with weight one. -/
theorem quartet_expansion_of_grade {A : SpinMat n}
    (hA : gradeSum A = gradeEigen n 4 • A) :
    (2 : ℂ)^n • A = ∑ a : Quartet n, (quartetProduct a * A).trace • quartetProduct a := by
  classical
  rw [word_expansion]
  symm
  refine Fintype.sum_of_injective quarticSupport quarticSupport_injective _ _ ?_ ?_
  · intro s hs
    have hn : s.card ≠ 4 := fun eq => hs (exists_quarticSupport s eq)
    rw [trace_word_eq_zero_of_grade hA hn, zero_smul]
  · intro a
    rw [word_quarticSupport, (quartetProduct_hermitian a).eq]

theorem IsPinLift.quartet_expansion (h : IsPinLift R U) (b : Quartet n) :
    (2 : ℂ)^n • (U * quartetProduct b * Uᴴ) =
      ∑ a : Quartet n, (quartetProduct a * (U * quartetProduct b * Uᴴ)).trace •
        quartetProduct a := by
  apply quartet_expansion_of_grade
  rw [h.gradeSum_conjugate, gradeSum_quartet, Matrix.mul_smul, Matrix.smul_mul]

end SYK
