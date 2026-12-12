module

public import SYK.PairOne
public import SYK.Vacuum
public import SYK.Purity
public import SYK.MomentWitness

/-!
# The Haar purity lower rate of one vacuum mode

The lower event is an interval of fixed positive width for a spherical
coordinate. Its two ends are chosen after the threshold but before the
dimension or the random frame.
-/

@[expose] public section
noncomputable section

open MeasureTheory Filter Real
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

namespace Pair

/-- The embedded coordinate family used by the Atlas reduction. -/
def input {m n : ℕ} (h : m ≤ n) (i : Fin (2*m)) : V n :=
  EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 h)) 1

theorem input_orthonormal {m n : ℕ} (h : m ≤ n) : Orthonormal ℝ (input h) :=
  EuclideanSpace.orthonormal_single.comp
    (fun i : Fin (2*m) ↦ i.castLE (Nat.mul_le_mul_left 2 h))
    (fun _ _ e ↦ Fin.castLE_inj.mp e)

theorem input_dimension (n : ℕ) : Module.finrank ℝ (V n) = 2 * n := by
  exact (finrank_euclideanSpace (𝕜 := ℝ) (ι := Fin (2*n))).trans (Fintype.card_fin _)

def vacuumState (n : ℕ) : Density n :=
  ⟨vacuumDensity n, vacuumDensity_posSemidef n, vacuumDensity_trace n⟩

theorem vacuum_formula {m n : ℕ} (h : m ≤ n) (R : Frame n) :
    samplePurity m n (vacuumState n) R =
      ∑ s, frameCoeff (vacuumDensity n) (fun i ↦ gamma (R (input h i))) s ^ 2 := by
  exact congrFun (samplePurity_of_le h (vacuumState n)) R

theorem margin {t a : ℝ} (ht : 1 < t) (hta : t < a) (ha : a < 2) :
    ∃ b s : ℝ, 0 < b ∧ b < s ∧ s < 1 ∧ t < 1+b^2 ∧ 1-s^2 = 2-a := by
  obtain ⟨z, hz, hz'⟩ := exists_between hta
  have h1 : 0 < z - 1 := sub_pos.mpr (ht.trans hz)
  have h2 : 0 < a - 1 := sub_pos.mpr (ht.trans hta)
  exact ⟨√(z-1), √(a-1), sqrt_pos.mpr h1,
    sqrt_lt_sqrt h1.le (sub_lt_sub_right hz' _),
    (Real.sqrt_lt' zero_lt_one).mpr (by linarith),
    by rw [sq_sqrt h1.le]; linarith, by rw [sq_sqrt h2.le]; ring⟩

end Pair

theorem one_purity_lower {t : ℝ} (ht : 1 < t) (ht' : t < 2) :
    PurityWitnessLower frameLaw (samplePurity 1) (fun n ↦ 2 * (n : ℝ)) 1 atTop t := by
  apply purityWitnessLower_of_base _ _ _ ht ht'
  intro a hta ha
  obtain ⟨b, s, hb, hbs, hs, htb, he⟩ := Pair.margin ht hta ha
  refine ⟨(s^2-b^2)/2, by nlinarith, ?_⟩
  filter_upwards [eventually_ge_atTop 2] with n hn
  have h : 1 ≤ n := by omega
  let X : Fin 2 → V n := Pair.input h
  have hx : Orthonormal ℝ X := Pair.input_orthonormal h
  have hu := hx.1 0
  have hv := hx.1 1
  have huv := hx.2 (by decide : (0 : Fin 2) ≠ 1)
  have hm := Pair.one_pair hn (Pair.input_dimension n) (vacuumDirection n)
    vacuumDirection_orthogonal hu hv huv hb hbs hs
  refine ⟨Pair.vacuumState n, ?_⟩
  rw [one_mul, ← he]
  refine hm.trans (measureReal_mono ?_)
  intro R hR
  change b ≤ |⟪vacuumDirection n (R (X 0)), R (X 1)⟫| at hR
  change t^1 < samplePurity 1 n (Pair.vacuumState n) R
  rw [pow_one, Pair.vacuum_formula h]
  have hsq := pow_le_pow_left₀ hb.le hR 2
  rw [sq_abs] at hsq
  have hvac := vacuum_one_purity (fun i ↦ R (X i)) (hx.comp_linearIsometryEquiv R)
  exact (htb.trans_le (add_le_add le_rfl hsq)).trans_eq hvac.symm

end SYK
