module

public import SYK.Result
public import SYK.Selected
public import SYK.SimpleSelection
public import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Tactic.Linarith

/-!
# Selection by an invariant rule with random size

The sharp angular estimate can replace the individual coefficient bound
in the original selection argument. The size is only controlled in
probability. The exceptional event is added separately and can decay
arbitrarily slowly. The convention for an empty selection is zero.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Filter Real Matrix
open scoped Matrix Topology TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {m n : ℕ}

/-- Each fixed proper rotation preserves the entire energy list pointwise. -/
theorem energyList_couplingRotation (R : Frame n) (hr : LinearMap.det R.toLinearMap = 1)
    (J : Disorder n) : energyList n (couplingRotation R J) = energyList n J := by
  obtain ⟨U,hU⟩ := exists_pin_lift R
  have he : U * hamiltonian n J = hamiltonian n (couplingRotation R J) * U := by
    have hu : Uᴴ * U = 1 := Unitary.star_mul_self_of_mem hU.unitary
    rw [hU.hamiltonian_conjugate, Matrix.mul_assoc (U * _) Uᴴ U, hu, Matrix.mul_one]
  exact funext fun i =>
    (orderedEnergy_eq_of_intertwine hU.unitary (hU.commute_parity hr) he i).symm

theorem rotationInvariant_spectralSelection (T : (Level n → ℝ) → Finset (Level n)) :
    RotationInvariant (spectralSelection n T) :=
  fun R hr => Eventually.of_forall fun J => congrArg T (energyList_couplingRotation R hr J)

/-- Any Borel energy window is admissible. No small-size assertion is made here. -/
theorem energyWindow_selection {W : Set ℝ} (hW : MeasurableSet W) :
    MeasurableSelection (energyWindow n W) ∧ RotationInvariant (energyWindow n W) :=
  ⟨measurable_energyWindow n hW, rotationInvariant_spectralSelection _⟩

theorem MeasurableSelection.real_card {Ω ι : Type*} [MeasurableSpace Ω] [Fintype ι]
    {S : Ω → Finset ι} (hs : MeasurableSelection S) :
    Measurable (fun x => ((S x).card : ℝ)) := by
  classical
  have he : (fun x => ((S x).card : ℝ)) =
      (fun x => ∑ i, if i ∈ S x then (1 : ℝ) else 0) := by
    funext x
    simp [Finset.sum_boole]
  rw [he]
  exact Finset.measurable_sum _ fun i _ =>
    Measurable.ite (hs i) measurable_const measurable_const

/-- Remove only the samples at which the cardinality cap fails. -/
def cappedSelection (S : Disorder n → Finset (Level n)) (L : ℝ) (J : Disorder n) :
    Finset (Level n) := if ((S J).card : ℝ) ≤ L then S J else ∅

theorem measurable_cappedSelection {S : Disorder n → Finset (Level n)}
    (hs : MeasurableSelection S) (L : ℝ) : MeasurableSelection (cappedSelection S L) := by
  intro i
  have he : {J | i ∈ cappedSelection S L J} =
      {J | ((S J).card : ℝ) ≤ L} ∩ {J | i ∈ S J} := by
    ext J
    by_cases h : ((S J).card : ℝ) ≤ L <;> simp [cappedSelection, h]
  rw [he]
  exact (measurableSet_le hs.real_card measurable_const).inter (hs i)

theorem invariant_cappedSelection {S : Disorder n → Finset (Level n)}
    (hi : RotationInvariant S) (L : ℝ) : RotationInvariant (cappedSelection S L) := by
  intro R hr
  filter_upwards [hi R hr] with J hJ
  simp only [cappedSelection, hJ]

/-- Finite-size estimate with an arbitrary real cap and an explicit failure term. -/
theorem selected_defect_of_angular (j : ℕ) (h : m < spinCount j)
    (S : Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : MeasurableSelection S) (hi : RotationInvariant S)
    {L b u r : ℝ} (hL : 0 ≤ L) (hb : 0 ≤ b) (hu : 0 ≤ u) (hr : r ≤ u^2+1)
    (htail : ∀ ρ : Density (spinCount j),
      (frameLaw (spinCount j)).real {R | r < samplePurity m (spinCount j) ρ R} ≤ b) :
    (couplingLaw (spinCount j)).real {J | u < selectedDefect m (spinCount j) S J} ≤
      (couplingLaw (spinCount j)).real {J | L < ((S J).card : ℝ)} + L*b := by
  let B := fun i : Level (spinCount j) =>
    {J | ∃ ψ ∈ orderedStates (spinCount j) i J, u < defect m (spinCount j) h.le ψ}
  have hsub : {J | u < selectedDefect m (spinCount j) S J} ⊆
      {J | L < ((S J).card : ℝ)} ∪ selectedEvent (cappedSelection S L) B := by
    intro J hj
    rcases lt_or_ge L ((S J).card : ℝ) with hh|hh
    · exact .inl hh
    rcases (selectedDefect_gt_iff h S J u).mp hj with hn | ⟨i, hi', hbad⟩
    · exact (hu.not_gt hn).elim
    exact .inr ⟨i, by rw [cappedSelection, ite_eq_left hh]; exact hi', hbad⟩
  have hk : ∀ᵐ J ∂couplingLaw (spinCount j), (cappedSelection S L J).card ≤ ⌊L⌋₊ := by
    apply Eventually.of_forall
    intro J
    unfold cappedSelection
    split
    · next hh => exact Nat.le_floor hh
    · simp
  refine (measureReal_mono hsub).trans ((measureReal_union_le _ _).trans (add_le_add le_rfl ?_))
  refine le_trans ?_ (mul_le_mul_of_nonneg_right (Nat.floor_le hL) hb)
  refine invariant_selection_bound (couplingLaw (spinCount j)) (frameLaw (spinCount j))
    (turn h) (measurable_turn h) (measurePreserving_turn h) (cappedSelection S L)
    (measurable_cappedSelection hs L) ((invariant_cappedSelection hi L).turn h) B
    (fun i => measurableSet_exists_ordered_gt i (continuous_defect h.le) u) hk hb ?_
  filter_upwards [ae_simple_spinCount j] with J hj
  intro i _
  obtain ⟨ψ,hψ⟩ := orderedStates_nonempty _ i J
  refine (measureReal_mono ?_ (measure_ne_top _ _)).trans (htail (vectorDensity ψ hψ.1))
  rintro R ⟨φ,hφ,hbad⟩
  have hh := (sq_lt_sq₀ hu (hu.trans hbad.le)).mpr hbad
  exact hr.trans_lt ((lt_sub_iff_add_lt.mp
    (hh.trans_le (defect_sq_le_localPurity_sub_one h.le hφ.1))).trans_eq
      (ordered_purity_turn h hj hψ R hφ))

/-- Exponential order of the random size, allowed to fail with vanishing probability. -/
def SizeRate (S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j)))
    (a : ℝ) : Prop :=
  ∀ η : ℝ, 0 < η → Tendsto (fun j => couplingLaw (spinCount j)
    {J | exp (speed j * (a+η)) < ((S j J).card : ℝ)}) atTop (𝓝 0)

/-- A size-dependent defect threshold. No optimality for selected eigenstates is implied. -/
def selectionCut (m : ℕ) (a : ℝ) : ℝ :=
  √((2 - exp (-(2*a)/(m:ℝ)))^m - 1)

@[simp] theorem selectionCut_zero (m : ℕ) : selectionCut m 0 = 0 := by
  simp [selectionCut, show (2 : ℝ) - 1 = 1 by norm_num]

theorem selectionCut_full (m : ℕ) : selectionCut m (log 2/2) = defectCut m := by
  rw [selectionCut, defectCut, criticalBase, rpow_def_of_pos (by norm_num : (0:ℝ) < 2)]
  rw [show -(2 * (log 2 / 2)) / (m:ℝ) = log 2 * (-(m:ℝ)⁻¹) by rw [div_eq_mul_inv]; ring]

private theorem selection_slack (hm : 1 ≤ m) {a ε : ℝ} (ha : 0 ≤ a) (hε : 0 < ε) :
    ∃ t : ℝ, 1 < t ∧ t < 2 ∧ a + haarRate m t < 0 ∧
      t^m ≤ (selectionCut m a + ε)^2 + 1 := by
  let b := 2 - exp (-(2*a)/(m:ℝ))
  have hp : (0 : ℝ) < m := Nat.cast_pos.mpr hm
  have hf : exp (-(2*a)/(m:ℝ)) ≤ 1 :=
    exp_le_one_iff.mpr (div_nonpos_of_nonpos_of_nonneg (by linarith) hp.le)
  have hb : 1 ≤ b := by unfold b; linarith
  have hb' : b < 2 := by unfold b; linarith [exp_pos (-(2*a)/(m:ℝ))]
  have hh : b^m < (selectionCut m a + ε)^2 + 1 := by
    have hx : selectionCut m a ^ 2 = b^m-1 :=
      Real.sq_sqrt (sub_nonneg.mpr (one_le_pow₀ hb))
    have h0 : 0 ≤ selectionCut m a := sqrt_nonneg _
    nlinarith
  have hpow : ContinuousAt (fun t : ℝ => t ^ m) b := continuousAt_id.pow m
  have hnear : ∀ᶠ t in 𝓝[>] b, t < 2 ∧ t^m < (selectionCut m a + ε)^2 + 1 :=
    ((gt_mem_nhds hb').and (hpow.eventually (gt_mem_nhds hh))).filter_mono nhdsWithin_le_nhds
  obtain ⟨t,⟨ht2,hg⟩,htb⟩ := (hnear.and self_mem_nhdsWithin).exists
  have ht : b < t := htb
  have hl : log (2-t) < -(2*a)/(m:ℝ) := by
    rw [log_lt_iff_lt_exp (sub_pos.mpr ht2)]
    unfold b at ht
    linarith
  refine ⟨t,hb.trans_lt ht,ht2,?_,hg.le⟩
  unfold haarRate
  linarith only [(lt_div_iff₀ hp).mp hl]

/-- Interpolation between a subexponential selection and the full sector.
The selection need only be invariant almost surely for each fixed rotation. -/
theorem syk_selected_growth (m : ℕ) (hm : 1 ≤ m)
    (S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : ∀ j, MeasurableSelection (S j)) (hi : ∀ j, RotationInvariant (S j))
    (a : ℝ) (ha : 0 ≤ a) (hg : SizeRate S a) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | selectedDefect m (spinCount j) (S j) J >
        √((2 - exp (-(2*a)/(m:ℝ)))^m - 1) + ε}) atTop (𝓝 0) := by
  obtain ⟨t,ht,ht',hneg,hcut⟩ := selection_slack hm ha hε
  let η := -(a + haarRate m t) / 4
  have hη : 0 < η := by unfold η; linarith
  have hdec : a + haarRate m t + 2 * η < 0 := by unfold η; linarith
  have he := Real.tendsto_exp_atBot.comp (speed_tendsto.atTop_mul_const_of_neg hdec)
  have hsize := (ENNReal.tendsto_toReal_zero_iff (fun j => measure_ne_top (couplingLaw (spinCount j))
    {J | exp (speed j * (a + η)) < ((S j J).card : ℝ)})).mpr (hg η hη)
  have hsum := hsize.add he
  rw [add_zero] at hsum
  apply (ENNReal.tendsto_toReal_zero_iff (fun j => measure_ne_top _ _)).mp
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hsum
    (Eventually.of_forall fun _ => ENNReal.toReal_nonneg) ?_
  filter_upwards [spinCount_tendsto.eventually (eventually_gt_atTop m),
    spinCount_tendsto.eventually (Tilt.uniform_haar_upper m hm t ht ht' η hη)] with j hj htail
  have hu : 0 ≤ selectionCut m a + ε := add_nonneg (sqrt_nonneg _) hε.le
  refine (selected_defect_of_angular j hj (S j) (hs j) (hi j)
    (exp_pos (speed j * (a+η))).le (exp_pos _).le hu hcut htail).trans_eq ?_
  have hh : exp (speed j * (a+η)) * exp (speed j * (haarRate m t + η)) =
      exp (speed j * (a + haarRate m t + 2 * η)) := by
    rw [← exp_add]
    congr 1
    ring
  exact congrArg (fun z : ℝ => (couplingLaw (spinCount j)).real
    {J | exp (speed j * (a+η)) < ((S j J).card : ℝ)} + z) hh

end SYK
