module

public import SYK.TiltColumn
public import SYK.TiltTransport
public import SYK.ParsevalForm
public import SYK.Purity
public import SYK.Moment
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# One-column fibres of the actual Majorana purity

Use the source-side orthogonal complement, which is independent of the
sample. All maps on this space are transported by the already sampled
isometry. Consequently a single complement suffices for Fubini even
though the coefficient rows and their rank depend on the sampled frame.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK Submodule
open scoped ComplexOrder RealInnerProductSpace

namespace SYK.Tilt

variable {m n : ℕ} (X : Fin (2*m) → V n) (i : Fin (2*m))

abbrev frozen : Submodule ℝ (V n) := columnSpan X (Finset.univ.erase i)

def fresh (hX : Orthonormal ℝ X) : (frozen X i)ᗮ :=
  ⟨X i, columnSpan_orthogonal hX (Finset.notMem_erase i Finset.univ)⟩

lemma fresh_norm (hX : Orthonormal ℝ X) : ‖fresh X i hX‖ = 1 := hX.1 i

lemma frozen_dim (hX : Orthonormal ℝ X) :
    (Module.finrank ℝ (frozen X i)ᗮ : ℝ) = 2*n - 2*m + 1 := by
  have hd : Module.finrank ℝ (V n) = 2*n :=
    (finrank_euclideanSpace (𝕜 := ℝ) (ι := Fin (2*n))).trans (Fintype.card_fin _)
  have h := columnSpan_dim hX (Finset.mem_univ i)
  simp only [hd, Finset.card_univ, Fintype.card_fin, Nat.cast_mul, Nat.cast_ofNat] at h
  exact h

lemma frozen_projection (hX : Orthonormal ℝ X) (w : V n) :
    (frozen X i).starProjection w = ∑ j ∈ Finset.univ.erase i, ⟪X j,w⟫ • X j := by
  let a : Fin (2*m) → ℝ := fun j => ⟪X j,w⟫
  let p := ∑ j ∈ Finset.univ.erase i, a j • X j
  have hm : p ∈ frozen X i := (frozen X i).sum_mem fun j hj =>
    (frozen X i).smul_mem _ (columnSpan_mem X hj)
  have he : frozen X i ≤ (ℝ ∙ (w-p))ᗮ := by
    refine Submodule.span_le.mpr ?_
    rintro _ ⟨j,rfl⟩
    change X j.val ∈ (ℝ ∙ (w-p))ᗮ
    rw [Submodule.mem_orthogonal_singleton_iff_inner_left, inner_sub_right]
    exact sub_eq_zero.mpr (hX.inner_right_sum a j.property).symm
  exact Submodule.eq_starProjection_of_mem_of_inner_eq_zero hm
    (fun y hy => Submodule.mem_orthogonal_singleton_iff_inner_right.mp (he hy))

variable (R : V n ≃ₗᵢ[ℝ] V n)

/-- The actual column frame after inserting a candidate fresh vector. -/
def insertColumn (x : (frozen X i)ᗮ) : Fin (2*m) → V n :=
  Function.update (R ∘ X) i (R x)

lemma insertColumn_orthonormal (hX : Orthonormal ℝ X) {x : (frozen X i)ᗮ} (hx : ‖x‖ = 1) :
    Orthonormal ℝ (insertColumn X i R x) := by
  let e : Fin (2*m) → (Finset.univ : Finset (Fin (2*m))) :=
    fun j => ⟨j, Finset.mem_univ j⟩
  have he : Function.Injective e := fun _ _ h => congrArg Subtype.val h
  have hv := column_update_orthonormal (i := i) (s := Finset.univ) hX x.property hx
  rw [insertColumn, ← Function.comp_update]
  exact (hv.comp e he).comp_linearIsometryEquiv R

lemma splice_insertColumn (hX : Orthonormal ℝ X) (g : (frozen X i)ᗮ ≃ₗᵢ[ℝ] (frozen X i)ᗮ) :
    (fun j => R (splice (fresh X i hX) g (X j))) =
      insertColumn X i R (g.symm (fresh X i hX)) := by
  funext j
  by_cases hj : j = i
  · subst j
    rw [insertColumn, Function.update_self]
    exact congrArg R (splice_apply (fresh X i hX) g)
  · rw [insertColumn, Function.update_of_ne hj, Function.comp_apply]
    exact congrArg R (splice_mem (fresh X i hX) g (X j)
      (columnSpan_mem X (Finset.mem_erase.mpr ⟨hj, Finset.mem_univ _⟩)))

/-- Pull a vector back to the fixed coordinate complement. -/
def pull (w : V n) : (frozen X i)ᗮ :=
  (frozen X i)ᗮ.orthogonalProjectionOnto (R.symm w)

lemma pull_inner (w : V n) (x : (frozen X i)ᗮ) :
    ⟪pull X i R w,x⟫ = ⟪w,R x⟫ := by
  rw [pull, Submodule.inner_orthogonalProjectionOnto_eq_of_mem_right,
      LinearIsometryEquiv.inner_map_eq_flip, LinearIsometryEquiv.symm_symm]

lemma removeOthers_pull (hX : Orthonormal ℝ X) (x : (frozen X i)ᗮ) (w : V n) :
    removeOthers (insertColumn X i R x) i w = R (pull X i R w) := by
  change _ = R ((frozen X i)ᗮ.starProjection (R.symm w))
  rw [Submodule.starProjection_orthogonal_val, frozen_projection X i hX,
    map_sub, R.apply_symm_apply, map_sum, removeOthers]
  apply congrArg (w - ·)
  refine Finset.sum_congr rfl fun j hj => ?_
  rw [insertColumn, Function.update_of_ne (Finset.mem_erase.mp hj).1,
    Function.comp_apply, R.inner_map_eq_flip, map_smul]

variable (ρ : SpinMat n)

/-- The projected coefficient rows from (3). -/
def row (s : Active i) : (frozen X i)ᗮ :=
  pull X i R (colRep ρ (R ∘ X) i s.val)

lemma row_inner (s : Active i) (x : (frozen X i)ᗮ) :
    ⟪row X i R ρ s,x⟫ = colCoeff ρ (insertColumn X i R x) s.val := by
  rw [row, pull_inner, colRep_inner ρ (R ∘ X) i s.property.1, insertColumn]

lemma rowNorm_eq (x : (frozen X i)ᗮ) :
    ∑ s : Active i, ⟪row X i R ρ s,x⟫ ^ 2 =
      colVar ρ (insertColumn X i R x) i := by
  unfold colVar
  simp_rw [row_inner]

lemma rowSum_eq (hX : Orthonormal ℝ X) (x : (frozen X i)ᗮ) :
    R ((∑ s : Active i, ⟪row X i R ρ s,x⟫ • row X i R ρ s : (frozen X i)ᗮ) : V n) =
      colGr ρ (insertColumn X i R x) i := by
  rw [colGr, removeOthers_pull X i R hX]
  apply congrArg R
  apply congrArg (fun z : (frozen X i)ᗮ => (z : V n))
  unfold colH pull
  rw [map_sum, map_sum]
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [map_smul, map_smul, row_inner, insertColumn, colRep_update]; rfl

/-- The entire family of identities used for a fixed original frame.
The subspace `P` is kept as a witness, with an explicit cardinality bound. -/
theorem column_fibre (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X)
    (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    ∃ (A : ℝ) (Q : Form (frozen X i)ᗮ) (P : Submodule ℝ (frozen X i)ᗮ),
      0 < A ∧ (∀ x, Q.M x ∈ P) ∧ Module.finrank ℝ P ≤ 2 ^ (2*m - 2) ∧
      (∀ x, colMass ρ (insertColumn X i R x) = A * (1 + Q.q x)) ∧
      (∀ x, colVar ρ (insertColumn X i R x) i = A * Q.q x) ∧
      (∀ x, colGr ρ (insertColumn X i R x) i = A • R (Q.M x)) ∧
      (∀ k x, colPred ρ (insertColumn X i R x) k i = R (Q.predictor k x)) := by
  let A := colFixed ρ (R ∘ X) i
  have hA : 0 < A := zero_lt_one.trans_le
    (colFixed_one_le ρ (R ∘ X) i (hX.comp_linearIsometryEquiv R) htr)
  have hf (x : (frozen X i)ᗮ) : colFixed ρ (insertColumn X i R x) i = A :=
    colFixed_update ρ (R ∘ X) i (R x)
  have hrows (x : (frozen X i)ᗮ) (hx : ‖x‖ = 1) :
      ∑ s : Active i, ⟪row X i R ρ s,x⟫ ^ 2 ≤ A := by
    rw [rowNorm_eq]
    exact (colVar_le_fixed ρ _ i hmn (insertColumn_orthonormal X i R hX hx) hρ).trans_eq (hf x)
  obtain ⟨Q,hM,hq,P,hP,hcard⟩ := exists_gramForm (row X i R ρ) A hA hrows
  have hvar (x : (frozen X i)ᗮ) : colVar ρ (insertColumn X i R x) i = A * Q.q x :=
    (rowNorm_eq X i R ρ x).symm.trans (hq x).symm
  have hmss (x : (frozen X i)ᗮ) : colMass ρ (insertColumn X i R x) = A * (1+Q.q x) := by
    rw [colMass_split ρ _ i, hvar x, hf x]
    ring
  have hgrad (x : (frozen X i)ᗮ) :
      colGr ρ (insertColumn X i R x) i = A • R (Q.M x) := by
    rw [← rowSum_eq X i R ρ hX, ← hM x, Submodule.coe_smul_of_tower, map_smul]
  refine ⟨A,Q,P,hA,hP,hcard.trans_eq (cardContainingEven hm i),hmss,hvar,hgrad,?_⟩
  intro k x
  rw [colPred, hmss x, hvar x, hgrad x, Form.predictor,
    Submodule.coe_smul_of_tower, map_smul, smul_smul]
  apply congrArg (· • R (Q.M x))
  rw [show A * (1 + Q.q x) + k * (A * Q.q x) = A * Q.beta k x by unfold Form.beta; ring,
    div_mul_eq_mul_div₀, mul_comm k A, mul_div_mul_left _ _ hA.ne']

end SYK.Tilt

end

/-!
## Tilted Haar sections of an arbitrary input state

The tilt uses the full ambient speed `2*n`. The deterministic frame `X` is
arbitrary, in particular it may be any fixed element of a right net. The
input is a full spin density matrix and is fixed before the Haar draw.
-/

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
    rw [colMass_eq _ _ ((initial_orthonormal h).comp_linearIsometryEquiv R), samplePurity_of_le h]; rfl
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
    rw [hf, B.mass_eq]; rfl
  · have hset : {g : Aux X i | (fun x => R (splice (fresh X i hX) g x)) ∈ eval ⁻¹' S} =
        {g | insertColumn X i R (draw X i hX g) ∈ S} := by
      ext g
      simp only [Set.mem_ofPred_eq, Set.mem_preimage, hf]
    rw [hset]
    exact hsec R B

end SYK.Tilt

end

/-!
## One-column estimates under the actual tilted Haar frame law

Each bound applies to an arbitrary mixed state. The basis may be a
deterministic member of a finite net. The frozen operators need only be
constant within the section, with the varying column omitted. The proof
does not posit a common conditional independence of the residuals.
-/

noncomputable section

open MeasureTheory InnerProductSpace ResearchAtlas.Foundation.SYK
open scoped ComplexOrder RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

theorem ColumnSecondMoment.isometry {Ω E F : Type*} [MeasurableSpace Ω]
    [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {μ : Measure Ω} {g : Ω → E} {C : ℝ}
    (h : ColumnSecondMoment μ g C) (hC : 0 ≤ C) (T : E →ₗᵢ[ℝ] F) :
    ColumnSecondMoment μ (fun ω => T (g ω)) C := by
  intro v
  let L := (toDual ℝ F v).comp T.toContinuousLinearMap
  have hL : ‖L‖ ≤ ‖v‖ := by
    refine ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _) fun x => ?_
    change ‖⟪v,T x⟫‖ ≤ _
    rw [Real.norm_eq_abs]
    exact (abs_real_inner_le_norm _ _).trans_eq (by rw [T.norm_map])
  simpa only [L, ContinuousLinearMap.comp_apply, toDual_apply_apply, LinearIsometry.coe_toContinuousLinearMap] using h.real_test hC L hL

namespace Tilt

variable {m n : ℕ} {X : Fin (2*m) → V n} {i : Fin (2*m)}
    {R : Frame n} {ρ : Density n} {c δ : ℝ}

/-- The ambient residual in the manuscript. -/
def colResidual (ρ : SpinMat n) (v : Fin (2*m) → V n) (k : ℝ)
    (i : Fin (2*m)) := v i - colPred ρ v k i

lemma measurable_colResidual (ρ : Density n) (k : ℝ) (i : Fin (2*m)) :
    Measurable fun v : Fin (2*m) → V n => colResidual ρ.val v k i :=
  (measurable_pi_apply i).sub (measurable_colPred _ i ρ.property.1 ρ.property.2 k)

lemma Fibre.residual_eq (B : Fibre X i ρ R) (x : (frozen X i)ᗮ) (k : ℝ) :
    colResidual ρ.val (insertColumn X i R x) k i = R (B.Q.residual k x) := by
  rw [colResidual, B.pred_eq, insertColumn, Function.update_self, Form.residual,
    Submodule.coe_sub, map_sub]

private lemma size_pos (hm : 1 ≤ m) (hmn : m ≤ n) : 0 < 2 * (n : ℝ) :=
  mul_pos zero_lt_two (Nat.cast_pos.mpr (hm.trans hmn))

private lemma dimension_le (hX : Orthonormal ℝ X) (i : Fin (2*m)) :
    (Module.finrank ℝ (frozen X i)ᗮ : ℝ) ≤ 2*n+1 := by
  rw [frozen_dim X i hX]
  linarith [Nat.cast_nonneg (α := ℝ) m]

/-- Each frozen frame has a residual with uniformly small second moments
in the full ambient `V n`. This is the input for adaptive, bounded-rank tests. -/
theorem Fibre.residual_moment (B : Fibre X i ρ R) (hm : 1 ≤ m)
    (hmn : m ≤ n) (hX : Orthonormal ℝ X) (hc : 0 ≤ c) :
    ColumnSecondMoment (B.law hX c) (fun g =>
      colResidual ρ.val (insertColumn X i R (draw X i hX g)) (2*c) i) (columnCost m n c) := by
  have h := B.Q.residual_secondMoment (μ := orthogonalHaar (frozen X i)ᗮ)
    (U := draw X i hX) (haar_measurable_direction (fresh X i hX))
    (draw_unit X i hX) (haar_direction_map (fresh X i hX)) B.Apos
    (show 0 ≤ 2*c by positivity) (show 2*(c*(2*(n:ℝ))) = 2*c*(2*n) by ring)
    (size_pos hm hmn) (dimension_le hX i)
  rw [cost_frozen X i hX c] at h
  simp_rw [B.residual_eq]
  exact h.isometry (columnCost_nonneg hc)
    (R.toLinearIsometry.comp (frozen X i)ᗮ.subtypeₗᵢ)

/-- Finite-`n` version of (15) on the entire Haar frame, at one arbitrary
column index, with original purity tilt exponent `2cn`. -/
theorem colPred_cutoff_tail (X : Fin (2*m) → V n) (i : Fin (2*m)) (ρ : Density n)
    (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X) (hc : 0 ≤ c) (hδ : 0 < δ) :
    (frameTilt X ρ c).real
      {R | cutoff (2*c) + δ + δ^2 < ‖colPred ρ.val (R ∘ X) (2*c) i‖^2} ≤
      (2:ℝ) ^ (2*m-2) * columnCost m n c / (δ^2 / (1+2*c))^2 := by
  let S : Set (Fin (2*m) → V n) :=
    {v | cutoff (2*c) + δ + δ^2 < ‖colPred ρ.val v (2*c) i‖^2}
  have hs : MeasurableSet S := measurableSet_lt measurable_const
    ((measurable_colPred _ i ρ.property.1 ρ.property.2 (2*c)).norm.pow_const 2)
  refine tilted_column_event X i ρ hm hmn hX c hs ?_
  intro R B
  have h := B.Q.predictor_tail (μ := orthogonalHaar (frozen X i)ᗮ)
    (U := draw X i hX) (haar_measurable_direction (fresh X i hX))
    (draw_unit X i hX) (haar_direction_map (fresh X i hX)) B.Apos
    (show 0 ≤ 2*c by positivity) (show 2*(c*(2*(n:ℝ))) = 2*c*(2*n) by ring)
    (size_pos hm hmn) (dimension_le hX i) B.P B.image hδ
  rw [cost_frozen X i hX c] at h
  have hrank : (Module.finrank ℝ B.P : ℝ) ≤ (2:ℝ) ^ (2*m-2) := by exact_mod_cast B.rank
  simp only [S, Set.mem_ofPred_eq, B.pred_eq, R.norm_map, Submodule.norm_coe]
  exact h.trans (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_right hrank (columnCost_nonneg hc)) (sq_nonneg _))

/-- The section estimate (16) for a matrix-valued function of the
unchanged columns. The squared Frobenius norm can be supplied as the
sum of squared row norms in any orthonormal basis. -/
theorem column_operator_tail
    (X : Fin (2*m) → V n) (i : Fin (2*m)) (ρ : Density n)
    (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X) (hc : 0 ≤ c) (hδ : 0 < δ)
    {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ F)
    (L : (Fin (2*m) → V n) → V n →L[ℝ] F)
    (hL : MeasurableSet {v | δ < ‖L v (colResidual ρ.val v (2*c) i)‖})
    (hfixed : ∀ v x, L (Function.update v i x) = L v)
    {B₂ : ℝ} (hHS : ∀ v, Orthonormal ℝ v →
      ∑ j, ‖ContinuousLinearMap.adjoint (L v) (b j)‖^2 ≤ B₂) :
    (frameTilt X ρ c).real
      {R | δ < ‖L (R ∘ X) (colResidual ρ.val (R ∘ X) (2*c) i)‖} ≤
      columnCost m n c * B₂ / δ^2 := by
  refine tilted_column_event X i ρ hm hmn hX c hL ?_
  intro R B
  have hν := B.probability hX c
  have ht := (B.residual_moment hm hmn hX hc).linear_image_tail b (L (R ∘ X)) hδ
  have he (x : (frozen X i)ᗮ) : L (insertColumn X i R x) = L (R ∘ X) :=
    hfixed _ _
  simp only [Set.mem_ofPred_eq, he]
  exact ht.trans (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_left (hHS _ (hX.comp_linearIsometryEquiv R))
      (columnCost_nonneg hc)) (sq_nonneg _))

end Tilt
end SYK
