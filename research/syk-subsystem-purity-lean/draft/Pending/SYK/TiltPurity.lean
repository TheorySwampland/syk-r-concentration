module

public import SYK.TiltFibre
public import SYK.Purity
public import SYK.Moment
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Tilted Haar sections of an arbitrary input state

The tilt uses the full ambient speed `2*n`. The deterministic frame `X` is
arbitrary, in particular it may be any fixed element of a right net. The
input is a full spin density matrix and is fixed before the Haar draw.
-/

@[expose] public section
noncomputable section

open MeasureTheory Real Submodule ResearchAtlas.Foundation.SYK
open scoped ComplexOrder RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Tilt

variable {m n : ℕ} (X : Fin (2*m) → V n) (i : Fin (2*m))
    (ρ : Density n)

/-- The frame law normalized by the integral of `D^(2nc)`. -/
def frameTilt (c : ℝ) : Measure (Frame n) :=
  purityTilt (frameLaw n) (fun R => colMass ρ.val (R ∘ X)) (2*n) c

/-- The common constant in the covariance estimate, after substituting
`d = 2*n - 2*m + 1` and `k = 2*c`. -/
def columnCost (m n : ℕ) (c : ℝ) : ℝ :=
  (16 + 8*(m : ℝ)) * (1+2*c) / (2*n)

lemma columnCost_nonneg {c : ℝ} (hc : 0 ≤ c) : 0 ≤ columnCost m n c := by
  unfold columnCost
  positivity

lemma cost_frozen (hX : Orthonormal ℝ X) (c : ℝ) :
    cost (2*n) (Module.finrank ℝ (frozen X i)ᗮ) (2*c) / (2*n) = columnCost m n c := by
  rw [frozen_dim X i hX, cost, columnCost]
  ring

lemma colMass_mem (hmn : m ≤ n) (hX : Orthonormal ℝ X) (R : Frame n) :
    colMass ρ.val (R ∘ X) ∈ Set.Icc 1 ((2:ℝ)^m) := by
  have hv := hX.comp_linearIsometryEquiv R
  obtain ⟨hpos,htr⟩ := frameReduction_state hmn hv ρ.val ρ.property.1
  rw [colMass_eq _ _ hv, ← frameReduction_parseval hmn hv _ ρ.property.1]
  exact normalizedPurity_mem_Icc hpos (htr.trans ρ.property.2)

lemma measurable_colMass_frame (X : Fin (2*m) → V n) (ρ : Density n) :
    Measurable fun R : Frame n => colMass ρ.val (R ∘ X) :=
  (continuous_colMass ρ.val ρ.property.1 ρ.property.2).measurable.comp
    (Measurable.of_eval fun j => haar_measurable_apply (X j))

lemma frameTilt_probability (hmn : m ≤ n) (hX : Orthonormal ℝ X) (c : ℝ) :
    IsProbabilityMeasure (frameTilt X ρ c) :=
  isProbabilityMeasure_purityTilt _ (measurable_colMass_frame X ρ) (colMass_mem X ρ hmn hX) _ _

/-- A copy of the standard initial tuple, using exactly the prefix map of
the Atlas encoding. -/
def initial (h : m ≤ n) (j : Fin (2*m)) : V n :=
  EuclideanSpace.single (j.castLE (Nat.mul_le_mul_left 2 h)) 1

lemma initial_orthonormal (h : m ≤ n) : Orthonormal ℝ (initial h) :=
  EuclideanSpace.orthonormal_single.comp
    (fun j : Fin (2*m) => j.castLE (Nat.mul_le_mul_left 2 h))
    (fun _ _ e => Fin.castLE_inj.mp e)

/-- The standard column choice gives precisely the working `samplePurity`
tilt, including arbitrary mixed states. -/
theorem frameTilt_initial (h : m ≤ n) (c : ℝ) :
    frameTilt (initial h) ρ c = purityTilt (frameLaw n) (samplePurity m n ρ) (2*n) c := by
  have he : (fun R : Frame n => colMass ρ.val (R ∘ initial h)) = samplePurity m n ρ := by
    funext R
    rw [colMass_eq _ _ ((initial_orthonormal h).comp_linearIsometryEquiv R), samplePurity_of_le h] <;> rfl
  rw [frameTilt, he]

/-- Data present on each section before the independent column draw. -/
structure Fibre (X : Fin (2*m) → V n) (i : Fin (2*m)) (ρ : Density n) (R : Frame n) where
  A : ℝ
  Q : Form (frozen X i)ᗮ
  P : Submodule ℝ (frozen X i)ᗮ
  Apos : 0 < A
  image : ∀ x, Q.M x ∈ P
  rank : Module.finrank ℝ P ≤ 2 ^ (2*m - 2)
  mass_eq : ∀ x, colMass ρ.val (insertColumn X i R x) = A * (1 + Q.q x)
  var_eq : ∀ x, colVar ρ.val (insertColumn X i R x) i = A * Q.q x
  grad_eq : ∀ x, colGr ρ.val (insertColumn X i R x) i = A • R (Q.M x)
  pred_eq : ∀ k x, colPred ρ.val (insertColumn X i R x) k i = R (Q.predictor k x)

lemma fibre_exists (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X) (R : Frame n) :
    Nonempty (Fibre X i ρ R) := by
  obtain ⟨A,Q,P,hA,hP,hr,hM,hV,hG,hb⟩ :=
    column_fibre X i R ρ.val hm hmn hX ρ.property.1 ρ.property.2
  exact ⟨⟨A,Q,P,hA,hP,hr,hM,hV,hG,hb⟩⟩

abbrev Aux (X : Fin (2*m) → V n) (i : Fin (2*m)) :=
  (frozen X i)ᗮ ≃ₗᵢ[ℝ] (frozen X i)ᗮ

def draw (hX : Orthonormal ℝ X) (g : Aux X i) : (frozen X i)ᗮ :=
  g.symm (fresh X i hX)

lemma draw_unit (hX : Orthonormal ℝ X) (g : Aux X i) : ‖draw X i hX g‖ = 1 :=
  (g.symm.norm_map _).trans (fresh_norm X i hX)

variable {X i ρ} {R : Frame n}

def Fibre.law (B : Fibre X i ρ R) (hX : Orthonormal ℝ X) (c : ℝ) :
    Measure (Aux X i) :=
  B.Q.law (orthogonalHaar (frozen X i)ᗮ) (draw X i hX) B.A (c * (2*n))

lemma Fibre.probability (B : Fibre X i ρ R) (hX : Orthonormal ℝ X) (c : ℝ) :
    IsProbabilityMeasure (B.law hX c) :=
  B.Q.law_probability (haar_measurable_direction (fresh X i hX)) (draw_unit X i hX) B.Apos _

/-- The remaining arguments only need a bound with the same constant on
each frozen tuple. This avoids choosing a measurable family of bases. -/
theorem tilted_column_event (X : Fin (2*m) → V n) (i : Fin (2*m)) (ρ : Density n)
    (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X) (c : ℝ)
    {S : Set (Fin (2*m) → V n)} (hS : MeasurableSet S) {C : ℝ}
    (hsec : ∀ (R : Frame n) (B : Fibre X i ρ R),
      (B.law hX c).real {g | insertColumn X i R (draw X i hX g) ∈ S} ≤ C) :
    (frameTilt X ρ c).real {R | R ∘ X ∈ S} ≤ C := by
  let eval : (V n → V n) → Fin (2*m) → V n := fun T => T ∘ X
  have he : Measurable eval := Measurable.of_eval fun j => measurable_pi_apply (X j)
  let L : (V n → V n) → ℝ := fun T => c * (2*n) * log (colMass ρ.val (eval T))
  have hL : Measurable L := measurable_const.mul
    (((continuous_colMass ρ.val ρ.property.1 ρ.property.2).measurable.comp he).log)
  have hw : Integrable (fun R : Frame n => exp (L (fun z => R z))) (frameLaw n) :=
    integrable_exp_mul_log_of_Icc (measurable_colMass_frame X ρ) (colMass_mem X ρ hmn hX) _
  refine tilted_frame_of_fibres (haar_rightFrame (V n)) haar_measurable_apply
    (fresh_norm X i hX) hL (he hS) hw (c * (2*n)) ?_
  intro R
  obtain ⟨B⟩ := fibre_exists X i ρ hm hmn hX R
  have hf (g : Aux X i) :
      eval (fun x => R (splice (fresh X i hX) g x)) = insertColumn X i R (draw X i hX g) :=
    splice_insertColumn X i R hX g
  refine ⟨B.A, B.Q, B.Apos, ?_, ?_⟩
  · intro g
    unfold L
    rw [hf, B.mass_eq] <;> rfl
  · have hset : {g : Aux X i | (fun x => R (splice (fresh X i hX) g x)) ∈ eval ⁻¹' S} =
        {g | insertColumn X i R (draw X i hX g) ∈ S} := by
      ext g
      simp only [Set.mem_ofPred_eq, Set.mem_preimage, hf]
    rw [hset]
    exact hsec R B

end SYK.Tilt
