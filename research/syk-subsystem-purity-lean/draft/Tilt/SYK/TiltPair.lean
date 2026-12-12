module

public import SYK.RotationGradient
public import SYK.ParsevalContraction
public import SYK.SurrogateBound
import Mathlib.Tactic.Ring

/-!
# The common signed term of the two-column substitution in purity (17)

The permutation depends only on the support and the two positions. Its
sign occurs in both the angular coefficient and its covariance. Retaining
this sign gives the correct skew contraction, including the order of the
two leading indices. The norm estimate then removes only the sign.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK Function
open scoped Matrix ComplexOrder RealInnerProductSpace

namespace SYK.Tilt

variable {m n : ℕ} (i j : Fin (2*m)) (s : Active j)

section Order

theorem pairCard (h : i ∈ s.val ∧ i ≠ j) :
    s.val.card = ((s.val.erase j).erase i).card + 2 :=
  (exists_front_order s.property.1 h.1 h.2).choose

/-- The choice is independent of the state, the frame and all test vectors. -/
def pairPerm (h : i ∈ s.val ∧ i ≠ j) :
    Equiv.Perm (Fin (((s.val.erase j).erase i).card + 2)) :=
  (exists_front_order s.property.1 h.1 h.2).choose_spec.choose

theorem pairPerm_spec (h : i ∈ s.val ∧ i ≠ j) :
    ⇑(s.val.orderEmbOfFin (pairCard i j s h)) =
      frontOrder j i (((s.val.erase j).erase i).orderEmbOfFin rfl) ∘ pairPerm i j s h :=
  (exists_front_order s.property.1 h.1 h.2).choose_spec.choose_spec

def pairSign (h : i ∈ s.val ∧ i ≠ j) : ℝ :=
  ((Equiv.Perm.sign (pairPerm i j s h) : ℤ) : ℝ)

theorem pairSign_eq (h : i ∈ s.val ∧ i ≠ j) :
    pairSign i j s h = 1 ∨ pairSign i j s h = -1 := by
  unfold pairSign
  rcases Int.units_eq_one_or (Equiv.Perm.sign (pairPerm i j s h)) with hp | hp <;> simp [hp]

theorem pairTail_skip (l : Fin ((s.val.erase j).erase i).card) :
    ((s.val.erase j).erase i).orderEmbOfFin rfl l ≠ i ∧
      ((s.val.erase j).erase i).orderEmbOfFin rfl l ≠ j := by
  have hm := Finset.mem_erase.mp (((s.val.erase j).erase i).orderEmbOfFin_mem rfl l)
  exact ⟨hm.1, (Finset.mem_erase.mp hm.2).1⟩

end Order

/-- The scalar in front of the common two-form. A word missing the other
column has no variation and contributes exactly zero. -/
def pairScale (ρ : SpinMat n) (v : Fin (2*m) → V n) (i j : Fin (2*m)) (s : Active j) : ℝ :=
  if h : i ∈ s.val ∧ i ≠ j then
    pairSign i j s h * colCoeff ρ v ((s.val.erase j).erase i)
  else 0

theorem measurable_pairScale (ρ : Density n) (i j : Fin (2*m)) (s : Active j) :
    Measurable fun v : Fin (2*m) → V n => pairScale ρ.val v i j s := by
  by_cases h : i ∈ s.val ∧ i ≠ j
  · simp only [pairScale, dif_pos h]
    exact measurable_const.mul (continuous_colCoeff ρ.val ρ.property.1 ρ.property.2 _).measurable
  · simp only [pairScale, dif_neg h]
    exact measurable_const

theorem pairScale_update (ρ : SpinMat n) (v : Fin (2*m) → V n) (x : V n) :
    pairScale ρ (update v i x) i j s = pairScale ρ v i j s := by
  by_cases h : i ∈ s.val ∧ i ≠ j
  · simp only [pairScale, dif_pos h, colCoeff,
      update_comp_eq_of_forall_ne v x (fun l => (pairTail_skip i j s l).1)]
  · simp only [pairScale, dif_neg h]

private theorem angularForm_front_pair (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (hij : i ≠ j) :
    angularForm ρ (((s.val.erase j).erase i).card + 2)
      (prependPair (v j) (v i) (v ∘ ((s.val.erase j).erase i).orderEmbOfFin rfl)) =
      pairCoeff ρ (gamma ∘ v) j i ((s.val.erase j).erase i) := by
  let t := (s.val.erase j).erase i
  let a := t.orderEmbOfFin rfl
  have ho := orthogonal_prependPair (x := v j) (y := v i)
    (hv.comp a a.injective).2 (fun l => hv.2 (pairTail_skip i j s l).2.symm)
    (fun l => hv.2 (pairTail_skip i j s l).1.symm) (hv.2 hij.symm)
  have hp : gammaProd (v ∘ a) = ((t.sort (· ≤ ·)).map (gamma ∘ v)).prod := by
    unfold a
    rw [gammaProd, List.ofFn_eq_map, ← Finset.listMap_orderEmbOfFin_finRange _ rfl,
      List.map_map] <;> rfl
  have hn : (j :: i :: t.sort (· ≤ ·)).Nodup := by simp [t,hij.symm]
  change angularForm ρ (t.card + 2) (prependPair (v j) (v i) (v ∘ a)) =
    pairCoeff ρ (gamma ∘ v) j i t
  rw [angularForm_of_orthogonal ρ ho, gammaProd_prependPair, hp,
    Matrix.mul_assoc (gamma (v j)) (gamma (v i)), pairCoeff, orderedCoeff]
  simp only [hn, and_true, List.length_cons, Finset.length_sort, List.map_cons,
    List.prod_cons, Function.comp_apply] <;> rfl

/-- One summand of the skew matrix L in (7). This identity also fixes the
sign in (17) for a nonconsecutive ordered pair. -/
theorem pairScale_product (ρ : SpinMat n) {v : Fin (2*m) → V n} (hv : Orthonormal ℝ v)
    (i j : Fin (2*m)) (s : Active j) (hi : i ∈ s.val) (hij : i ≠ j) :
    colCoeff ρ v s.val * pairScale ρ v i j s =
      pairCoeff ρ (gamma ∘ v) j i ((s.val.erase j).erase i) *
        frameCoeff ρ (gamma ∘ v) ((s.val.erase j).erase i) := by
  have h : i ∈ s.val ∧ i ≠ j := ⟨hi,hij⟩
  have he := colRep_inner_pair_front ρ v s.property.1 hij (v j) (v i)
    (((s.val.erase j).erase i).orderEmbOfFin rfl)
    (fun l => (pairTail_skip i j s l).1) (fun l => (pairTail_skip i j s l).2)
    (pairCard i j s h) (pairPerm i j s h) (pairPerm_spec i j s h)
  rw [update_eq_self, colRep_inner_self ρ v j s.property.1,
    angularForm_front_pair i j s ρ hv hij] at he
  change colCoeff ρ v s.val =
    pairSign i j s h * pairCoeff ρ (gamma ∘ v) j i ((s.val.erase j).erase i) at he
  rw [he, pairScale, dif_pos h, colCoeff_eq ρ v hv]
  rcases pairSign_eq i j s h with hp | hp <;> rw [hp] <;> ring

/-- The remainder tested on a column is exactly the signed centered
two-slot operator. No orthogonality condition is placed on its argument. -/
theorem pairRemainder_eq (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (i j : Fin (2*m)) (s : Active j) (h : i ∈ s.val ∧ i ≠ j) (y : V n) :
    colRemainder ρ v i j (pairScale ρ v i j) (gammaResponse ρ) s y =
      pairSign i j s h • slotOperator ρ
        (v ∘ ((s.val.erase j).erase i).orderEmbOfFin rfl) y := by
  refine ext_inner_right ℝ fun x => ?_
  have he := colRep_inner_pair_front ρ v s.property.1 h.2 x y
    (((s.val.erase j).erase i).orderEmbOfFin rfl)
    (fun l => (pairTail_skip i j s l).1) (fun l => (pairTail_skip i j s l).2)
    (pairCard i j s h) (pairPerm i j s h) (pairPerm_spec i j s h)
  rw [colRemainder, colSlot, ite_eq_left h.1, pairScale, dif_pos h, colCoeff,
    inner_sub_left, he, real_inner_smul_left, gammaResponse_inner,
    real_inner_smul_left, real_inner_comm x (slotOperator _ _ _), inner_slotOperator,
    slotResidual, pairSign]
  ring

theorem pairRemainder_norm (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (i j : Fin (2*m)) (s : Active j) (h : i ∈ s.val ∧ i ≠ j) (y : V n) :
    ‖colRemainder ρ v i j (pairScale ρ v i j) (gammaResponse ρ) s y‖ =
      ‖slotOperator ρ (v ∘ ((s.val.erase j).erase i).orderEmbOfFin rfl) y‖ := by
  rw [pairRemainder_eq ρ v i j s h, norm_smul, Real.norm_eq_abs]
  rcases pairSign_eq i j s h with hp | hp <;> simp [hp]

end SYK.Tilt
