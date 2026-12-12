module

public import SYK.FixedProbeTail
public import SYK.ParsevalGradient
public import SYK.TiltPairL

/-!
# Reading the two entries tested on the compact matrix set
-/

@[expose] public section

noncomputable section

namespace SYK.Tilt

variable {m n : ℕ}

/-- The two entries are in opposite orders. The first comes from replacing
one argument in a Riesz vector and the second from its projection. -/
theorem pairPenalty_eq (ρ : Density n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) :
    pairPenalty ρ v i j =
      |contractionL ρ.val (gamma ∘ v) j i| + |contractionX ρ.val (gamma ∘ v) i j| := by
  rw [pairPenalty, colL_eq_contractionL ρ.val hv i j, colX,
    colH_inner_flip ρ.val hv j i]

end SYK.Tilt
