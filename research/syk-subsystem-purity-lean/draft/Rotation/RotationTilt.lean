module

public import SYK.RotationResidualOperator
public import SYK.TiltBound

/-!
# The full residual estimate on a tilted frame (draft)

The tail is fixed on each fibre. Its auxiliary orthonormal completion
does not enter the bound or the bad event. A single standard basis gives
joint measurability and suffices in the tilted column estimate.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK InnerProductSpace MeasureTheory
open scoped Matrix ComplexOrder TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Tilt

variable {n k m : ℕ} {Ω : Type*} [MeasurableSpace Ω]

lemma angularForm_continuous (ρ : Density n) (k : ℕ) : Continuous (angularForm ρ.val k) :=
  (angularForm ρ.val k).continuous_of_bound 1 fun v => by
    rw [one_mul, Real.norm_eq_abs]
    exact abs_angularForm_le ρ.val ρ.property.1 ρ.property.2 v

lemma measurable_prependPair {K : Ω → Fin k → V n} (hK : Measurable K)
    {y : Ω → V n} (hy : Measurable y) (x : V n) :
    Measurable fun ω => prependPair x (y ω) (K ω) := by
  refine Measurable.of_eval fun i => ?_
  cases i using Fin.cases with
  | zero =>
    simp only [prependPair, Fin.cons_zero]
    exact measurable_const
  | succ j =>
    cases j using Fin.cases with
    | zero =>
      simp only [prependPair, Fin.cons_succ, Fin.cons_zero]
      exact hy
    | succ t =>
      simp only [prependPair, Fin.cons_succ]
      exact hK.eval

theorem measurable_slot_apply (ρ : Density n) {K : Ω → Fin k → V n}
    (hK : Measurable K) {y : Ω → V n} (hy : Measurable y) :
    Measurable fun ω => slotOperator ρ.val (K ω) (y ω) := by
  have hi (x : V n) : Measurable fun ω => slotResidual ρ.val (K ω) x (y ω) := by
    have hzero : Measurable fun _ω : Ω => (0 : Fin 0 → V n) := measurable_const
    exact ((angularForm_continuous ρ (k + 2)).measurable.comp
      (measurable_prependPair hK hy x)).sub
      (((angularForm_continuous ρ k).measurable.comp hK).mul
        ((angularForm_continuous ρ 2).measurable.comp (measurable_prependPair hzero hy x)))
  let b := stdOrthonormalBasis ℝ (V n)
  have hb : (fun ω => slotOperator ρ.val (K ω) (y ω)) =
      (fun ω => ∑ i, slotResidual ρ.val (K ω) (b i) (y ω) • b i) := by
    funext ω
    simpa only [inner_slotOperator] using (b.sum_repr' (slotOperator ρ.val (K ω) (y ω))).symm
  rw [hb]
  exact Finset.measurable_sum _ fun i _ => (hi (b i)).smul measurable_const

/-- The good state is fixed ahead of the frame. The tail positions are
deterministic and need not be an interval. -/
theorem tilted_slotOperator_tail (X : Fin (2*m) → V n) (i : Fin (2*m)) (ρ : Density n)
    (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X)
    (hg : Quadratic.Good n ρ) {c η : ℝ} (hc : 0 ≤ c) (hη : 0 < η)
    (hk : Even k) (a : Fin k → Fin (2*m)) (ha : Function.Injective a)
    (hskip : ∀ j, a j ≠ i) :
    (frameTilt X ρ c).real
      {R | η < ‖slotOperator ρ.val ((R ∘ X) ∘ a) (colResidual ρ.val (R ∘ X) (2*c) i)‖} ≤
      columnCost m n c * (2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) + 2 * k) /
        η^2 := by
  let S : Set (Fin (2*m) → V n) :=
    {v | η < ‖slotOperator ρ.val (v ∘ a) (colResidual ρ.val v (2*c) i)‖}
  have hK : Measurable (fun v : Fin (2*m) → V n => v ∘ a) :=
    Measurable.of_eval fun j => measurable_pi_apply (a j)
  have hS : MeasurableSet S :=
    measurableSet_lt measurable_const
      (measurable_slot_apply ρ hK (measurable_colResidual ρ (2*c) i)).norm
  let b := stdOrthonormalBasis ℝ (V n)
  refine column_operator_tail X i ρ hm hmn hX hc hη b
    (fun v => slotOperator ρ.val (v ∘ a)) hS ?_ ?_
  · intro v x
    rw [Function.update_comp_eq_of_forall_ne v x hskip]
  · exact fun v hv => slotOperator_frob_in_basis (hm.trans hmn) hg hk (hv.comp a ha) b

end SYK.Tilt
