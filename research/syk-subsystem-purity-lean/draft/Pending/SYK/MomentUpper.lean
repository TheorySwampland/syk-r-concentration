module

public import SYK.MomentCoordinates
public import SYK.MomentQuadraticState

/-! # Equivalence of the variance predicate with the upper-triangle convention -/

@[expose] public section

noncomputable section

namespace SYK.Quadratic

theorem good_iff_upper {n : ℕ} (ρ : Density n) :
    Good n ρ ↔ ∀ U : Upper n, upperSq n U ≤ 1 →
      Measurement.variance ρ.val (upperQuadratic n U) ≤ (2*(n:ℝ))^(-(1/8:ℝ)) := by
  constructor
  · intro h U hU
    have hnorm : ‖liftUpper n U‖ ≤ 1 := by
      rw [← sq_le_sq₀ (norm_nonneg _) zero_le_one, one_pow, liftUpper_isometric]
      exact hU
    rw [← quadratic_liftUpper U]
    exact h _ hnorm
  · intro h B hB
    rw [quadratic_eq_upper]
    exact h _ ((project_contracts B).trans
      ((pow_le_pow_left₀ (norm_nonneg B) hB 2).trans_eq (one_pow _)))

end SYK.Quadratic
