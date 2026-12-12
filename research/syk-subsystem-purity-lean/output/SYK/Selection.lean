module

public import Mathlib.MeasureTheory.Measure.Prod
public import Mathlib.MeasureTheory.Measure.Real
public import Mathlib.Dynamics.Ergodic.MeasurePreserving
public import Mathlib.Tactic.Positivity

/-!
# Averaging a random invariant set of indices

The rotation may have an exceptional set of samples which depends on the rotation.
There is no simultaneous almost-sure assertion over an uncountable group. Only the
sample event and the action have to be measurable. In particular there is no
measurability requirement on a choice of phase or of spin lift.
-/

@[expose] public section

noncomputable section

open MeasureTheory Set Filter
open scoped ENNReal

namespace SYK

variable {X G I : Type*} [MeasurableSpace X] [MeasurableSpace G]

/-- Membership in a random finite selection, coordinate by coordinate. -/
def MeasurableSelection (S : X → Finset I) : Prop :=
  ∀ i, MeasurableSet {x | i ∈ S x}

/-- The event of a violation at at least one selected index. For a nonnegative
threshold this gives the convention that the maximum over no indices is zero. -/
def selectedEvent (S : X → Finset I) (B : I → Set X) : Set X :=
  {x | ∃ i ∈ S x, x ∈ B i}

theorem measurableSet_selectedEvent [Countable I] {S : X → Finset I}
    {B : I → Set X} (hS : MeasurableSelection S) (hB : ∀ i, MeasurableSet (B i)) :
    MeasurableSet (selectedEvent S B) := by
  have h : selectedEvent S B = ⋃ i, {x | i ∈ S x} ∩ B i := by
    ext x
    simp [selectedEvent]
  rw [h]
  exact MeasurableSet.iUnion fun i => (hS i).inter (hB i)

theorem finite_event_le (ν : Measure G) [IsFiniteMeasure ν]
    (S : Finset I) (F : I → Set G) {k : ℕ} {b : ℝ} (hk : S.card ≤ k)
    (hb : 0 ≤ b) (h : ∀ i ∈ S, ν.real (F i) ≤ b) :
    ν.real {g | ∃ i ∈ S, g ∈ F i} ≤ k * b := by
  have he : {g | ∃ i ∈ S, g ∈ F i} = ⋃ i ∈ S, F i := by ext g; simp
  rw [he]
  calc
    _ ≤ ∑ i ∈ S, ν.real (F i) := measureReal_biUnion_finset_le S F
    _ ≤ ∑ _i ∈ S, b := Finset.sum_le_sum h
    _ = (S.card : ℝ) * b := by simp
    _ ≤ k * b := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hk) hb

/-- Tonelli with equal horizontal sections and almost surely bounded vertical
sections. This formulation works with sections defined by *sets*, so only the
joint event must be measurable. -/
theorem section_transfer (μ : Measure X) (ν : Measure G)
    [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (A : Set X) (E : Set (X × G)) (hE : MeasurableSet E)
    (hsec : ∀ g, μ ((fun x => (x,g)) ⁻¹' E) = μ A) {c : ℝ} (hc : 0 ≤ c)
    (hbound : ∀ᵐ x ∂μ, ν.real ((fun g => (x,g)) ⁻¹' E) ≤ c) :
    μ.real A ≤ c := by
  have heq : μ.prod ν E = μ A := by
    rw [Measure.prod_apply_symm hE]
    simp only [hsec, lintegral_const, measure_univ, mul_one]
  have hle : μ A ≤ ENNReal.ofReal c := by
    rw [← heq, Measure.prod_apply hE]
    calc
      _ ≤ ∫⁻ _x, ENNReal.ofReal c ∂μ := by
        refine lintegral_mono_ae ?_
        filter_upwards [hbound] with x hx
        exact (ENNReal.ofReal_toReal (measure_ne_top ν _)) ▸ ENNReal.ofReal_le_ofReal hx
      _ = _ := by simp
  exact (ENNReal.toReal_mono ENNReal.ofReal_ne_top hle).trans_eq (ENNReal.toReal_ofReal hc)

/-- The random selection is fixed *before* taking the union in the independent
rotation. The exceptional samples may depend on the individual group element. -/
theorem invariant_selection_bound [Countable I]
    (μ : Measure X) (ν : Measure G) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (T : G → X → X) (hT : Measurable fun p : X × G => T p.2 p.1)
    (hpres : ∀ g, MeasurePreserving (T g) μ μ)
    (S : X → Finset I) (hS : MeasurableSelection S)
    (hinv : ∀ g, ∀ᵐ x ∂μ, S (T g x) = S x)
    (B : I → Set X) (hB : ∀ i, MeasurableSet (B i))
    {k : ℕ} (hcard : ∀ᵐ x ∂μ, (S x).card ≤ k)
    {b : ℝ} (hb : 0 ≤ b)
    (htail : ∀ᵐ x ∂μ, ∀ i ∈ S x, ν.real {g | T g x ∈ B i} ≤ b) :
    μ.real (selectedEvent S B) ≤ k * b := by
  let E : Set (X × G) :=
    selectedEvent (fun p => S p.1) (fun i => (fun p : X × G => T p.2 p.1) ⁻¹' B i)
  have hE : MeasurableSet E := measurableSet_selectedEvent
    (fun i => measurable_fst (hS i)) (fun i => hT (hB i))
  refine section_transfer μ ν _ E hE ?_ (mul_nonneg (Nat.cast_nonneg _) hb) ?_
  · intro g
    have hpre : (fun x => (x,g)) ⁻¹' E =ᵐ[μ] T g ⁻¹' selectedEvent S B := by
      filter_upwards [hinv g] with x hx
      change (∃ i ∈ S x, T g x ∈ B i) ↔ (∃ i ∈ S (T g x), T g x ∈ B i)
      rw [hx]
    exact (measure_congr hpre).trans
      ((hpres g).measure_preimage (measurableSet_selectedEvent hS hB).nullMeasurableSet)
  · filter_upwards [hcard, htail] with x hk h
    exact finite_event_le ν (S x) (fun i => {g | T g x ∈ B i}) hk hb h

/-- A union over *every* index. The bad set for an index may itself be
existential over the entire corresponding eigenspace. -/
theorem invariant_spectrum_bound [Fintype I]
    (μ : Measure X) (ν : Measure G) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (T : G → X → X) (hT : Measurable fun p : X × G => T p.2 p.1)
    (hpres : ∀ g, MeasurePreserving (T g) μ μ)
    (B : I → Set X) (hB : ∀ i, MeasurableSet (B i))
    {b : ℝ} (hb : 0 ≤ b)
    (htail : ∀ᵐ x ∂μ, ∀ i, ν.real {g | T g x ∈ B i} ≤ b) :
    μ.real (⋃ i, B i) ≤ Fintype.card I * b := by
  have he : (⋃ i, B i) = selectedEvent (fun _ => Finset.univ) B := by
    ext x
    simp [selectedEvent]
  rw [he]
  exact invariant_selection_bound μ ν T hT hpres _ (fun i => by simp)
    (fun _ => Eventually.of_forall fun _ => rfl) B hB
    (Eventually.of_forall fun _ => le_of_eq Finset.card_univ) hb
    (htail.mono fun _ h i _ => h i)

end SYK
