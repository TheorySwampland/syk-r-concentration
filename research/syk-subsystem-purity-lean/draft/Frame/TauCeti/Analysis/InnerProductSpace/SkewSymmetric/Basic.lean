/-
Copyright (c) 2026 The Tau Ceti contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: The Tau Ceti contributors
-/
module

public import Mathlib.Analysis.InnerProductSpace.PiL2

/-! Local excerpt of TauCeti e0c9948. Only the scalar identities used by NormalForm are retained. -/

public section

open Module
open scoped InnerProductSpace

namespace TauCeti

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A skew-symmetric map on a real inner product space sends every vector to an orthogonal vector:
`⟪f x, x⟫ = 0`. -/
theorem inner_apply_self_eq_zero_of_skew {f : E → E}
    (hf : ∀ x y, ⟪f x, y⟫_ℝ = -⟪x, f y⟫_ℝ) (x : E) :
    ⟪f x, x⟫_ℝ = 0 := by
  have h₁ := hf x x
  have h₂ := real_inner_comm x (f x)
  linarith

/-- A skew-symmetric map on a real inner product space satisfies `⟪x, f x⟫ = 0`. -/
theorem inner_self_apply_eq_zero_of_skew {f : E → E}
    (hf : ∀ x y, ⟪f x, y⟫_ℝ = -⟪x, f y⟫_ℝ) (x : E) :
    ⟪x, f x⟫_ℝ = 0 := by
  rw [real_inner_comm, inner_apply_self_eq_zero_of_skew hf]

/-- A skew-symmetric map on a real inner product space is homogeneous: `f (c • y) = c • f y`. -/
theorem apply_smul_of_skew {f : E → E}
    (hf : ∀ x y, ⟪f x, y⟫_ℝ = -⟪x, f y⟫_ℝ) (c : ℝ) (y : E) :
    f (c • y) = c • f y :=
  ext_inner_right ℝ fun z ↦ by rw [hf, real_inner_smul_left, real_inner_smul_left, hf, mul_neg]

/-- For a skew-symmetric map `f` on a real inner product space, `f x` lies in `(ℝ ∙ x)ᗮ`. -/
theorem mem_orthogonal_span_singleton_of_skew {f : E → E}
    (hf : ∀ x y, ⟪f x, y⟫_ℝ = -⟪x, f y⟫_ℝ) (x : E) :
    f x ∈ (ℝ ∙ x)ᗮ :=
  Submodule.mem_orthogonal_singleton_iff_inner_right.mpr (inner_self_apply_eq_zero_of_skew hf x)

/-- For a skew-symmetric map `f` on a real inner product space, `‖f x‖ ^ 2 = -⟪x, f (f x)⟫`. -/
theorem norm_sq_apply_of_skew {f : E → E}
    (hf : ∀ x y, ⟪f x, y⟫_ℝ = -⟪x, f y⟫_ℝ) (x : E) :
    ‖f x‖ ^ 2 = -⟪x, f (f x)⟫_ℝ := by
  rw [← real_inner_self_eq_norm_sq, hf]


end TauCeti
