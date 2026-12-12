module

public import SYK.VacuumOne
public import SYK.Purity
public import SYK.MomentLimit

/-! # A finite-dimensional maximizer for one subsystem mode -/

@[expose] public section
noncomputable section

open MeasureTheory
open scoped TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

/-- The supremum of the one-mode Haar probability over all input density
matrices equals the probability of the fixed positive-parity vacuum. -/
theorem vacuum_attains_one_purity (n : ℕ) (hn : 1 ≤ n) (r : ℝ) :
    supPurityProbability (frameLaw n) (samplePurity 1 n) r =
      (frameLaw n).real {R | r < rotatedPurity hn (vacuumDensity n) R} := by
  let X := fun i : Fin (2*1) =>
    (EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 hn)) 1 : V n)
  have hX : Orthonormal ℝ X :=
    EuclideanSpace.orthonormal_single.comp
      (fun i : Fin (2*1) => i.castLE (Nat.mul_le_mul_left 2 hn))
      (fun _ _ e => Fin.castLE_inj.mp e)
  unfold supPurityProbability
  apply IsGreatest.csSup_eq
  constructor
  · refine ⟨⟨vacuumDensity n, vacuumDensity_posSemidef n, vacuumDensity_trace n⟩, ?_⟩
    dsimp only
    rw [samplePurity_of_le hn]
  · rintro _ ⟨ρ, rfl⟩
    dsimp only
    rw [samplePurity_of_le hn]
    exact vacuum_one_domination ρ.val ρ.property.1 ρ.property.2 X hX r

end SYK
