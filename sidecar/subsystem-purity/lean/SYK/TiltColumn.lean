module

public import SYK.RotationForm
public import SYK.ParsevalFrame
public import SYK.SphereHaar
public import Mathlib.Analysis.Normed.Module.Multilinear.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
# The column gradients in the Atlas representation

The linear extension is alternating on the full real direction space.
Thus the Riesz vectors here are the ambient vectors in (3), not their
projections. The projection is applied to the sum only in `colGr`.
-/

@[expose] public section

noncomputable section
open ResearchAtlas.Foundation.SYK
open scoped ComplexOrder RealInnerProductSpace

namespace SYK.Tilt

variable {m n : ℕ}

/-- Supports in the part of the purity which depends on column `i`. -/
abbrev Active (i : Fin (2*m)) :=
  {s : Finset (Fin (2*m)) // i ∈ s ∧ Even s.card}

/-- The alternating extension to arbitrary real inputs, including repeats. -/
def colCoeff (ρ : SpinMat n) (v : Fin (2*m) → V n) (s : Finset (Fin (2*m))) : ℝ :=
  angularForm ρ s.card (v ∘ s.orderEmbOfFin rfl)

def colMass (ρ : SpinMat n) (v : Fin (2*m) → V n) : ℝ :=
  ∑ s : Finset (Fin (2*m)), colCoeff ρ v s ^ 2

def colVar (ρ : SpinMat n) (v : Fin (2*m) → V n) (i : Fin (2*m)) : ℝ :=
  ∑ s : Active i, colCoeff ρ v s.val ^ 2

def colFixed (ρ : SpinMat n) (v : Fin (2*m) → V n) (i : Fin (2*m)) : ℝ :=
  ∑ s : {s : Finset (Fin (2*m)) // ¬(i ∈ s ∧ Even s.card)}, colCoeff ρ v s.val ^ 2

/-- The Riesz vector of one coefficient. An explicit orthonormal basis
formula gives continuity without a measurable choice of functionals. -/
def colRep (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (i : Fin (2*m)) (s : Finset (Fin (2*m))) : V n :=
  let e := stdOrthonormalBasis ℝ (V n)
  if i ∈ s then
    ∑ j, colCoeff ρ (Function.update v i (e j)) s • e j
  else 0

/-- Half the ambient gradient. -/
def colH (ρ : SpinMat n) (v : Fin (2*m) → V n) (i : Fin (2*m)) : V n :=
  ∑ s : Active i, colCoeff ρ v s.val • colRep ρ v i s.val

/-- Subtract the components along all the other columns. -/
def removeOthers (v : Fin (2*m) → V n) (i : Fin (2*m)) (w : V n) : V n :=
  w - ∑ j ∈ Finset.univ.erase i, ⟪v j,w⟫ • v j

def colGr (ρ : SpinMat n) (v : Fin (2*m) → V n) (i : Fin (2*m)) : V n :=
  removeOthers v i (colH ρ v i)

/-- The vector `b_i` in (11), with `k = 2c`. -/
def colPred (ρ : SpinMat n) (v : Fin (2*m) → V n) (k : ℝ) (i : Fin (2*m)) : V n :=
  (k / (colMass ρ v + k * colVar ρ v i)) • colGr ρ v i

variable (ρ : SpinMat n) (v : Fin (2*m) → V n) (i : Fin (2*m))

theorem colCoeff_eq (hv : Orthonormal ℝ v) (s : Finset (Fin (2*m))) :
    colCoeff ρ v s = frameCoeff ρ (gamma ∘ v) s :=
  angularForm_eq_frameCoeff ρ hv s

theorem colMass_eq (hv : Orthonormal ℝ v) :
    colMass ρ v = ∑ s : Finset (Fin (2*m)), frameCoeff ρ (gamma ∘ v) s ^ 2 := by
  unfold colMass
  simp_rw [colCoeff_eq ρ v hv]

theorem colMass_split : colMass ρ v = colVar ρ v i + colFixed ρ v i :=
  (Fintype.sum_subtype_add_sum_subtype (fun s : Finset (Fin (2*m)) => i ∈ s ∧ Even s.card)
    (fun s => colCoeff ρ v s ^ 2)).symm

theorem colVar_eq (hv : Orthonormal ℝ v) :
    colVar ρ v i =
      ∑ s : Finset (Fin (2*m)) with i ∈ s, frameCoeff ρ (gamma ∘ v) s ^ 2 := by
  let p := fun s : Finset (Fin (2*m)) => i ∈ s ∧ Even s.card
  let f := fun s => frameCoeff ρ (gamma ∘ v) s ^ 2
  unfold colVar
  simp_rw [colCoeff_eq ρ v hv]
  have he := Finset.sum_subtype (p := p) (F := inferInstanceAs (Fintype (Active i))) (Finset.univ.filter p)
    (fun s => by simp) f
  refine he.symm.trans ?_
  refine Finset.sum_subset (fun s hs => Finset.mem_filter.mpr
    ⟨Finset.mem_univ _, (Finset.mem_filter.mp hs).2.1⟩) ?_
  intro s hs hn
  have ho : ¬Even s.card := fun hh => hn (Finset.mem_filter.mpr
    ⟨Finset.mem_univ _,(Finset.mem_filter.mp hs).2,hh⟩)
  simp [f, frameCoeff_of_not_even ρ (gamma ∘ v) ho]

theorem colFixed_one_le (hv : Orthonormal ℝ v) (ht : ρ.trace = 1) :
    1 ≤ colFixed ρ v i := by
  let t : {s : Finset (Fin (2*m)) // ¬(i ∈ s ∧ Even s.card)} := ⟨∅, by simp⟩
  have hh := Finset.single_le_sum (s := Finset.univ) (f := fun s :
    {s : Finset (Fin (2*m)) // ¬(i ∈ s ∧ Even s.card)} => colCoeff ρ v s.val ^ 2)
    (fun _ _ => sq_nonneg _) (Finset.mem_univ t)
  exact le_trans (by simp [t, colCoeff_eq ρ v hv, ht]) hh

theorem colVar_le_fixed (hm : m ≤ n) (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef) :
    colVar ρ v i ≤ colFixed ρ v i := by
  have h := frame_column_le_half hm hv ρ hρ i
  rw [← colMass_eq ρ v hv, colMass_split ρ v i, ← colVar_eq ρ v i hv] at h
  linarith

theorem colFixed_update (x : V n) :
    colFixed ρ (Function.update v i x) i = colFixed ρ v i := by
  refine Finset.sum_congr rfl ?_
  intro s _
  by_cases he : Even s.val.card
  · have hn : i ∉ s.val := fun hi => s.property ⟨hi,he⟩
    have hne : ∀ j, s.val.orderEmbOfFin rfl j ≠ i :=
      fun j hij => hn ((congrArg (fun a => a ∈ s.val) hij).mp (s.val.orderEmbOfFin_mem rfl j))
    simp only [colCoeff, Function.update_comp_eq_of_forall_ne v x hne]
  · simp only [colCoeff, angularForm_apply, ite_eq_right he]

theorem colRep_update (s : Finset (Fin (2*m))) (x : V n) :
    colRep ρ (Function.update v i x) i s = colRep ρ v i s := by
  simp [colRep]

theorem colCoeff_linear {s : Finset (Fin (2*m))} (hi : i ∈ s) :
    ∃ L : V n →ₗ[ℝ] ℝ, ∀ x : V n, colCoeff ρ (Function.update v i x) s = L x := by
  obtain ⟨j,hj⟩ : i ∈ Set.range (s.orderEmbOfFin rfl) := by
    rw [Finset.range_orderEmbOfFin]; exact hi
  refine ⟨(angularForm ρ s.card).toMultilinearMap.toLinearMap (v ∘ s.orderEmbOfFin rfl) j, ?_⟩
  intro x
  rw [colCoeff, ← hj, Function.update_comp_eq_of_injective v
    (s.orderEmbOfFin rfl).injective j x] <;> rfl

theorem colRep_inner {s : Finset (Fin (2*m))} (hi : i ∈ s) (x : V n) :
    ⟪colRep ρ v i s,x⟫ = colCoeff ρ (Function.update v i x) s := by
  obtain ⟨L,hL⟩ := colCoeff_linear ρ v i hi
  let e := stdOrthonormalBasis ℝ (V n)
  have hsum := congrArg L (e.sum_repr' x)
  rw [map_sum] at hsum
  simp only [map_smul, smul_eq_mul] at hsum
  simp only [colRep, ite_eq_left hi, sum_inner, real_inner_smul_left, hL]
  refine (Finset.sum_congr rfl (fun j _ => ?_)).trans hsum
  exact mul_comm _ _

@[simp] theorem colRep_inner_self {s : Finset (Fin (2*m))} (hi : i ∈ s) :
    ⟪colRep ρ v i s,v i⟫ = colCoeff ρ v s := by
  rw [colRep_inner ρ v i hi, Function.update_eq_self]

theorem colRep_inner_repeat {s : Finset (Fin (2*m))} (hi : i ∈ s)
    {j : Fin (2*m)} (hj : j ∈ s) (hne : i ≠ j) :
    ⟪colRep ρ v i s,v j⟫ = 0 := by
  obtain ⟨a, ha⟩ : i ∈ Set.range (s.orderEmbOfFin rfl) := by
    rw [Finset.range_orderEmbOfFin]; exact hi
  obtain ⟨b, hb⟩ : j ∈ Set.range (s.orderEmbOfFin rfl) := by
    rw [Finset.range_orderEmbOfFin]; exact hj
  rw [colRep_inner ρ v i hi, colCoeff]
  apply (angularForm ρ s.card).map_eq_zero_of_eq _ (i := a) (j := b)
  · simp only [Function.comp_apply, ha, hb, Function.update_self, Function.update_of_ne hne.symm]
  · intro h
    exact hne (ha.symm.trans ((congrArg (s.orderEmbOfFin rfl) h).trans hb))

theorem colH_inner_self : ⟪colH ρ v i,v i⟫ = colVar ρ v i := by
  unfold colH colVar
  rw [sum_inner]
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [real_inner_smul_left, colRep_inner_self ρ v i s.property.1, sq]

theorem continuous_colCoeff (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (s : Finset (Fin (2*m))) : Continuous fun w : Fin (2*m) → V n => colCoeff ρ w s := by
  have hc : Continuous (angularForm ρ s.card).toMultilinearMap :=
    (angularForm ρ s.card).toMultilinearMap.continuous_of_bound 1 (fun y => by
      rw [one_mul, Real.norm_eq_abs]
      exact abs_angularForm_le ρ hρ htr y)
  exact hc.comp (continuous_pi fun j => continuous_apply (s.orderEmbOfFin rfl j))

theorem continuous_colMass (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    Continuous (colMass (m := m) ρ) :=
  continuous_finsetSum _ (fun s _ => (continuous_colCoeff ρ hρ htr s).pow 2)

theorem continuous_colVar (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    Continuous fun w : Fin (2*m) → V n => colVar ρ w i :=
  continuous_finsetSum _ (fun s _ => (continuous_colCoeff ρ hρ htr s.val).pow 2)

theorem continuous_colRep (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (s : Finset (Fin (2*m))) : Continuous fun w : Fin (2*m) → V n => colRep ρ w i s := by
  unfold colRep
  by_cases hi : i ∈ s
  · simp only [ite_eq_left hi]
    exact continuous_finsetSum _ fun j _ =>
      ((continuous_colCoeff ρ hρ htr s).comp (continuous_id.update i continuous_const)).smul
        continuous_const
  · simp only [ite_eq_right hi]
    exact continuous_const

theorem continuous_colH (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    Continuous fun w : Fin (2*m) → V n => colH ρ w i :=
  continuous_finsetSum _ fun s _ =>
    (continuous_colCoeff ρ hρ htr s.val).smul (continuous_colRep ρ i hρ htr s.val)

theorem continuous_colGr (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    Continuous fun w : Fin (2*m) → V n => colGr ρ w i := by
  have hc := continuous_colH ρ i hρ htr
  exact hc.sub <| continuous_finsetSum _ fun j _ =>
    ((continuous_apply j).inner (𝕜 := ℝ) hc).smul (continuous_apply j)

/-- No denominator is evaluated at a nonphysical frame in any sampled
event, but measurability holds on the entire space of tuples. -/
theorem measurable_colPred (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) (k : ℝ) :
    Measurable fun w : Fin (2*m) → V n => colPred ρ w k i :=
  (measurable_const.div ((continuous_colMass ρ hρ htr).measurable.add
    (measurable_const.mul (continuous_colVar ρ i hρ htr).measurable))).smul
    (continuous_colGr ρ i hρ htr).measurable

end SYK.Tilt
