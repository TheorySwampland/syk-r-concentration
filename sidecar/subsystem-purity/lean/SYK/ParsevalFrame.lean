module

public import SYK.ParsevalLift
public import SYK.SpinLift

/-!
# Physical interpretation on an arbitrary real orthonormal frame

No restriction on the parity of the input state is imposed. The frame does
not depend on a choice of extension or a choice of implementer. The proof
uses a pointwise extension to an orthogonal basis only to identify the
already-defined matrix with a reduced density matrix.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open Matrix
open scoped Matrix ComplexOrder

namespace SYK

variable {m n : ℕ}

/-- The first `2*m` columns of an orthogonal transformation, as Majoranas. -/
def rotatedPrefix (h : m ≤ n) (R : V n ≃ₗᵢ[ℝ] V n) (i : Fin (2 * m)) :
    Matrix (Spin n) (Spin n) ℂ :=
  gamma (R (EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 h)) 1))

theorem exists_rotation_of_frame (h : m ≤ n) {v : Fin (2 * m) → V n}
    (hv : Orthonormal ℝ v) :
    ∃ R : V n ≃ₗᵢ[ℝ] V n, ∀ i : Fin (2 * m),
      R (EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 h)) 1) = v i := by
  let s : Set (Fin (2 * n)) := {j | j.val < 2 * m}
  let f : Fin (2 * n) → V n := fun j => if hj : j.val < 2 * m then v ⟨j.val, hj⟩ else 0
  let e : s → Fin (2 * m) := fun j => ⟨j.val.val, j.property⟩
  have he : Function.Injective e := by
    intro i j hij
    exact Subtype.ext (Fin.ext (congrArg (fun a : Fin (2*m) => a.val) hij))
  have hfe : s.domRestrict f = v ∘ e := by
    funext j
    change f j.val = v (e j)
    exact dite_eq_left j.property
  have hf : Orthonormal ℝ (s.domRestrict f) := by rw [hfe]; exact hv.comp e he
  obtain ⟨b, hb⟩ := hf.exists_orthonormalBasis_extension_of_card_eq
    (v := f) (s := s) (finrank_euclideanSpace (𝕜 := ℝ) (ι := Fin (2 * n)))
  refine ⟨b.repr.symm, fun i => ?_⟩
  rw [b.repr_symm_single, hb _ (show i.castLE (Nat.mul_le_mul_left 2 h) ∈ s from i.isLt)]
  exact dite_eq_left i.isLt

variable {R : V n ≃ₗᵢ[ℝ] V n} {U : Matrix (Spin n) (Spin n) ℂ}

theorem IsPinLift.prefix_intertwine (hU : IsPinLift R U) (h : m ≤ n) (i : Fin (2 * m)) :
    U * prefixMajorana h i = rotatedPrefix h R i * U := by
  simpa only [gamma_single, prefixMajorana, rotatedPrefix] using
    hU.intertwine (EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 h)) 1)

theorem IsPinLift.frameCoeff_rotatedPrefix (hU : IsPinLift R U) (h : m ≤ n)
    (A : Matrix (Spin n) (Spin n) ℂ) (s : Finset (Fin (2 * m))) :
    frameCoeff A (rotatedPrefix h R) s = frameCoeff (Uᴴ * A * U) (prefixMajorana h) s :=
  frameCoeff_intertwine A U _ _ (Unitary.mul_star_self_of_mem hU.unitary)
    (hU.prefix_intertwine h) s

/-- Physical realization with the parity average taken before rotating the spin state. -/
theorem IsPinLift.frameReduction_rotatedPrefix (hU : IsPinLift R U) (h : m ≤ n)
    (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef) :
    frameReduction A (rotatedPrefix h R) = reduceSpin m n h (Uᴴ * parityAverage A * U) :=
  frameReduction_eq_reduceSpin h A U _ hA (Unitary.mul_star_self_of_mem hU.unitary)
    (hU.prefix_intertwine h) (fun _ => parity_gamma _)

theorem IsPinLift.frameReduction_eq_averagedReduction (hU : IsPinLift R U) (h : m ≤ n)
    (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef) :
    frameReduction A (rotatedPrefix h R) = averagedReduction h (Uᴴ * A * U) :=
  frameReduction_of_intertwine h A U _ hA (Unitary.mul_star_self_of_mem hU.unitary)
    (hU.prefix_intertwine h)

/-- On a positive-parity pure input, the lifted rank-one projector reduces
by exactly the Atlas marginal. The input vector need not be normalized. -/
theorem IsPinLift.frameReduction_pure (hU : IsPinLift R U) (h : m ≤ n)
    (ψ : Spin n → ℂ) (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) :
    frameReduction (vecMulVec ψ (star ψ)) (rotatedPrefix h R) =
      marginal m n h (Uᴴ *ᵥ ψ) := by
  rw [hU.frameReduction_rotatedPrefix h _ (posSemidef_vecMulVec_self_star ψ),
    parityAverage_vecMulVec ψ hp, marginal_eq_reduceSpin, mul_vecMulVec, vecMulVec_mul,
    star_mulVec, conjTranspose_conjTranspose]

/-- Every relation concerning a uniquely extracted subchain state can be
proved in one adapted basis and transported to the prescribed frame. -/
theorem exists_frame_realization (h : m ≤ n) {v : Fin (2 * m) → V n}
    (hv : Orthonormal ℝ v) :
    ∃ (R : V n ≃ₗᵢ[ℝ] V n) (U : Matrix (Spin n) (Spin n) ℂ),
      IsPinLift R U ∧ rotatedPrefix h R = gamma ∘ v := by
  obtain ⟨T, hT⟩ := exists_rotation_of_frame h hv
  obtain ⟨W, hW⟩ := exists_pin_lift T
  refine ⟨T, W, hW, ?_⟩
  funext i
  rw [rotatedPrefix, hT, Function.comp_apply]

/-- The canonical expression is an actual local state on any orthonormal
frame, not just on the coordinate frame. -/
theorem frameReduction_state (h : m ≤ n) {v : Fin (2 * m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef) :
    (frameReduction A (gamma ∘ v)).PosSemidef ∧
    (frameReduction A (gamma ∘ v)).trace = A.trace := by
  obtain ⟨T, W, hW, ht⟩ := exists_frame_realization h hv
  rw [← ht, hW.frameReduction_eq_averagedReduction h A hA]
  refine ⟨posSemidef_averagedReduction h (hA.conjTranspose_mul_mul_same W), ?_⟩
  have hu : W * Wᴴ = 1 := Unitary.mul_star_self_of_mem hW.unitary
  rw [trace_averagedReduction, trace_mul_cycle, hu, one_mul]

/-- Local Parseval on any fixed orthonormal frame, in the normalization
`D = 2^m Tr(ρ²)`. -/
theorem frameReduction_parseval (h : m ≤ n) {v : Fin (2 * m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef) :
    (2 : ℝ) ^ m * (frameReduction A (gamma ∘ v) * frameReduction A (gamma ∘ v)).trace.re =
      ∑ s : Finset (Fin (2 * m)), frameCoeff A (gamma ∘ v) s ^ 2 := by
  obtain ⟨T, W, hW, ht⟩ := exists_frame_realization h hv
  rw [← ht, hW.frameReduction_eq_averagedReduction h A hA]
  simp_rw [hW.frameCoeff_rotatedPrefix h A]
  exact mixedLocalPurity_eq_sum_frameCoeff_sq h _ (hA.conjTranspose_mul_mul_same W)

/-- Column bound (5) on every orthonormal frame. This is uniform over
arbitrary positive density matrices, including mixed parity sectors. -/
theorem frame_column_le_half (h : m ≤ n) {v : Fin (2 * m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    (i : Fin (2 * m)) :
    2 * (∑ s : Finset (Fin (2 * m)) with i ∈ s, frameCoeff A (gamma ∘ v) s ^ 2) ≤
      ∑ s : Finset (Fin (2 * m)), frameCoeff A (gamma ∘ v) s ^ 2 := by
  obtain ⟨T, W, hW, ht⟩ := exists_frame_realization h hv
  rw [← ht]
  simp_rw [hW.frameCoeff_rotatedPrefix h A]
  have hp := hA.conjTranspose_mul_mul_same W
  rw [← mixedLocalPurity_eq_sum_frameCoeff_sq h _ hp]
  exact two_mul_column_le_mixedLocalPurity h _ hp i

end SYK
