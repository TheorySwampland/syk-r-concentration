module

public import SYK.RotationMinor
public import SYK.RotationQuartic

/-!
# Identification with the fourth exterior power

Rows and columns are increasing Majorana quartets, numbered from zero.
Column `b` is the coefficient vector of the rotated product on support `b`.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix Classical

namespace SYK

variable {n : ℕ}

theorem gammaProd_four (v : Fin 4 → V n) :
    gammaProd v = gamma (v 0) * gamma (v 1) * gamma (v 2) * gamma (v 3) := by
  rw [gammaProd_succ, gammaProd_succ, gammaProd_succ, gammaProd_succ, gammaProd_zero,
    mul_one, mul_assoc, mul_assoc] <;> rfl

theorem gammaProd_quartet (a : Quartet n) :
    gammaProd (fun i : Fin 4 => (EuclideanSpace.single (a.val i) 1 : V n)) =
      quartetProduct a := by
  rw [gammaProd_four]
  simp only [gamma_single, quartetProduct]

theorem gammaProd_rotatedQuartet (R : V n ≃ₗᵢ[ℝ] V n) (b : Quartet n) :
    gammaProd (fun j : Fin 4 => rotatedBasis R (b.val j)) = rotatedQuartet R b := by
  exact gammaProd_four (fun j : Fin 4 => rotatedBasis R (b.val j))

/-- The actual entries of the exterior representation, including signs. -/
theorem quarticEntry_eq_det (R : V n ≃ₗᵢ[ℝ] V n) (a b : Quartet n) :
    quarticEntry R a b =
      (Matrix.of fun i j : Fin 4 => R (EuclideanSpace.single (b.val j) 1) (a.val i)).det := by
  let v : Fin 4 → V n := fun i => EuclideanSpace.single (a.val i) 1
  let w : Fin 4 → V n := fun j => rotatedBasis R (b.val j)
  let M := Matrix.of fun i j : Fin 4 => R (EuclideanSpace.single (b.val j) 1) (a.val i)
  have hv : Pairwise (fun i j => inner ℝ (v i) (v j) = 0) := by
    intro i j hij
    have ho : Orthonormal ℝ (fun t : Fin (2 * n) => (EuclideanSpace.single t 1 : V n)) :=
      EuclideanSpace.orthonormal_single
    exact ho.2 (a.property.injective.ne hij)
  have hm : (Matrix.of fun i j => (inner ℝ (v i) (w j) : ℂ)) =
      Complex.ofRealHom.mapMatrix M := by
    apply Matrix.ext
    intro i j
    change (inner ℝ (v i) (w j) : ℂ) = (M i j : ℂ)
    simp [v, w, M, rotatedBasis_apply, EuclideanSpace.inner_single_left]
  have ht := trace_gammaProd_det v w hv
  have ht₁ : gammaProd v = quartetProduct a := gammaProd_quartet a
  have ht₂ : gammaProd w = rotatedQuartet R b := gammaProd_rotatedQuartet R b
  rw [ht₁, ht₂, (quartetProduct_hermitian a).eq, card_spin, Nat.cast_pow, Nat.cast_ofNat,
    hm, ← RingHom.map_det] at ht
  apply Complex.ofReal_injective
  rw [quarticEntry_cast, ht, mul_div_cancel_left₀ _ (pow_ne_zero n (two_ne_zero : (2 : ℂ) ≠ 0))] <;> rfl

/-- On the increasing-quartet coordinates, the Clifford action is exactly
the sum against the signed minors. There is no multiplicity factor. -/
theorem couplingRotation_eq_exterior (R : V n ≃ₗᵢ[ℝ] V n) (J : Quartet n → ℝ)
    (a : Quartet n) :
    couplingRotation R J a =
      ∑ b : Quartet n,
        (Matrix.of fun i j : Fin 4 => R (EuclideanSpace.single (b.val j) 1) (a.val i)).det *
          J b := by
  unfold couplingRotation
  exact Finset.sum_congr rfl fun b _ => by rw [quarticEntry_eq_det, mul_comm]

end SYK
