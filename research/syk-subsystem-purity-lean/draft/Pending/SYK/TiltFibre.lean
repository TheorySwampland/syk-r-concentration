module

public import SYK.TiltColumn
public import SYK.TiltTransport
public import SYK.ParsevalForm
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
# One-column fibres of the actual Majorana purity

Use the source-side orthogonal complement, which is independent of the
sample. All maps on this space are transported by the already sampled
isometry. Consequently a single complement suffices for Fubini even
though the coefficient rows and their rank depend on the sampled frame.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK Submodule
open scoped ComplexOrder RealInnerProductSpace

namespace SYK.Tilt

variable {m n : ℕ} (X : Fin (2*m) → V n) (i : Fin (2*m))

abbrev frozen : Submodule ℝ (V n) := columnSpan X (Finset.univ.erase i)

def fresh (hX : Orthonormal ℝ X) : (frozen X i)ᗮ :=
  ⟨X i, columnSpan_orthogonal hX (Finset.notMem_erase i Finset.univ)⟩

lemma fresh_norm (hX : Orthonormal ℝ X) : ‖fresh X i hX‖ = 1 := hX.1 i

lemma frozen_dim (hX : Orthonormal ℝ X) :
    (Module.finrank ℝ (frozen X i)ᗮ : ℝ) = 2*n - 2*m + 1 := by
  have hd : Module.finrank ℝ (V n) = 2*n :=
    (finrank_euclideanSpace (𝕜 := ℝ) (ι := Fin (2*n))).trans (Fintype.card_fin _)
  have h := columnSpan_dim hX (Finset.mem_univ i)
  simp only [hd, Finset.card_univ, Fintype.card_fin, Nat.cast_mul, Nat.cast_ofNat] at h
  exact h

lemma frozen_projection (hX : Orthonormal ℝ X) (w : V n) :
    (frozen X i).starProjection w = ∑ j ∈ Finset.univ.erase i, ⟪X j,w⟫ • X j := by
  let a : Fin (2*m) → ℝ := fun j => ⟪X j,w⟫
  let p := ∑ j ∈ Finset.univ.erase i, a j • X j
  have hm : p ∈ frozen X i := (frozen X i).sum_mem fun j hj =>
    (frozen X i).smul_mem _ (columnSpan_mem X hj)
  have he : frozen X i ≤ (ℝ ∙ (w-p))ᗮ := by
    refine Submodule.span_le.mpr ?_
    rintro _ ⟨j,rfl⟩
    rw [Submodule.mem_orthogonal_singleton_iff_inner_left, inner_sub_right]
    exact sub_eq_zero.mpr (hX.inner_right_sum a j.property).symm
  exact Submodule.eq_starProjection_of_mem_of_inner_eq_zero hm
    (fun y hy => Submodule.mem_orthogonal_singleton_iff_inner_right.mp (he hy))

variable (R : V n ≃ₗᵢ[ℝ] V n)

/-- The actual column frame after inserting a candidate fresh vector. -/
def insertColumn (x : (frozen X i)ᗮ) : Fin (2*m) → V n :=
  Function.update (R ∘ X) i (R x)

lemma insertColumn_orthonormal (hX : Orthonormal ℝ X) {x : (frozen X i)ᗮ} (hx : ‖x‖ = 1) :
    Orthonormal ℝ (insertColumn X i R x) := by
  let e : Fin (2*m) → (Finset.univ : Finset (Fin (2*m))) :=
    fun j => ⟨j, Finset.mem_univ j⟩
  have he : Function.Injective e := fun _ _ h => congrArg Subtype.val h
  have hv := column_update_orthonormal (i := i) (s := Finset.univ) hX x.property hx
  rw [insertColumn, ← Function.comp_update]
  exact (hv.comp e he).comp_linearIsometryEquiv R

lemma splice_insertColumn (hX : Orthonormal ℝ X) (g : (frozen X i)ᗮ ≃ₗᵢ[ℝ] (frozen X i)ᗮ) :
    (fun j => R (splice (fresh X i hX) g (X j))) =
      insertColumn X i R (g.symm (fresh X i hX)) := by
  funext j
  by_cases hj : j = i
  · subst j
    rw [insertColumn, Function.update_self]
    exact congrArg R (splice_apply (fresh X i hX) g)
  · rw [insertColumn, Function.update_of_ne hj, Function.comp_apply]
    exact congrArg R (splice_mem (fresh X i hX) g (X j)
      (columnSpan_mem X (Finset.mem_erase.mpr ⟨hj, Finset.mem_univ _⟩)))

/-- Pull a vector back to the fixed coordinate complement. -/
def pull (w : V n) : (frozen X i)ᗮ :=
  (frozen X i)ᗮ.orthogonalProjectionOnto (R.symm w)

lemma pull_inner (w : V n) (x : (frozen X i)ᗮ) :
    ⟪pull X i R w,x⟫ = ⟪w,R x⟫ := by
  rw [pull, Submodule.inner_orthogonalProjectionOnto_eq_of_mem_right,
      LinearIsometryEquiv.inner_map_eq_flip, LinearIsometryEquiv.symm_symm]

lemma removeOthers_pull (hX : Orthonormal ℝ X) (x : (frozen X i)ᗮ) (w : V n) :
    removeOthers (insertColumn X i R x) i w = R (pull X i R w) := by
  change _ = R ((frozen X i)ᗮ.starProjection (R.symm w))
  rw [Submodule.starProjection_orthogonal_val, frozen_projection X i hX,
    map_sub, R.apply_symm_apply, map_sum, removeOthers]
  apply congrArg (w - ·)
  refine Finset.sum_congr rfl fun j hj => ?_
  rw [insertColumn, Function.update_of_ne (Finset.mem_erase.mp hj).1,
    Function.comp_apply, R.inner_map_eq_flip, map_smul]

variable (ρ : SpinMat n)

/-- The projected coefficient rows from (3). -/
def row (s : Active i) : (frozen X i)ᗮ :=
  pull X i R (colRep ρ (R ∘ X) i s.val)

lemma row_inner (s : Active i) (x : (frozen X i)ᗮ) :
    ⟪row X i R ρ s,x⟫ = colCoeff ρ (insertColumn X i R x) s.val := by
  rw [row, pull_inner, colRep_inner ρ (R ∘ X) i s.property.1, insertColumn]

lemma rowNorm_eq (x : (frozen X i)ᗮ) :
    ∑ s : Active i, ⟪row X i R ρ s,x⟫ ^ 2 =
      colVar ρ (insertColumn X i R x) i := by
  unfold colVar
  simp_rw [row_inner]

lemma rowSum_eq (hX : Orthonormal ℝ X) (x : (frozen X i)ᗮ) :
    R ((∑ s : Active i, ⟪row X i R ρ s,x⟫ • row X i R ρ s : (frozen X i)ᗮ) : V n) =
      colGr ρ (insertColumn X i R x) i := by
  rw [colGr, removeOthers_pull X i R hX]
  apply congrArg R
  apply congrArg (fun z : (frozen X i)ᗮ => (z : V n))
  unfold colH pull
  rw [map_sum, map_sum]
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [map_smul, map_smul, row_inner, insertColumn, colRep_update] <;> rfl

/-- The entire family of identities used for a fixed original frame.
The subspace `P` is kept as a witness, with an explicit cardinality bound. -/
theorem column_fibre (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X)
    (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    ∃ (A : ℝ) (Q : Form (frozen X i)ᗮ) (P : Submodule ℝ (frozen X i)ᗮ),
      0 < A ∧ (∀ x, Q.M x ∈ P) ∧ Module.finrank ℝ P ≤ 2 ^ (2*m - 2) ∧
      (∀ x, colMass ρ (insertColumn X i R x) = A * (1 + Q.q x)) ∧
      (∀ x, colVar ρ (insertColumn X i R x) i = A * Q.q x) ∧
      (∀ x, colGr ρ (insertColumn X i R x) i = A • R (Q.M x)) ∧
      (∀ k x, colPred ρ (insertColumn X i R x) k i = R (Q.predictor k x)) := by
  let A := colFixed ρ (R ∘ X) i
  have hA : 0 < A := zero_lt_one.trans_le
    (colFixed_one_le ρ (R ∘ X) i (hX.comp_linearIsometryEquiv R) htr)
  have hf (x : (frozen X i)ᗮ) : colFixed ρ (insertColumn X i R x) i = A :=
    colFixed_update ρ (R ∘ X) i (R x)
  have hrows (x : (frozen X i)ᗮ) (hx : ‖x‖ = 1) :
      ∑ s : Active i, ⟪row X i R ρ s,x⟫ ^ 2 ≤ A := by
    rw [rowNorm_eq]
    exact (colVar_le_fixed ρ _ i hmn (insertColumn_orthonormal X i R hX hx) hρ).trans_eq (hf x)
  obtain ⟨Q,hM,hq,P,hP,hcard⟩ := exists_gramForm (row X i R ρ) A hA hrows
  have hvar (x : (frozen X i)ᗮ) : colVar ρ (insertColumn X i R x) i = A * Q.q x :=
    (rowNorm_eq X i R ρ x).symm.trans (hq x).symm
  have hmss (x : (frozen X i)ᗮ) : colMass ρ (insertColumn X i R x) = A * (1+Q.q x) := by
    rw [colMass_split ρ _ i, hvar x, hf x]
    ring
  have hgrad (x : (frozen X i)ᗮ) :
      colGr ρ (insertColumn X i R x) i = A • R (Q.M x) := by
    rw [← rowSum_eq X i R ρ hX, ← hM x, Submodule.coe_smul_of_tower, map_smul]
  refine ⟨A,Q,P,hA,hP,hcard.trans_eq (cardContainingEven hm i),hmss,hvar,hgrad,?_⟩
  intro k x
  rw [colPred, hmss x, hvar x, hgrad x, Form.predictor,
    Submodule.coe_smul_of_tower, map_smul, smul_smul]
  apply congrArg (· • R (Q.M x))
  rw [show A * (1 + Q.q x) + k * (A * Q.q x) = A * Q.beta k x by unfold Form.beta; ring,
    div_mul_eq_mul_div₀, mul_comm k A, mul_div_mul_left _ _ hA.ne']

end SYK.Tilt
