module

public import SYK.SurrogateMeasurable
public import SYK.SurrogateSpan
public import SYK.AdaptiveTest
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Adaptive residual tests on the actual Haar frame

The bounded surrogate takes values in a fixed low-rank subspace on each
fibre. The same dimension bound works on every fibre, without choosing
measurable spanning vectors across fibres.
-/

@[expose] public section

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
    (finrank_surrogateSpan ρ.val v i) hg (columnCost_nonneg hc) r J hJ hiJ v hv ε hε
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
