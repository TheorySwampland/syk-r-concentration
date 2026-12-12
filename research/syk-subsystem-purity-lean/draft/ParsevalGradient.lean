module

public import SYK.ParsevalInsertion
public import SYK.ParsevalRotation

/-!
# Reading X from the ambient derivative

Summation over the supports active at `i` is equivalent to summation
over all odd suffixes not containing `i`. The unused suffixes contribute
zero by the conventions on ordered coefficients.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix RealInnerProductSpace ComplexOrder

namespace SYK.Tilt

variable {m n : ℕ}

theorem colH_inner (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) :
    ⟪colH ρ v i,v j⟫ = contractionX ρ (gamma ∘ v) i j := by
  let f := fun k => frontCoeff ρ (gamma ∘ v) i k * frontCoeff ρ (gamma ∘ v) j k
  let t := Finset.univ.filter fun k : Finset (Fin (2*m)) => i ∉ k ∧ ¬ Even k.card
  have hf : (∑ k ∈ t, f k) = ∑ k, f k := by
    unfold t
    refine Finset.sum_filter_of_ne fun k _ hk => ?_
    constructor
    · intro hi
      exact hk (by simp [f, frontCoeff, orderedCoeff, hi])
    · intro he
      exact hk (by simp [f, frontCoeff, orderedCoeff, he, Nat.even_add_one])
  change ⟪colH ρ v i,v j⟫ = ∑ k, f k
  rw [colH, sum_inner, ← hf]
  refine Finset.sum_bij (fun s _ => s.val.erase i) ?_ ?_ ?_ ?_
  · intro s _
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, Finset.notMem_erase _ _,
      Nat.even_add_one.mp ?_⟩
    rw [Finset.card_erase_add_one s.property.1]
    exact s.property.2
  · intro s _ u _ hsu
    apply Subtype.ext
    exact (Finset.insert_erase s.property.1).symm.trans
      ((congrArg (insert i) hsu).trans (Finset.insert_erase u.property.1))
  · intro k hk
    obtain ⟨hi, ho⟩ := (Finset.mem_filter.mp hk).2
    have he : Even (insert i k).card := by
      rw [Finset.card_insert_of_notMem hi, Nat.even_add_one]
      exact ho
    refine ⟨⟨insert i k, Finset.mem_insert_self _ _, he⟩, Finset.mem_univ _, ?_⟩
    exact Finset.erase_insert hi
  · intro s _
    rw [real_inner_smul_left]
    exact colRep_inner_product ρ hv i j s.val s.property.1 s.property.2

/-- Both directions of (3). The first index denotes the testing column. -/
theorem colH_inner_flip (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) :
    ⟪v j,colH ρ v i⟫ = contractionX ρ (gamma ∘ v) j i := by
  rw [real_inner_comm, colH_inner ρ hv, contractionX_symmetric]

theorem contractionX_diag (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i : Fin (2*m)) :
    contractionX ρ (gamma ∘ v) i i = colVar ρ v i := by
  rw [← colH_inner ρ hv, colH_inner_self]

/-- The term subtracted from the ambient gradient contains all the other columns. -/
theorem colGr_eq (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i : Fin (2*m)) :
    colGr ρ v i = colH ρ v i - ∑ j ∈ Finset.univ.erase i,
      contractionX ρ (gamma ∘ v) j i • v j := by
  simp only [colGr, removeOthers, colH_inner_flip ρ hv]

theorem colMass_rotateColumns (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : SpinMat n) (hA : A.PosSemidef)
    (O : V m ≃ₗᵢ[ℝ] V m) : colMass A (rotateColumns v O) = colMass A v := by
  rw [colMass_eq A _ (rotateColumns_orthonormal hv O), colMass_eq A _ hv]
  exact sum_frameCoeff_sq_rotateColumns h hv A hA O

theorem colVar_rotateColumns (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : SpinMat n) (hA : A.PosSemidef)
    (O : V m ≃ₗᵢ[ℝ] V m) (i : Fin (2*m)) :
    colVar A (rotateColumns v O) i =
      ((columnMatrix O)ᵀ * contractionX A (gamma ∘ v) * columnMatrix O) i i := by
  rw [← contractionX_diag A (rotateColumns_orthonormal hv O), contractionX_rotateColumns h hv A hA]

end SYK.Tilt
