module

public import SYK.AtlasReplacement
public import SYK.MomentUniform

/-!
# Passing from the residual estimates to the uniform tilted cutoff

All probabilistic hypotheses in this module are explicit. A measurable good
event suffices, so a diagonalizing frame may be chosen separately at every
point of that event.
-/

@[expose] public section

noncomputable section

namespace SYK

open Filter MeasureTheory ResearchAtlas.Foundation.SYK
open scoped Topology ComplexOrder

/-- Limiting squared length of a predicted direction in (15). -/
def replacementScale (c : ℝ) : ℝ := max 0 ((2 * c - 1) / (2 * c + 1))

theorem replacementScale_mem {c : ℝ} (hc : 0 < c) :
    replacementScale c ∈ Set.Icc (0 : ℝ) 1 := by
  refine ⟨le_max_left _ _, max_le zero_le_one ?_⟩
  exact (div_le_one (by positivity : 0 < 2 * c + 1)).mpr (by linarith)

theorem one_add_replacementScale {c : ℝ} (hc : 0 < c) :
    1 + replacementScale c = max 1 (4 * c / (1 + 2 * c)) := by
  have ha : 1 + (2*c-1)/(2*c+1) = 4*c/(1+2*c) := by
    rw [add_comm (1 : ℝ) (2*c)]
    field_simp
    ring
  unfold replacementScale
  rw [← ha, max_def, max_def]
  split_ifs <;> linarith

theorem exists_replacement_tolerance (m : ℕ) {c ε : ℝ} (hc : 0 < c) (hε : 0 < ε) :
    ∃ η ∈ Set.Ioo (0 : ℝ) 1,
      replacementBound m (replacementScale c) η <
        max 1 (4 * c / (1 + 2 * c)) ^ m + ε := by
  rw [← one_add_replacementScale hc]
  have h := (tendsto_replacementBound m (replacementScale c)).mono_left
    (nhdsWithin_le_nhds (s := Set.Ioi 0))
  exact ((show ∀ᶠ η in 𝓝[>] (0 : ℝ), η ∈ Set.Ioo 0 1 from
    Ioo_mem_nhdsGT zero_lt_one).and
      (h.eventually (gt_mem_nhds (lt_add_of_pos_right _ hε)))).exists

/-- Pointwise witness after the adaptive choice of basis. No measurable
choice of this witness is part of the condition. -/
def HasResidualFrame {n : ℕ} (m : ℕ) (ρ : Matrix (Spin n) (Spin n) ℂ)
    (D c η : ℝ) : Prop :=
  ∃ (v b : Fin (2*m) → V n) (p : Fin (2*m) → Fin (2*m) → V n)
      (I : Finset (Fin (2*m))),
    Orthonormal ℝ v ∧ D = ∑ s : Finset (Fin (2*m)), frameCoeff ρ (gamma ∘ v) s ^ 2 ∧
    (∀ i, ‖b i‖ ^ 2 ≤ replacementScale c + η) ∧
    (∀ i j, j ≠ i → (i ∈ I ↔ j ∈ I) → ‖b j - p i j‖ ≤ η) ∧
    ResidualTests ρ v b p I η

theorem HasResidualFrame.bound {n m : ℕ} {ρ : Matrix (Spin n) (Spin n) ℂ}
    {D c η : ℝ} (h : HasResidualFrame m ρ D c η)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hc : 0 < c) (hη : η ∈ Set.Icc (0 : ℝ) 1) :
    D ≤ replacementBound m (replacementScale c) η := by
  obtain ⟨v, b, p, I, hv, rfl, hy, he, ht⟩ := h
  exact purity_le_of_residual_tests ρ v b p I (Fintype.card_fin _)
    hρ hρ₁ hv (replacementScale_mem hc) hη hy he ht

variable {κ : Type*} {l : Filter κ} {Ω G : κ → Type*}
    [∀ i, MeasurableSpace (Ω i)] {n : κ → ℕ}
    (μ : ∀ i, Measure (Ω i)) (D : ∀ i, G i → Ω i → ℝ)
    (ρ : ∀ i, G i → Matrix (Spin (n i)) (Spin (n i)) ℂ)
    (N : κ → ℝ) (m : ℕ)

/-- Uniform good-event condition. In a net argument `A` is the event that
all tests at the finitely many net points succeed. -/
def UniformResidualFrames (l : Filter κ) : Prop :=
  ∀ c : ℝ, 0 < c → ∀ η ∈ Set.Ioo (0 : ℝ) 1, ∀ δ : ℝ, 0 < δ →
    ∀ᶠ i in l, ∀ x : G i, ∃ A : Set (Ω i), MeasurableSet A ∧
      (purityTilt (μ i) (D i x) (N i) c).real Aᶜ ≤ δ ∧
      ∀ ω ∈ A, HasResidualFrame m (ρ i x) (D i x ω) c η

variable [∀ i, IsProbabilityMeasure (μ i)]

/-- Step (9), conditional only on high-probability geometric tests,
measurability, the size bound and the density-matrix assumptions. -/
theorem uniform_tilted_cutoff_of_residual_frames
    (hρ : ∀ i, ∀ x : G i, (ρ i x).PosSemidef ∧ (ρ i x).trace = 1)
    (hD : ∀ᶠ i in l, ∀ x : G i, Measurable (D i x) ∧
      ∀ ω, D i x ω ∈ Set.Icc 1 ((2 : ℝ) ^ m))
    (hframe : UniformResidualFrames μ D ρ N m l) :
    UniformTiltedPurityCutoff μ D N m l := by
  intro c hc ε hε δ hδ
  obtain ⟨η, hη, hbound⟩ := exists_replacement_tolerance m hc hε
  filter_upwards [hD, hframe c hc η hη δ hδ] with i hDi hi
  intro x
  obtain ⟨A, _, hA, hgood⟩ := hi x
  let : IsProbabilityMeasure (purityTilt (μ i) (D i x) (N i) c) :=
    isProbabilityMeasure_purityTilt _ (hDi x).1 (hDi x).2 _ _
  refine (measureReal_mono ?_).trans hA
  intro ω hω hωA
  have hupper := (hgood ω hωA).bound (hρ i x).1 (hρ i x).2 hc ⟨hη.1.le, hη.2.le⟩
  exact (not_lt_of_ge (hupper.trans hbound.le)) hω

/-- Upper half of (2), stated without taking a real logarithm at zero. -/
theorem uniform_purity_tail_of_residual_frames
    (hN : Tendsto N l atTop)
    (hρ : ∀ i, ∀ x : G i, (ρ i x).PosSemidef ∧ (ρ i x).trace = 1)
    (hD : ∀ᶠ i in l, ∀ x : G i, Measurable (D i x) ∧
      ∀ ω, D i x ω ∈ Set.Icc 1 ((2 : ℝ) ^ m))
    (hframe : UniformResidualFrames μ D ρ N m l) :
    UniformPurityTail μ D N m l :=
  purity_tail_uniform_of_tilt μ D N m hN hD
    (uniform_tilted_cutoff_of_residual_frames μ D ρ N m hρ hD hframe)

end SYK
