module

public import SYK.RotationGradient
public import SYK.ParsevalPair
public import SYK.SurrogateTest
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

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

end

/-!
## Identifying the skew term of purity (17)

Deleting the two distinct letters identifies the contributing active
supports with all even suffixes disjoint from those letters. The opposite
reindexing inserts the column tested by the Riesz vector last.
-/

noncomputable section

open ResearchAtlas.Foundation.SYK Finset
open scoped Matrix

namespace SYK.Tilt

variable {m n : ℕ}

/-- The aggregate signed coefficient has order `j,i`, including on the diagonal. -/
theorem colL_eq_contractionL (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) :
    colL ρ v j (pairScale ρ v i j) = contractionL ρ (gamma ∘ v) j i := by
  by_cases hij : i = j
  · subst i
    simp [colL, pairScale, contractionL]
  let A := univ.filter (fun s : Active j => i ∈ s.val)
  let B := univ.filter (fun t : Finset (Fin (2*m)) => i ∉ t ∧ j ∉ t ∧ Even t.card)
  let f := fun s : Active j => colCoeff ρ v s.val * pairScale ρ v i j s
  let g := fun t : Finset (Fin (2*m)) =>
    pairCoeff ρ (gamma ∘ v) j i t * frameCoeff ρ (gamma ∘ v) t
  have ha : ∑ s ∈ A, f s = colL ρ v j (pairScale ρ v i j) := by
    change ∑ s ∈ A, f s = ∑ s, f s
    unfold A
    refine sum_filter_of_ne fun s _ hs => ?_
    by_contra hi
    exact hs (by simp [f, pairScale, hi])
  have hb : ∑ t ∈ B, g t = contractionL ρ (gamma ∘ v) j i := by
    unfold B
    change ∑ t ∈ univ.filter (fun t : Finset (Fin (2*m)) => i ∉ t ∧ j ∉ t ∧ Even t.card),
      g t = ∑ t, g t
    refine sum_filter_of_ne fun t _ ht => ?_
    refine ⟨?_,?_,?_⟩
    · intro hi
      exact ht (by simp [g, pairCoeff, orderedCoeff, hi])
    · intro hj
      exact ht (by simp [g, pairCoeff, orderedCoeff, hj])
    · by_contra he
      exact ht (by simp [g, frameCoeff_of_not_even _ _ he])
  have recover (s : Active j) (hs : s ∈ A) :
      insert j (insert i ((s.val.erase j).erase i)) = s.val := by
    have hi : i ∈ s.val.erase j := mem_erase.mpr ⟨hij, (mem_filter.mp hs).2⟩
    rw [insert_erase hi, insert_erase s.property.1]
  rw [← ha, ← hb]
  refine sum_bij (fun s _ => (s.val.erase j).erase i) ?_ ?_ ?_ ?_
  · intro s hs
    have he := s.property.2
    rw [pairCard i j s ⟨(mem_filter.mp hs).2,hij⟩] at he
    exact mem_filter.mpr ⟨mem_univ _, notMem_erase _ _,
      fun h => notMem_erase _ _ (mem_erase.mp h).2, (Nat.even_add.mp he).mpr even_two⟩
  · intro s hs t ht hst
    apply Subtype.ext
    exact (recover s hs).symm.trans
      ((congrArg (fun u : Finset (Fin (2*m)) => insert j (insert i u)) hst).trans (recover t ht))
  · intro t ht
    obtain ⟨hi,hj,he⟩ := (mem_filter.mp ht).2
    have hj' : j ∉ insert i t := by simp [Ne.symm hij,hj]
    have he' : Even (insert j (insert i t)).card := by
      rw [card_insert_of_notMem hj', card_insert_of_notMem hi]
      exact he.add even_two
    let s : Active j := ⟨insert j (insert i t), mem_insert_self _ _, he'⟩
    have hs : i ∈ s.val := mem_insert_of_mem (mem_insert_self _ _)
    refine ⟨s, mem_filter.mpr ⟨mem_univ _,hs⟩, ?_⟩
    change ((insert j (insert i t)).erase j).erase i = t
    rw [erase_insert hj', erase_insert hi]
  · intro s hs
    exact pairScale_product ρ hv i j s (mem_filter.mp hs).2 hij

end SYK.Tilt

end

/-!
## Uniform two-slot error under the purity tilt

The direction law is the original tilted Haar section. The test can use
its entire residual, including components along the fixed tail. The
quadratic variance condition is needed only for this two-slot estimate.
-/

noncomputable section

open Filter MeasureTheory Real Function
open scoped Topology ComplexOrder TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Tilt

variable {m n : ℕ} {X : Fin (2*m) → V n} {i j : Fin (2*m)} {c ε : ℝ}

/-- The term with `2 * (2*m)` bounds the rows and columns meeting the
fixed support. Retaining its ambient denominator gives a uniform limit. -/
def pairCost (m n : ℕ) (c ε : ℝ) : ℝ :=
  (16 + 8 * (m : ℝ)) * (1 + 2*c) *
    (2 * (2 * (n : ℝ)) ^ (-(1/8:ℝ)) + 2 * ((2*m : ℕ) : ℝ) / (2*n)) / ε^2

theorem pairCost_nonneg (m n : ℕ) (hc : 0 ≤ c) (ε : ℝ) : 0 ≤ pairCost m n c ε := by
  unfold pairCost
  positivity

theorem pairCost_tendsto (m : ℕ) (c ε : ℝ) :
    Tendsto (fun n => pairCost m n c ε) atTop (𝓝 0) := by
  have hN : Tendsto (fun n : ℕ => 2 * (n : ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  have h₁ := ((tendsto_rpow_neg_atTop (by norm_num : (0 : ℝ) < 1/8)).comp hN).const_mul 2
  have h₂ := (tendsto_const_nhds (x := 2 * ((2*m : ℕ) : ℝ))).div_atTop hN
  simpa only [pairCost, comp_def, mul_zero, zero_add, zero_div] using
    ((h₁.add h₂).const_mul ((16 + 8 * (m : ℝ)) * (1 + 2*c))).div_const (ε^2)

private lemma pairCost_ge (hn : 0 < n) (hc : 0 ≤ c) {k : ℕ} (hk : k ≤ 2*m) :
    columnCost m n c * (2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) + 2*k) / ε^2 ≤
      pairCost m n c ε := by
  have hN : 0 < 2 * (n : ℝ) := by positivity
  have hkm : (k : ℝ) ≤ ((2*m : ℕ) : ℝ) := Nat.cast_le.mpr hk
  calc
    _ ≤ columnCost m n c * (2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) +
        2 * ((2*m : ℕ) : ℝ)) / ε^2 :=
      div_le_div_of_nonneg_right
        (mul_le_mul_of_nonneg_left (add_le_add le_rfl
          (mul_le_mul_of_nonneg_left hkm zero_le_two)) (columnCost_nonneg hc)) (sq_nonneg _)
    _ = _ := by
      unfold pairCost columnCost
      refine congrArg (fun u : ℝ => u / ε^2) ?_
      field_simp <;> ring

theorem measurable_pairRemainder (ρ : Density n) (k : ℝ) (i j : Fin (2*m)) (s : Active j) :
    Measurable fun v : Fin (2*m) → V n => colRemainder ρ.val v i j
      (pairScale ρ.val v i j) (gammaResponse ρ.val) s (colError ρ.val v k i) := by
  let y := fun v : Fin (2*m) → V n => colError ρ.val v k i
  have hy : Measurable y := measurable_colResidual ρ k i
  have hu : Measurable fun v : Fin (2*m) → V n => update v i (y v) := by
    refine Measurable.of_eval fun l => ?_
    by_cases hl : l = i
    · subst l
      simp only [update_self]
      exact hy
    · simp only [update_of_ne hl]
      exact measurable_pi_apply _
  have hs : Measurable fun v : Fin (2*m) → V n => colSlot ρ.val v i j s.val (y v) := by
    by_cases hi : i ∈ s.val
    · simp only [colSlot, ite_eq_left hi]
      exact (continuous_colRep ρ.val j ρ.property.1 ρ.property.2 s.val).measurable.comp hu
    · simp only [colSlot, ite_eq_right hi]
      exact measurable_const
  exact hs.sub ((measurable_pairScale ρ i j s).smul ((measurable_gammaResponse ρ).comp hy))

/-- The full (16) bound for each word that can contribute to (17).
The good-state condition is uniform in the basis in which it is tested. -/
theorem pairRemainder_tail (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X)
    (ρ : Density n) (hg : Quadratic.Good n ρ) (hc : 0 ≤ c) (hε : 0 < ε)
    (hij : i ≠ j) (s : Active j) :
    (frameTilt X ρ c).real {R | ε <
      ‖colRemainder ρ.val (R ∘ X) i j (pairScale ρ.val (R ∘ X) i j)
        (gammaResponse ρ.val) s (colError ρ.val (R ∘ X) (2*c) i)‖} ≤ pairCost m n c ε := by
  by_cases hi : i ∈ s.val
  · have h : i ∈ s.val ∧ i ≠ j := ⟨hi,hij⟩
    let t := (s.val.erase j).erase i
    let a := t.orderEmbOfFin rfl
    have he := s.property.2
    rw [pairCard i j s h] at he
    have ht : Even t.card := (Nat.even_add.mp he).mpr even_two
    have hb := tilted_slotOperator_tail X i ρ hm hmn hX hg hc hε ht a a.injective
      (fun l => (pairTail_skip i j s l).1)
    have hcard : t.card ≤ 2*m := (Finset.card_le_univ t).trans_eq (Fintype.card_fin _)
    simp_rw [pairRemainder_norm ρ.val _ i j s h]
    exact hb.trans (pairCost_ge (hm.trans hmn) hc hcard)
  · simpa [colRemainder, colSlot, pairScale, hi, hε.le.not_gt] using
      pairCost_nonneg m n hc ε

end SYK.Tilt
