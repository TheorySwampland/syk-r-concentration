module

public import SYK.AtlasReplacement
public import SYK.MomentUniform
public import SYK.AdaptiveCover
public import Mathlib.MeasureTheory.Integral.Lebesgue.Map
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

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

end

/-!
## Compact rotation tests and the residual cutoff

The fixed-frame event controls every residual history and every pair,
allowing an explicit penalty proportional to entries of X and L. The
finite rotation list is selected using only the compact small matrices.
Test vectors never have to be continuous in the variable defining that list.
-/


noncomputable section

namespace SYK

open Filter MeasureTheory ResearchAtlas.Foundation.SYK
open scoped ENNReal ComplexOrder

/-- An exact symmetry of the observable remains a symmetry of its tilt. -/
theorem measurePreserving_purityTilt {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    {f : Ω → Ω} {D : Ω → ℝ} (hf : MeasurePreserving f μ μ) (hD : Measurable D)
    (he : ∀ ω, D (f ω) = D ω) (N c : ℝ) :
    MeasurePreserving f (purityTilt μ D N c) (purityTilt μ D N c) := by
  refine ⟨hf.measurable, ?_⟩
  apply Measure.ext
  intro s hs
  unfold purityTilt
  rw [Measure.map_apply hf.measurable hs, tilted_apply' _ _ (hf.measurable hs),
    tilted_apply' _ _ hs]
  let Z := ∫ ω, Real.exp (c * N * Real.log (D ω)) ∂μ
  let W : Ω → ℝ≥0∞ := fun ω => ENNReal.ofReal (Real.exp (c * N * Real.log (D ω)) / Z)
  have hW : Measurable W := by
    unfold W
    fun_prop
  have h := hf.setLIntegral_comp_preimage hs hW
  simp only [W, he] at h
  exact h

/-- The original, predicted, and conditionally predicted columns of a frame.
The convention for the two indices is `p i j = b_{j|i}`. -/
structure ReplacementData (m n : ℕ) where
  v : Fin (2*m) → V n
  b : Fin (2*m) → V n
  p : Fin (2*m) → Fin (2*m) → V n

variable {m n : ℕ}

/-- Deterministic tests before choosing a rotation. The real number `a i j`
may be taken as `|L_{ji}| + |X_{ij}|`. The factor `B` is independent of the
ambient dimension. -/
def FixedResidualTests (ρ : Matrix (Spin n) (Spin n) ℂ)
    (Q : ReplacementData m n) (a : Fin (2*m) → Fin (2*m) → ℝ) (B c t : ℝ) : Prop :=
  (∀ i, ‖Q.b i‖ ^ 2 ≤ replacementScale c + t) ∧
  (∀ i j, j ≠ i → ‖Q.b j - Q.p i j‖ ≤ B * a i j + t) ∧
  ∀ (i : Fin (2*m)) (s : Finset (Fin (2*m))), i ∈ s → ∀ J ⊆ s, i ∉ J →
    ‖rawFrameCoeff ρ (gamma ∘ residualColumns Q.v Q.b (Q.p i) i J) s‖ ≤ t

theorem FixedResidualTests.to_witness {ρ : Matrix (Spin n) (Spin n) ℂ}
    {Q : ReplacementData m n} {a : Fin (2*m) → Fin (2*m) → ℝ} {B c t η D : ℝ}
    (h : FixedResidualTests ρ Q a B c t) (hB : 0 ≤ B) (ht : t ≤ η)
    (hbudget : B * (2*t) + t ≤ η) (I : Finset (Fin (2*m)))
    (ha : ∀ i j, j ≠ i → (i ∈ I ↔ j ∈ I) → a i j ≤ 2*t)
    (hv : Orthonormal ℝ Q.v)
    (hd : D = ∑ s : Finset (Fin (2*m)), frameCoeff ρ (gamma ∘ Q.v) s ^ 2) :
    HasResidualFrame m ρ D c η := by
  refine ⟨Q.v, Q.b, Q.p, I, hv, hd, ?_, ?_, ?_⟩
  · intro i
    exact (h.1 i).trans (add_le_add_right ht _)
  · intro i j hji hs
    exact (h.2.1 i j hji).trans
      ((add_le_add_left (mul_le_mul_of_nonneg_left (ha i j hji hs) hB) t).trans hbudget)
  · intro i s hi J hJ hiJ _
    exact (h.2.2 i s hi J hJ hiJ).trans ht

variable {κ : Type*} {l : Filter κ} {Ω G : κ → Type*}
    [∀ i, MeasurableSpace (Ω i)] {nSpin : κ → ℕ}
    (μ : ∀ i, Measure (Ω i)) (D : ∀ i, G i → Ω i → ℝ)
    (ρ : ∀ i, G i → Matrix (Spin (nSpin i)) (Spin (nSpin i)) ℂ)
    (N : κ → ℝ) (m : ℕ)
    (Q : ∀ i, G i → ℝ → Ω i → ReplacementData m (nSpin i))
    (a : ∀ i, G i → Ω i → Fin (2*m) → Fin (2*m) → ℝ)
    (B : ℝ → ℝ)

/-- Good-event hypothesis only in the original ordering of the frame. -/
def UniformFixedResidualTests (l : Filter κ) : Prop :=
  ∀ c : ℝ, 0 < c → ∀ t ∈ Set.Ioo (0 : ℝ) 1, ∀ δ : ℝ, 0 < δ →
    ∀ᶠ i in l, ∀ x : G i,
      let good := {ω | FixedResidualTests (ρ i x) (Q i x c ω) (a i x ω) (B c) c t}
      MeasurableSet good ∧ (purityTilt (μ i) (D i x) (N i) c).real goodᶜ ≤ δ

/-- Conversion of a fixed-frame estimate to a sample-dependent choice
of the two groups. The only continuity concerns the finite matrix tests.
No measurability of the chosen rotation or the matrix data is assumed. -/
theorem uniform_residual_frames_of_cover
    {P C Z : Type*} [TopologicalSpace P] [Finite Z]
    (K : Set P) (hk : IsCompact K) (test : C → Z → P → ℝ)
    (hc : ∀ q z, Continuous (test q z))
    (hz : ∀ p ∈ K, ∃ q, ∀ z, test q z p = 0)
    (data : ∀ i, G i → Ω i → P) (act : ∀ i, C → Ω i → Ω i)
    (pickGroup : C → Finset (Fin (2*m)))
    (hd : ∀ᶠ i in l, ∀ x ω, data i x ω ∈ K)
    (ha : ∀ᶠ i in l, ∀ q, MeasurePreserving (act i q) (μ i) (μ i))
    (hD : ∀ᶠ i in l, ∀ x, Measurable (D i x) ∧
      ∀ q ω, D i x (act i q ω) = D i x ω)
    (hgeom : ∀ᶠ i in l, ∀ x ω q t, 0 < t → (∀ z, |test q z (data i x ω)| < t) →
      ∀ j k, k ≠ j → (j ∈ pickGroup q ↔ k ∈ pickGroup q) → a i x (act i q ω) j k ≤ 2*t)
    (hQ : ∀ c : ℝ, 0 < c → ∀ᶠ i in l, ∀ x ω,
      Orthonormal ℝ (Q i x c ω).v ∧
      D i x ω = ∑ s : Finset (Fin (2*m)), frameCoeff (ρ i x) (gamma ∘ (Q i x c ω).v) s ^ 2)
    (hB : ∀ c : ℝ, 0 < c → 0 ≤ B c)
    (hfixed : UniformFixedResidualTests μ D ρ N m Q a B l) :
    UniformResidualFrames μ D ρ N m l := by
  intro c hcp η hη δ hδ
  let t := η / (2 * B c + 1)
  have hBc := hB c hcp
  have hden : 0 < 2 * B c + 1 := by linarith
  have ht : 0 < t := div_pos hη.1 hden
  have hbudget : B c * (2*t) + t = η := by
    calc
      _ = (2 * B c + 1) * t := by ring
      _ = η := mul_div_cancel₀ η hden.ne'
  have htle : t ≤ η := by linarith [mul_nonneg hBc (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) ht.le)]
  let ν : ∀ i, G i → Measure (Ω i) := fun i x => purityTilt (μ i) (D i x) (N i) c
  letI : ∀ i x, IsFiniteMeasure (ν i x) := by
    intro i x
    dsimp only [ν, purityTilt]
    infer_instance
  have hact : ∀ᶠ i in l, ∀ x q, MeasurePreserving (act i q) (ν i x) (ν i x) := by
    filter_upwards [ha, hD] with i hi hDi
    exact fun x q => measurePreserving_purityTilt (hi q) (hDi x).1 ((hDi x).2 q) (N i) c
  let good : ∀ i, G i → Set (Ω i) := fun i x =>
    {ω | FixedResidualTests (ρ i x) (Q i x c ω) (a i x ω) (B c) c t}
  have hg := hfixed c hcp t ⟨ht, htle.trans_lt hη.2⟩
  have hall := uniform_adaptive_event ν K hk test hc hz data act hd hact good hg ht hδ
  filter_upwards [hall, hgeom, hQ c hcp, hD] with i hi hgi hQi hDi
  intro x
  obtain ⟨A, hm, hmass, hchoose⟩ := hi x
  refine ⟨A, hm, hmass, ?_⟩
  intro ω hω
  obtain ⟨q, hq, htest⟩ := hchoose ω hω
  have heq := ((hDi x).2 q ω).symm.trans (hQi x (act i q ω)).2
  change FixedResidualTests (ρ i x) (Q i x c (act i q ω)) (a i x (act i q ω)) (B c) c t at htest
  exact htest.to_witness hBc htle hbudget.le (pickGroup q) (hgi x ω q t ht hq)
    (hQi x (act i q ω)).1 heq

end SYK
