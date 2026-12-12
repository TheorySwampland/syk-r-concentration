module

public import SYK.ColumnSurrogate
public import SYK.AtlasReplacement
public import SYK.TiltBound
public import SYK.ParsevalLift

/-!
# Measurable tests on the original space of column tuples

The cutoff and all substitutions are measurable on the whole space. Their
probability estimates are used only for orthonormal tuples.
-/

@[expose] public section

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
