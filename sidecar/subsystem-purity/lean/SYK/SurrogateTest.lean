module

public import SYK.ColumnSurrogate
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.Data.Fintype.Option
public import Mathlib.Data.Fintype.Sum
public import SYK.AtlasReplacement
public import SYK.TiltBound
public import SYK.ParsevalLift
public import SYK.AdaptiveTest
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
# A conditional subspace containing every surrogate

When only direction `i` varies, the predictor lies in the span of the
other columns and the original Riesz vectors for slot `i`. Each Riesz
vector used by the surrogate is constant or a linear image of this span.
All generators below are fixed before the fresh column is sampled.
-/

@[expose] public section

noncomputable section

namespace SYK.Tilt

open Finset Function Module

variable {m n : ℕ}

abbrev HeldIndex (m : ℕ) := Fin (2*m) ⊕ Finset (Fin (2*m))

abbrev SurrogateIndex (m : ℕ) :=
  HeldIndex m ⊕ Fin (2*m) × Finset (Fin (2*m)) × Option (HeldIndex m)

/-- A dimension bound depending only on the fixed number of modes. -/
def surrogateRank (m : ℕ) : ℕ := Fintype.card (SurrogateIndex m)

theorem surrogateRank_eq (m : ℕ) :
    surrogateRank m = (2*m + 2^(2*m)) +
      (2*m) * (2^(2*m) * ((2*m + 2^(2*m)) + 1)) := by
  simp only [surrogateRank, SurrogateIndex, HeldIndex, Fintype.card_sum, Fintype.card_prod,
    Fintype.card_option, Fintype.card_finset, Fintype.card_fin]

variable (ρ : SpinMat n) (v : Fin (2*m) → V n) (i : Fin (2*m))

/-- In the first summand the unused position is filled by the zero vector. -/
def heldGen : HeldIndex m → V n
  | .inl l => if l = i then 0 else v l
  | .inr s => colRep ρ v i s

def heldSpan := Submodule.span ℝ (Set.range (heldGen ρ v i))

/-- The `none` index supplies the constant terms of the affine family. -/
def surrogateGen : SurrogateIndex m → V n
  | .inl a => heldGen ρ v i a
  | .inr (j, s, none) => colRep ρ v j s
  | .inr (j, s, some a) => colRep ρ (update v i (heldGen ρ v i a)) j s

def surrogateSpan := Submodule.span ℝ (Set.range (surrogateGen ρ v i))

theorem finrank_surrogateSpan :
    finrank ℝ (surrogateSpan ρ v i) ≤ surrogateRank m :=
  finrank_range_le_card (R := ℝ) (surrogateGen ρ v i)

theorem heldGen_mem (a : HeldIndex m) : heldGen ρ v i a ∈ heldSpan ρ v i :=
  Submodule.subset_span ⟨a, rfl⟩

theorem heldColumn_mem {l : Fin (2*m)} (hli : l ≠ i) : v l ∈ heldSpan ρ v i := by
  simpa only [heldGen, ite_eq_right hli] using heldGen_mem ρ v i (.inl l)

theorem heldSpan_le_surrogateSpan : heldSpan ρ v i ≤ surrogateSpan ρ v i := by
  refine Submodule.span_le.mpr ?_
  rintro _ ⟨a, rfl⟩
  exact Submodule.subset_span ⟨.inl a, rfl⟩

theorem colPred_update_mem (k : ℝ) (x : V n) :
    colPred ρ (update v i x) k i ∈ heldSpan ρ v i := by
  unfold colPred colGr removeOthers colH
  refine Submodule.smul_mem _ _ (Submodule.sub_mem _ ?_ ?_)
  · refine Submodule.sum_mem _ fun s _ => Submodule.smul_mem _ _ ?_
    rw [colRep_update]
    exact heldGen_mem ρ v i (.inr s.val)
  · refine Submodule.sum_mem _ fun l hl => Submodule.smul_mem _ _ ?_
    have hli := (mem_erase.mp hl).1
    rw [update_of_ne hli]
    exact heldColumn_mem ρ v i hli

theorem colRep_mem_surrogateSpan {j : Fin (2*m)} (hij : i ≠ j)
    (s : Finset (Fin (2*m))) {y : V n} (hy : y ∈ heldSpan ρ v i) :
    colRep ρ (update v i y) j s ∈ surrogateSpan ρ v i := by
  by_cases hi : i ∈ s
  · obtain ⟨T, hT⟩ := colRep_linear_at ρ v hij hi
    have hle : heldSpan ρ v i ≤ (surrogateSpan ρ v i).comap T := by
      refine Submodule.span_le.mpr ?_
      rintro _ ⟨a, rfl⟩
      change T (heldGen ρ v i a) ∈ surrogateSpan ρ v i
      rw [← hT]
      exact Submodule.subset_span ⟨.inr (j, s, some a), rfl⟩
    rw [hT]
    exact hle hy
  · rw [colRep_constant_at ρ v hij hi]
    exact Submodule.subset_span ⟨.inr (j, s, none), rfl⟩

/-- This holds even for nonorthogonal input tuples. In particular the
subspace does not depend on the new direction `x`. -/
theorem colSurrogate_update_mem {j : Fin (2*m)} (hij : i ≠ j)
    (k : ℝ) (x : V n) :
    colSurrogate ρ (update v i x) k i j ∈ surrogateSpan ρ v i := by
  have hy := colPred_update_mem ρ v i k x
  unfold colSurrogate colTrial
  simp only [update_idem]
  refine Submodule.smul_mem _ _ (Submodule.sub_mem _ ?_ ?_)
  · refine Submodule.sum_mem _ fun s _ => Submodule.smul_mem _ _ ?_
    exact colRep_mem_surrogateSpan ρ v i hij s.val hy
  · refine Submodule.sum_mem _ fun l _ => Submodule.smul_mem _ _ ?_
    apply heldSpan_le_surrogateSpan ρ v i
    by_cases hli : l = i
    · subst l
      rw [update_self]
      exact hy
    · rw [update_of_ne hli]
      exact heldColumn_mem ρ v i hli

theorem colSurrogateClip_update_mem {j : Fin (2*m)} (hij : i ≠ j)
    (k : ℝ) (x : V n) :
    colSurrogateClip ρ (update v i x) k i j ∈ surrogateSpan ρ v i :=
  clipColumn_mem _ (colSurrogate_update_mem ρ v i hij k x)

end SYK.Tilt

end

/-!
## Finite error bound in the two-column variation

The remainder estimates enter before the small matrix entries are chosen.
The resulting bound applies to every ordered pair and hence to every
subsequent partition. The term involving X is retained.
-/


noncomputable section

namespace SYK.Tilt

open Finset
open scoped ComplexOrder

variable {m n : ℕ}

theorem active_card_le (j : Fin (2*m)) : Fintype.card (Active j) ≤ 2 ^ (2*m) := by
  refine (Fintype.card_subtype_le (fun s : Finset (Fin (2*m)) => j ∈ s ∧ Even s.card)).trans ?_
  rw [Fintype.card_finset, Fintype.card_fin]

variable (ρ : SpinMat n) (v : Fin (2*m) → V n) {i j : Fin (2*m)} {k : ℝ}

theorem abs_colAlpha_le (hv : Orthonormal ℝ v) (ht : ρ.trace = 1)
    (hk : 0 ≤ k) (j : Fin (2*m)) : |colAlpha ρ v k j| ≤ k := by
  have hx : 0 ≤ colVar ρ v j := sum_nonneg fun _ _ => sq_nonneg _
  have hd : 1 ≤ colMass ρ v + k * colVar ρ v j := by
    rw [colMass_split ρ v j]
    linarith [colFixed_one_le ρ v j hv ht, mul_nonneg hk hx]
  rw [colAlpha, abs_of_nonneg (div_nonneg hk (zero_le_one.trans hd))]
  exact div_le_self hk hd

theorem abs_colCoeff_le_one (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    (s : Finset (Fin (2*m))) : |colCoeff ρ v s| ≤ 1 := by
  obtain ⟨hh, hsq, _⟩ := gamma_orthonormal hv
  rw [colCoeff_eq ρ v hv]
  exact frameCoeff_abs_le_one ρ (gamma ∘ v) hρ ht hh hsq s

def colL (j : Fin (2*m)) (ℓ : Active j → ℝ) : ℝ :=
  ∑ s : Active j, colCoeff ρ v s.val * ℓ s

def colRemainder (i j : Fin (2*m)) (ℓ : Active j → ℝ) (Γ : V n → V n)
    (s : Active j) (x : V n) : V n :=
  colSlot ρ v i j s.val x - ℓ s • Γ x

theorem colRemainder_sum_le (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    (i j : Fin (2*m)) (ℓ : Active j → ℝ) (Γ : V n → V n)
    (g : V n) {ε : ℝ} (hε : 0 ≤ ε)
    (hr : ∀ s, ‖colRemainder ρ v i j ℓ Γ s g‖ ≤ ε) :
    ‖∑ s : Active j, colCoeff ρ v s.val • colRemainder ρ v i j ℓ Γ s g‖ ≤
      (2 : ℝ) ^ (2*m) * ε := by
  have hc : (Fintype.card (Active j) : ℝ) ≤ 2 ^ (2*m) := by exact_mod_cast active_card_le j
  calc
    _ ≤ ∑ s : Active j, ‖colCoeff ρ v s.val • colRemainder ρ v i j ℓ Γ s g‖ := norm_sum_le _ _
    _ ≤ ∑ _ : Active j, ε := by
      refine sum_le_sum fun s _ => ?_
      rw [norm_smul, Real.norm_eq_abs]
      exact (mul_le_mul_of_nonneg_right (abs_colCoeff_le_one ρ v hv hρ ht s.val)
        (norm_nonneg _)).trans (by rw [one_mul]; exact hr s)
    _ = (Fintype.card (Active j) : ℝ) * ε := by rw [sum_const, card_univ, nsmul_eq_mul]
    _ ≤ _ := mul_le_mul_of_nonneg_right hc hε

/-- A quantitative form of (17). With `k = 2*c`, take `T = 1 + k` using
the contraction estimate for the normalized column quadratic form. -/
theorem colSurrogate_error (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef)
    (ht : ρ.trace = 1) (hk : 0 ≤ k) (hij : i ≠ j)
    (ℓ : Active j → ℝ) (Γ : V n → V n)
    {T ε : ℝ} (hg : ‖colError ρ v k i‖ ≤ T) (hΓ : ‖Γ (colError ρ v k i)‖ ≤ T)
    (hε : 0 ≤ ε) (hr : ∀ s, ‖colRemainder ρ v i j ℓ Γ s (colError ρ v k i)‖ ≤ ε) :
    ‖colPred ρ v k j - colSurrogate ρ v k i j‖ ≤
      k * T * (|colL ρ v j ℓ| + |colX ρ v i j|) + k * (2 : ℝ) ^ (2*m) * ε := by
  let g := colError ρ v k i
  let L := colL ρ v j ℓ
  let X := colX ρ v i j
  let r := ∑ s : Active j, colCoeff ρ v s.val • colRemainder ρ v i j ℓ Γ s g
  have hmain : ‖L • Γ g - X • g‖ ≤ (|L| + |X|) * T := by
    refine (norm_sub_le _ _).trans ?_
    rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs, add_mul]
    exact add_le_add (mul_le_mul_of_nonneg_left hΓ (abs_nonneg _))
      (mul_le_mul_of_nonneg_left hg (abs_nonneg _))
  have hrest : ‖r‖ ≤ (2 : ℝ) ^ (2*m) * ε :=
    colRemainder_sum_le ρ v hv hρ ht i j ℓ Γ g hε hr
  rw [colPred_sub_surrogate ρ v k hij ℓ Γ, norm_smul, Real.norm_eq_abs]
  change |colAlpha ρ v k j| * ‖L • Γ g - X • g + r‖ ≤
    k * T * (|L| + |X|) + k * (2 : ℝ) ^ (2*m) * ε
  calc
    _ ≤ k * ((|L| + |X|) * T + (2 : ℝ) ^ (2*m) * ε) :=
      mul_le_mul (abs_colAlpha_le ρ v hv ht hk j)
        ((norm_add_le _ _).trans (add_le_add hmain hrest)) (norm_nonneg _) hk
    _ = _ := by ring

/-- Testable version of the estimate with a bounded surrogate. -/
theorem colSurrogateClip_error (hv : Orthonormal ℝ v) (hρ : ρ.PosSemidef)
    (ht : ρ.trace = 1) (hk : 0 ≤ k) (hij : i ≠ j)
    (ℓ : Active j → ℝ) (Γ : V n → V n)
    {T ε : ℝ} (hg : ‖colError ρ v k i‖ ≤ T) (hΓ : ‖Γ (colError ρ v k i)‖ ≤ T)
    (hε : 0 ≤ ε) (hr : ∀ s, ‖colRemainder ρ v i j ℓ Γ s (colError ρ v k i)‖ ≤ ε)
    (hb : ‖colPred ρ v k j‖ ≤ 2) :
    ‖colPred ρ v k j - colSurrogateClip ρ v k i j‖ ≤
      k * T * (|colL ρ v j ℓ| + |colX ρ v i j|) + k * (2 : ℝ) ^ (2*m) * ε :=
  (norm_sub_clipColumn_le hb _).trans
    (colSurrogate_error ρ v hv hρ ht hk hij ℓ Γ hg hΓ hε hr)

end SYK.Tilt

end

/-!
## Measurable tests on the original space of column tuples

The cutoff and all substitutions are measurable on the whole space. Their
probability estimates are used only for orthonormal tuples.
-/


noncomputable section

namespace SYK.Tilt

open Function MeasureTheory Finset
open scoped ComplexOrder RealInnerProductSpace

variable {m n : ℕ} (ρ : Density n) (k : ℝ) (i j : Fin (2*m))

theorem measurable_colX :
    Measurable fun v : Fin (2*m) → V n => colX ρ.val v i j :=
  ((continuous_apply i).inner (continuous_colH ρ.val j ρ.property.1 ρ.property.2)).measurable

theorem measurable_colSurrogate :
    Measurable fun v : Fin (2*m) → V n => colSurrogate ρ.val v k i j := by
  let u := fun v : Fin (2*m) → V n => update v i (colPred ρ.val v k i)
  have hu : Measurable u := by
    refine Measurable.of_eval fun l => ?_
    by_cases hl : l = i
    · subst l
      simp only [u, update_self]
      exact measurable_colPred _ i ρ.property.1 ρ.property.2 k
    · simp only [u, update_of_ne hl]
      exact measurable_pi_apply _
  have ha : Measurable fun v : Fin (2*m) → V n => colAlpha ρ.val v k j :=
    measurable_const.div ((continuous_colMass ρ.val ρ.property.1 ρ.property.2).measurable.add
      (measurable_const.mul (continuous_colVar ρ.val j ρ.property.1 ρ.property.2).measurable))
  have h1 : Measurable fun v : Fin (2*m) → V n =>
      ∑ s : Active j, colCoeff ρ.val v s.val • colRep ρ.val (u v) j s.val := by
    refine Finset.measurable_sum _ fun s _ => ?_
    exact (continuous_colCoeff ρ.val ρ.property.1 ρ.property.2 s.val).measurable.smul
      ((continuous_colRep ρ.val j ρ.property.1 ρ.property.2 s.val).measurable.comp hu)
  have h2 : Measurable fun v : Fin (2*m) → V n =>
      ∑ l ∈ univ.erase j, colX ρ.val v l j • u v l := by
    refine Finset.measurable_sum _ fun l _ => ?_
    exact (measurable_colX ρ l j).smul ((measurable_pi_apply l).comp hu)
  exact ha.smul (h1.sub h2)

theorem measurable_colSurrogateClip :
    Measurable fun v : Fin (2*m) → V n => colSurrogateClip ρ.val v k i j := by
  have hp := measurable_colSurrogate ρ k i j
  exact Measurable.ite (measurableSet_le hp.norm measurable_const) hp measurable_const

def colProbe (A : SpinMat n) (v : Fin (2*m) → V n) (k : ℝ)
    (i : Fin (2*m)) (s J : Finset (Fin (2*m))) : ℂ :=
  rawFrameCoeff A
    (gamma ∘ residualColumns v (colPred A v k) (colSurrogateClip A v k i) i J) s

theorem continuous_rawGamma (s : Finset (Fin (2*m))) :
    Continuous fun v : Fin (2*m) → V n => rawFrameCoeff ρ.val (gamma ∘ v) s := by
  by_cases he : Even s.card
  · simp only [rawFrameCoeff, ite_eq_left he]
    have hw := continuous_wordOf (β := fun v : Fin (2*m) → V n => gamma ∘ v)
      (fun l => continuous_gamma.comp (continuous_apply l)) s
    exact continuous_const.mul (continuous_const.matrix_mul hw).matrix_trace
  · simp only [rawFrameCoeff, ite_eq_right he]
    exact continuous_const

theorem measurable_colProbe (s J : Finset (Fin (2*m))) :
    Measurable fun v : Fin (2*m) → V n => colProbe ρ.val v k i s J := by
  let y := fun v : Fin (2*m) → V n =>
    residualColumns v (colPred ρ.val v k) (colSurrogateClip ρ.val v k i) i J
  have hy : Measurable y := by
    refine Measurable.of_eval fun l => ?_
    by_cases hl : l = i
    · subst l
      simp only [y, residualColumns, update_self]
      exact measurable_colResidual ρ k i
    · simp only [y, residualColumns, update_of_ne hl]
      by_cases hJ : l ∈ J
      · simp only [changeColumns_at hJ]
        exact measurable_colSurrogateClip ρ k i l
      · simp only [changeColumns_outside hJ]
        exact measurable_pi_apply _
  exact (continuous_rawGamma ρ s).measurable.comp hy

theorem colProbe_update (A : SpinMat n) (v : Fin (2*m) → V n)
    (x : V n) (s J : Finset (Fin (2*m))) :
    colProbe A (update v i x) k i s J =
      rawFrameCoeff A (gamma ∘ update
        (changeColumns v (colSurrogateClip A (update v i x) k i) J)
        i (colResidual A (update v i x) k i)) s := by
  let b := colPred A (update v i x) k
  let r := colSurrogateClip A (update v i x) k i
  have he : residualColumns (update v i x) b r i J =
      update (changeColumns v r J) i (colResidual A (update v i x) k i) := by
    funext l
    by_cases hl : l = i
    · subst l
      simp [residualColumns, colResidual, b]
    · simp [residualColumns, changeColumns, hl]
  unfold colProbe
  rw [he]

end SYK.Tilt

end

/-!
## Adaptive residual tests on the actual Haar frame

The bounded surrogate takes values in a fixed low-rank subspace on each
fibre. The same dimension bound works on every fibre, without choosing
measurable spanning vectors across fibres.
-/


noncomputable section

namespace SYK.Tilt

open Function MeasureTheory Finset
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

variable {m n : ℕ} {X : Fin (2*m) → V n} {i : Fin (2*m)}
    {ρ : Density n} {R : Frame n} {c ε : ℝ} {s J : Finset (Fin (2*m))}

/-- Uniform in the density matrix and the number of ambient modes. -/
def probeCost (m : ℕ) (ε : ℝ) : ℝ :=
  adaptiveCost (surrogateRank m) 4 ^ (2*m) *
    (2 * ((4 : ℝ) ^ (2*m)) ^ 2) / ε ^ 2

theorem probeCost_nonneg (m : ℕ) (ε : ℝ) : 0 ≤ probeCost m ε := by
  unfold probeCost adaptiveCost
  positivity

theorem Fibre.colProbe_tail (B : Fibre X i ρ R)
    (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X) (hc : 0 ≤ c) (hε : 0 < ε)
    (hi : i ∈ s) (hJ : J ⊆ s) (hiJ : i ∉ J) :
    (B.law hX c).real {g | ε <
      ‖colProbe ρ.val (insertColumn X i R (draw X i hX g)) (2*c) i s J‖} ≤
        probeCost m ε * columnCost m n c := by
  let ν := B.law hX c
  letI : IsProbabilityMeasure ν := B.probability hX c
  let v := R ∘ X
  let u := fun g => insertColumn X i R (draw X i hX g)
  let r := fun g => colSurrogateClip ρ.val (u g) (2*c) i
  let G := fun g => colResidual ρ.val (u g) (2*c) i
  let K := surrogateSpan ρ.val v i
  have hg : ColumnSecondMoment ν G (columnCost m n c) := B.residual_moment hm hmn hX hc
  have hr (g : Aux X i) (j : Fin (2*m)) (hj : j ∈ J) : r g j ∈ K ∧ ‖r g j‖ ≤ 4 := by
    have hij : i ≠ j := fun e => hiJ (e.symm ▸ hj)
    exact ⟨colSurrogateClip_update_mem ρ.val v i hij (2*c) (R (draw X i hX g)),
      norm_clipColumn_le _⟩
  have hv (l : Fin (2*m)) : ‖v l‖ ≤ 4 := by
    rw [show ‖v l‖ = 1 from (hX.comp_linearIsometryEquiv R).1 l]
    norm_num
  have h := adaptive_residual_tail ρ.val (gammaLin n) ρ.property.1 ρ.property.2
    gamma_scaled_isometry (by norm_num : (1:ℝ) ≤ 4) hi K
    (finrank_surrogateSpan ρ.val v i) hg (columnCost_nonneg hc) r J hJ hiJ hr v hv ε hε
  have he (g : Aux X i) : colProbe ρ.val (u g) (2*c) i s J =
      residualWord ρ.val (gammaLin n) s i G r J v g :=
    colProbe_update (2*c) i ρ.val v (R (draw X i hX g)) s J
  change ν.real {g | ε < ‖colProbe ρ.val (u g) (2*c) i s J‖} ≤ _
  simp_rw [he]
  refine h.trans ?_
  rw [Fintype.card_fin]
  have hcost : 1 ≤ adaptiveCost (surrogateRank m) 4 := by
    have ht : 1 ≤ (surrogateRank m : ℝ) + 1 := le_add_of_nonneg_left (Nat.cast_nonneg _)
    exact one_le_mul_of_one_le_of_one_le ht
      (one_le_pow₀ (one_le_mul_of_one_le_of_one_le ht (by norm_num)))
  have hcard : J.card ≤ 2*m := (card_le_univ J).trans_eq (Fintype.card_fin _)
  have hκ := columnCost_nonneg (m := m) (n := n) hc
  calc
    _ ≤ adaptiveCost (surrogateRank m) 4 ^ (2*m) *
        (2 * columnCost m n c * ((4 : ℝ) ^ (2*m)) ^ 2) / ε ^ 2 :=
      div_le_div_of_nonneg_right
        (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ hcost hcard) (by positivity))
        (sq_nonneg _)
    _ = probeCost m ε * columnCost m n c := by unfold probeCost; ring

/-- Equation (19) for the bounded surrogate under the actual tilted law.
Each set of earlier columns can be tested before a sample-dependent split. -/
theorem colProbe_tail (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X)
    (ρ : Density n) (hc : 0 ≤ c) (hε : 0 < ε)
    (hi : i ∈ s) (hJ : J ⊆ s) (hiJ : i ∉ J) :
    (frameTilt X ρ c).real {R | ε < ‖colProbe ρ.val (R ∘ X) (2*c) i s J‖} ≤
      probeCost m ε * columnCost m n c := by
  let S : Set (Fin (2*m) → V n) := {v | ε < ‖colProbe ρ.val v (2*c) i s J‖}
  have hS : MeasurableSet S := measurableSet_lt measurable_const
    (measurable_colProbe ρ (2*c) i s J).norm
  exact tilted_column_event X i ρ hm hmn hX c hS
    (fun _ B => B.colProbe_tail hm hmn hX hc hε hi hJ hiJ)

end SYK.Tilt
