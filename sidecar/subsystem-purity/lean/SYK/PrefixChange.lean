module

public import SYK.ParsevalFrame

/-!
# Right changes of the local orthonormal frame

A real orthogonal change of the columns is implemented inside the local
spin algebra. This gives a pointwise conjugacy statement for the canonical
local density matrix, without any choice entering the definition of the
density matrix or the Haar law.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix ComplexOrder Kronecker

namespace SYK

variable {m n : ℕ}

/-- Right action on a tuple of frame columns, in Euclidean coordinates. -/
def rotateColumns (v : Fin (2 * m) → V n) (O : V m ≃ₗᵢ[ℝ] V m) (i : Fin (2 * m)) : V n :=
  ∑ j, O (EuclideanSpace.single i 1) j • v j

theorem rotateColumns_orthonormal {v : Fin (2 * m) → V n} (hv : Orthonormal ℝ v)
    (O : V m ≃ₗᵢ[ℝ] V m) : Orthonormal ℝ (rotateColumns v O) := by
  rw [orthonormal_iff_ite]
  intro i j
  unfold rotateColumns
  rw [hv.inner_sum]
  have he := O.inner_map_map (EuclideanSpace.single i 1) (EuclideanSpace.single j 1)
  rw [PiLp.inner_apply] at he
  simpa [Real.inner_apply, EuclideanSpace.inner_single_left, PiLp.single_apply, eq_comm, mul_comm] using he

/-- A local operator and its embedding into the full spin chain. -/
def ActsOnPrefix (h : m ≤ n) (X : Matrix (Spin m) (Spin m) ℂ)
    (Y : Matrix (Spin n) (Spin n) ℂ) : Prop :=
  Y.submatrix (joinSpin h) (joinSpin h) = X ⊗ₖ (1 : Matrix (Spin (n - m)) (Spin (n - m)) ℂ)

namespace ActsOnPrefix

variable {h : m ≤ n} {X X' : Matrix (Spin m) (Spin m) ℂ}
    {Y Y' : Matrix (Spin n) (Spin n) ℂ}

theorem mul (hxy : ActsOnPrefix h X Y) (hxy' : ActsOnPrefix h X' Y') :
    ActsOnPrefix h (X * X') (Y * Y') := by
  unfold ActsOnPrefix at *
  rw [← submatrix_mul_equiv _ _ _ (joinSpin h), hxy, hxy', ← mul_kronecker_mul, one_mul]

theorem wordOf {ι : Type*} [LinearOrder ι] {β : ι → Matrix (Spin m) (Spin m) ℂ}
    {γ : ι → Matrix (Spin n) (Spin n) ℂ}
    (hc : ∀ i, ActsOnPrefix h (β i) (γ i)) (s : Finset ι) :
    ActsOnPrefix h (SYK.wordOf β s) (SYK.wordOf γ s) := by
  have aux (l : List ι) : ActsOnPrefix h (l.map β).prod (l.map γ).prod := by
    induction l with
    | nil => simp only [ActsOnPrefix, List.map_nil, List.prod_nil, submatrix_one_equiv,
        one_kronecker_one]
    | cons i l ih =>
      simp only [List.map_cons, List.prod_cons]
      exact (hc i).mul ih
  exact aux (s.sort (· ≤ ·))

theorem trace (hxy : ActsOnPrefix h X Y) (A : Matrix (Spin n) (Spin n) ℂ) :
    (reduceSpin m n h A * X).trace = (A * Y).trace := by
  have he := trace_tensor_prefix (A.submatrix (joinSpin h) (joinSpin h)) X
  unfold ActsOnPrefix at hxy
  rw [← hxy, Matrix.submatrix_mul_equiv] at he
  refine he.symm.trans ?_
  exact (joinSpin h).sum_comp (fun w => (A * Y) w w)

theorem weighted (h : m ≤ n) (r : V m) :
    ActsOnPrefix h (gamma r) (∑ i, r i • prefixMajorana h i) := by
  unfold ActsOnPrefix
  rw [gamma_eq_sum_real]
  apply Matrix.ext
  rintro ⟨x, z⟩ ⟨y, w⟩
  rw [submatrix_apply, kronecker_apply, Matrix.sum_apply, Matrix.sum_apply, Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  let Row := Spin m × Spin (n-m)
  have he := congrArg (fun B : Matrix Row Row ℂ => B (x, z) (y, w)) (majorana_joinSpin h i)
  simp only [submatrix_apply, kronecker_apply] at he
  rw [Matrix.smul_apply, Matrix.smul_apply, prefixMajorana, he, smul_mul_assoc]

end ActsOnPrefix

/-- Pairing the original local density with the rotated local generators gives
the physical word trace in the rotated ambient frame, at every degree. -/
theorem trace_rotateColumns (h : m ≤ n) {v : Fin (2 * m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    (O : V m ≃ₗᵢ[ℝ] V m) (s : Finset (Fin (2 * m))) :
    (frameReduction A (gamma ∘ v) *
      wordOf (fun i => gamma (O (EuclideanSpace.single i 1))) s).trace =
        if Even s.card then (A * wordOf (gamma ∘ rotateColumns v O) s).trace else 0 := by
  obtain ⟨T, U, hU, ht⟩ := exists_frame_realization h hv
  let r := fun i => O (EuclideanSpace.single i 1)
  let Y := fun i => ∑ j, r i j • prefixMajorana h j
  have ha : ∀ i, ActsOnPrefix h (gamma (r i)) (Y i) := fun i => ActsOnPrefix.weighted h (r i)
  have hb (j : Fin (2 * m)) : U * prefixMajorana h j = gamma (v j) * U := by
    rw [hU.prefix_intertwine, ht, Function.comp_apply]
  have hc (i : Fin (2 * m)) : U * Y i = (gamma ∘ rotateColumns v O) i * U := by
    change U * (∑ j, r i j • prefixMajorana h j) = gammaLin n (∑ j, r i j • v j) * U
    rw [map_sum]
    simp_rw [map_smul]
    simp only [Matrix.mul_sum, Matrix.mul_smul, hb, gammaLin_apply, Matrix.sum_mul, Matrix.smul_mul]
  rw [← ht, hU.frameReduction_rotatedPrefix h A hA]
  refine ((ActsOnPrefix.wordOf ha s).trace _).trans ?_
  have hu : U * Uᴴ = 1 := Unitary.mul_star_self_of_mem hU.unitary
  rw [← trace_wordOf_intertwine _ U _ _ hu hc]
  exact trace_parityAverage_wordOf A _ (fun _ => parity_gamma _) s

/-- Local unitary covariance under a possibly orientation-reversing change
of columns. -/
theorem frameReduction_rotateColumns (h : m ≤ n) {v : Fin (2 * m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    {O : V m ≃ₗᵢ[ℝ] V m} {W : Matrix (Spin m) (Spin m) ℂ} (hW : IsPinLift O W) :
    frameReduction A (gamma ∘ rotateColumns v O) = Wᴴ * frameReduction A (gamma ∘ v) * W := by
  have hh := (frameReduction_state h hv A hA).1
  apply frameReduction_eq_of_trace A _ _ (hh.conjTranspose_mul_mul_same W).isHermitian
  intro s
  have hw : W * Wᴴ = 1 := Unitary.mul_star_self_of_mem hW.unitary
  have he (i : Fin (2 * m)) : W * majorana m i = gamma (O (EuclideanSpace.single i 1)) * W := by
    simpa only [gamma_single] using hW.intertwine (EuclideanSpace.single i 1)
  unfold word
  rw [← trace_wordOf_intertwine _ W _ _ hw he]
  exact trace_rotateColumns h hv A hA O s

/-- The scalar covariance law in (8). The proof treats all local
orthogonal transformations, including determinant `-1`. -/
theorem sum_frameCoeff_sq_rotateColumns (h : m ≤ n) {v : Fin (2 * m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    (O : V m ≃ₗᵢ[ℝ] V m) :
    (∑ s : Finset (Fin (2 * m)), frameCoeff A (gamma ∘ rotateColumns v O) s ^ 2) =
      ∑ s : Finset (Fin (2 * m)), frameCoeff A (gamma ∘ v) s ^ 2 := by
  obtain ⟨W, hW⟩ := exists_pin_lift O
  rw [← frameReduction_parseval h (rotateColumns_orthonormal hv O) A hA,
    ← frameReduction_parseval h hv A hA, frameReduction_rotateColumns h hv A hA hW]
  have hu : W * Wᴴ = 1 := Unitary.mul_star_self_of_mem hW.unitary
  have hc (B : Matrix (Spin m) (Spin m) ℂ) : W * (Wᴴ * B) = B := by
    rw [← Matrix.mul_assoc, hu, Matrix.one_mul]
  have ht (B : Matrix (Spin m) (Spin m) ℂ) :
      (Wᴴ * B * W * (Wᴴ * B * W)).trace = (B * B).trace := by
    calc
      _ = (Wᴴ * (B * B) * W).trace := by simp only [Matrix.mul_assoc, hc]
      _ = _ := by rw [trace_mul_cycle, hu, Matrix.one_mul]
  rw [ht]

end SYK
