module

public import SYK.RotationResidualOperator
public import SYK.TiltBound
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Choose
import Mathlib.Tactic.Ring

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

end

/-!
## Signs at two removed slots and the Riesz gradient difference (draft)

The permutation sends the sorted indices to the order with `j,i`
in front. This choice of sign is used on the two terms of the
corresponding linear operator.
-/

noncomputable section

open ResearchAtlas.Foundation.SYK InnerProductSpace
open scoped Matrix ComplexOrder

namespace SYK.Tilt

variable {m n k : ℕ} {s : Finset (Fin (2*m))} {i j : Fin (2*m)}

def frontOrder (j i : Fin (2*m)) (a : Fin k → Fin (2*m)) : Fin (k + 2) → Fin (2*m) :=
  Fin.cons j (Fin.cons i a)

/-- A fixed permutation suffices for every tuple of vectors at a given support. -/
theorem exists_front_order (hj : j ∈ s) (hi : i ∈ s) (hij : i ≠ j) :
    let t := (s.erase j).erase i
    ∃ (hcard : s.card = t.card + 2) (σ : Equiv.Perm (Fin (t.card + 2))),
      ⇑(s.orderEmbOfFin hcard) = frontOrder j i (t.orderEmbOfFin rfl) ∘ σ := by
  let t := (s.erase j).erase i
  have hi' : i ∈ s.erase j := Finset.mem_erase.mpr ⟨hij,hi⟩
  have hc : s.card = t.card + 2 := by
    have hp := Finset.card_pos.mpr ⟨i, hi'⟩
    unfold t
    rw [Finset.card_erase_of_mem hi', Finset.card_erase_of_mem hj]
    rw [Finset.card_erase_of_mem hj] at hp
    omega
  let f := frontOrder j i (t.orderEmbOfFin rfl)
  let q := s.orderEmbOfFin hc
  have hr (a : Fin (t.card + 2)) : q a ∈ Set.range f := by
    have hqa : q a ∈ s := s.orderEmbOfFin_mem hc a
    rw [show f = frontOrder j i (t.orderEmbOfFin rfl) from rfl, frontOrder,
      Fin.range_cons, Fin.range_cons, Finset.range_orderEmbOfFin]
    by_cases hja : q a = j
    · simp [hja]
    by_cases hia : q a = i
    · simp [hia]
    exact Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _
      (Finset.mem_erase.mpr ⟨hia, Finset.mem_erase.mpr ⟨hja, hqa⟩⟩))
  have hr' (a : Fin (t.card + 2)) : ∃ b, f b = q a := hr a
  choose p hp using hr'
  have hp' : Function.Injective p := by
    intro a b h
    exact q.injective ((hp a).symm.trans ((congrArg f h).trans (hp b)))
  have hb : Function.Bijective p :=
    (Fintype.bijective_iff_injective_and_card p).mpr ⟨hp',rfl⟩
  exact ⟨hc, Equiv.ofBijective p hb, funext fun a => (hp a).symm⟩

def gammaResponse (ρ : SpinMat n) (y : V n) : V n :=
  (toDual ℝ (V n)).symm (twoFormAtRight ρ y).toContinuousLinearMap

theorem gammaResponse_inner (ρ : SpinMat n) (x y : V n) :
    inner ℝ (gammaResponse ρ y) x =
      angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n)) := by
  rw [gammaResponse, toDual_symm_apply]
  rfl

/-- The two-point response, as a continuous linear operator in the second slot. -/
def gammaResponseLinear (ρ : SpinMat n) : V n →L[ℝ] V n :=
  LinearMap.toContinuousLinearMap {
    toFun := gammaResponse ρ
    map_add' := by
      intro y z
      refine ext_inner_right ℝ fun x => ?_
      rw [inner_add_left, gammaResponse_inner, gammaResponse_inner, gammaResponse_inner]
      exact (twoFormAtLeft ρ x).map_add y z
    map_smul' := by
      intro r y
      refine ext_inner_right ℝ fun x => ?_
      rw [RingHom.id_apply, real_inner_smul_left, gammaResponse_inner, gammaResponse_inner]
      exact (twoFormAtLeft ρ x).map_smul r y }

theorem norm_gammaResponse_le (ρ : Density n) (y : V n) :
    ‖gammaResponse ρ.val y‖ ≤ ‖y‖ := by
  by_cases h : gammaResponse ρ.val y = 0
  · rw [h, norm_zero]
    exact norm_nonneg _
  have hb := abs_twoForm_le ρ.val ρ.property.1 ρ.property.2 (gammaResponse ρ.val y) y
  rw [← gammaResponse_inner, real_inner_self_eq_norm_sq, abs_of_nonneg (sq_nonneg _), sq] at hb
  exact (mul_le_mul_iff_of_pos_left (norm_pos_iff.mpr h)).mp hb

theorem measurable_gammaResponse (ρ : Density n) : Measurable (gammaResponse ρ.val) :=
  (gammaResponseLinear ρ.val).continuous.measurable

lemma colCoeff_of_card (ρ : SpinMat n) (v : Fin (2*m) → V n) (h : s.card = k) :
    colCoeff ρ v s = angularForm ρ k (v ∘ s.orderEmbOfFin h) := by subst k; rfl

lemma front_update (v : Fin (2*m) → V n) (x y : V n) (hij : i ≠ j)
    (a : Fin k → Fin (2*m)) (hai : ∀ t, a t ≠ i) (haj : ∀ t, a t ≠ j) :
    Function.update (Function.update v i y) j x ∘ frontOrder j i a =
      prependPair x y (v ∘ a) := by
  funext t
  cases t using Fin.cases with
  | zero => simp [frontOrder, prependPair]
  | succ u =>
    cases u using Fin.cases with
    | zero => simp [frontOrder, prependPair, hij]
    | succ l => simp [frontOrder, prependPair, hai l, haj l]

theorem colRep_inner_pair_front (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (hj : j ∈ s) (hij : i ≠ j) (x y : V n)
    (a : Fin k → Fin (2*m)) (hai : ∀ t, a t ≠ i) (haj : ∀ t, a t ≠ j)
    (hc : s.card = k + 2) (σ : Equiv.Perm (Fin (k + 2)))
    (hperm : ⇑(s.orderEmbOfFin hc) = frontOrder j i a ∘ σ) :
    inner ℝ (colRep ρ (Function.update v i y) j s) x =
      ((Equiv.Perm.sign σ : ℤ) : ℝ) * angularForm ρ (k + 2) (prependPair x y (v ∘ a)) := by
  rw [colRep_inner ρ _ j hj, colCoeff_of_card ρ _ hc, hperm, ← Function.comp_assoc,
    front_update v x y hij a hai haj, AlternatingMap.map_perm, Units.smul_def, zsmul_eq_mul]

/-- One exact summand of the difference in purity (17). The coefficient
in front of this summand in `colH` remains at its original value. -/
theorem colRep_change_front (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (hj : j ∈ s) (hij : i ≠ j) (y : V n)
    (a : Fin k → Fin (2*m)) (hai : ∀ t, a t ≠ i) (haj : ∀ t, a t ≠ j)
    (hc : s.card = k + 2) (σ : Equiv.Perm (Fin (k + 2)))
    (hperm : ⇑(s.orderEmbOfFin hc) = frontOrder j i a ∘ σ) :
    let sign : ℝ := (Equiv.Perm.sign σ : ℤ)
    colRep ρ v j s - colRep ρ (Function.update v i y) j s =
      (sign * angularForm ρ k (v ∘ a)) • gammaResponse ρ (v i - y) +
        sign • slotOperator ρ (v ∘ a) (v i - y) := by
  dsimp only
  refine ext_inner_right ℝ fun x => ?_
  have h₁ := colRep_inner_pair_front ρ v hj hij x (v i) a hai haj hc σ hperm
  rw [Function.update_eq_self] at h₁
  have h₂ := colRep_inner_pair_front ρ v hj hij x y a hai haj hc σ hperm
  have hlin : angularForm ρ (k+2) (prependPair x (v i-y) (v ∘ a)) =
      angularForm ρ (k+2) (prependPair x (v i) (v ∘ a)) -
      angularForm ρ (k+2) (prependPair x y (v ∘ a)) :=
    (angularFreeRight ρ (v ∘ a) x).map_sub (v i) y
  rw [inner_sub_left, h₁, h₂, inner_add_left, real_inner_smul_left,
    real_inner_smul_left, gammaResponse_inner, real_inner_comm x (slotOperator _ _ _),
    inner_slotOperator, slotResidual, hlin]
  ring

end SYK.Tilt
