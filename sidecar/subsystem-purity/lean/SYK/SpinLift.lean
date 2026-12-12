module

public import SYK.Rotation
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Analysis.Normed.Module.Normalize

/-!
# Orthogonal transformations on Atlas spinors

The lift is existential. No statement about a particular phase or a measurable
choice of the lift is required. Each hyperplane reflection is obtained by
multiplying a unit Majorana by parity. The parity sign of the lift is the
determinant of the real transformation.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK Submodule
open scoped Matrix InnerProductSpace

namespace SYK

variable {n : ℕ}

/-- A unit Majorana implements reflection in the line it spans. -/
theorem gamma_reflection {u : V n} (hu : ‖u‖ = 1) (v : V n) :
    gamma u * gamma v = gamma ((ℝ ∙ u).reflection v) * gamma u := by
  rw [reflection_singleton_apply, hu, RCLike.ofReal_one, one_pow, div_one, two_smul ℕ, gamma_sub,
    gamma_add, gamma_smul, sub_mul, add_mul, smul_mul_assoc, gamma_sq_one hu]
  apply eq_sub_of_add_eq
  rw [gamma_car, two_mul, add_smul]

/-- Composing the line reflection with parity gives the hyperplane reflection. -/
theorem parity_gamma_reflection {u : V n} (hu : ‖u‖ = 1) (v : V n) :
    (parity n * gamma u) * gamma v =
      gamma ((ℝ ∙ u)ᗮ.reflection v) * (parity n * gamma u) := by
  rw [mul_assoc, gamma_reflection hu, ← mul_assoc, parity_gamma,
    reflection_orthogonal_apply, gamma_neg, neg_mul, neg_mul, mul_assoc]

/-- A lift intertwines every Majorana and transports parity with the
orientation sign. -/
structure IsPinLift (R : V n ≃ₗᵢ[ℝ] V n) (U : Matrix (Spin n) (Spin n) ℂ) : Prop where
  unitary : U ∈ Matrix.unitaryGroup (Spin n) ℂ
  parity_eq : U * parity n = LinearMap.det R.toLinearMap • (parity n * U)
  intertwine : ∀ v : V n, U * gamma v = gamma (R v) * U

namespace IsPinLift

variable {R S : V n ≃ₗᵢ[ℝ] V n}
variable {U W : Matrix (Spin n) (Spin n) ℂ}

theorem one (n : ℕ) : IsPinLift (n := n) 1 1 := by
  refine ⟨(Matrix.unitaryGroup _ _).one_mem, ?_, ?_⟩
  · change 1 * parity n = LinearMap.det (LinearMap.id : V n →ₗ[ℝ] V n) • (parity n * 1)
    rw [LinearMap.det_id, one_smul, one_mul, mul_one]
  · intro v
    change 1 * gamma v = gamma v * 1
    rw [one_mul, mul_one]

theorem mul (h : IsPinLift R U) (k : IsPinLift S W) : IsPinLift (R * S) (U * W) := by
  refine ⟨(Matrix.unitaryGroup _ _).mul_mem h.unitary k.unitary, ?_, ?_⟩
  · have hdet : LinearMap.det (R * S).toLinearMap =
        LinearMap.det R.toLinearMap * LinearMap.det S.toLinearMap :=
      LinearMap.det_comp R.toLinearMap S.toLinearMap
    rw [mul_assoc, k.parity_eq, mul_smul_comm, ← mul_assoc U, h.parity_eq,
      smul_mul_assoc, mul_assoc, smul_smul, hdet, mul_comm (LinearMap.det S.toLinearMap)]
  · intro v
    change U * W * gamma v = gamma (R (S v)) * (U * W)
    rw [mul_assoc, k.intertwine, ← mul_assoc, h.intertwine, mul_assoc]

theorem reflection {u : V n} (hu : ‖u‖ = 1) :
    IsPinLift (ℝ ∙ u)ᗮ.reflection (parity n * gamma u) := by
  refine ⟨(Matrix.unitaryGroup _ _).mul_mem (parity_unitary n) (gamma_unitary hu),
    ?_, parity_gamma_reflection hu⟩
  have hne : u ≠ 0 := norm_ne_zero_iff.mp (hu.trans_ne one_ne_zero)
  rw [det_reflection, orthogonal_orthogonal, finrank_span_singleton hne,
    pow_one, neg_one_smul, ← mul_assoc (parity n) (parity n), parity_mul_self, one_mul,
    parity_gamma u, neg_mul, mul_assoc, parity_mul_self, mul_one]

theorem conjugate (h : IsPinLift R U) (v : V n) : U * gamma v * Uᴴ = gamma (R v) := by
  have hU : U * Uᴴ = 1 := Unitary.mul_star_self_of_mem h.unitary
  rw [h.intertwine, mul_assoc, hU, mul_one]

theorem conjugate_parity (h : IsPinLift R U) :
    U * parity n * Uᴴ = LinearMap.det R.toLinearMap • parity n := by
  have hU : U * Uᴴ = 1 := Unitary.mul_star_self_of_mem h.unitary
  rw [h.parity_eq, smul_mul_assoc, mul_assoc, hU, mul_one]

theorem commute_parity (h : IsPinLift R U) (hR : LinearMap.det R.toLinearMap = 1) :
    U * parity n = parity n * U := by rw [h.parity_eq, hR, one_smul]

end IsPinLift

/-- A reflection in the zero vector is the identity, as needed when using
mathlib's decomposition which permits zero normals. -/
theorem reflection_has_pin_lift (u : V n) :
    ∃ U, IsPinLift (ℝ ∙ u)ᗮ.reflection U := by
  by_cases hu : u = 0
  · have he : (ℝ ∙ u)ᗮ.reflection = 1 := by
      apply LinearIsometryEquiv.ext
      intro v
      apply reflection_mem_subspace_eq_self
      rw [span_singleton_eq_bot.mpr hu, bot_orthogonal_eq_top]
      exact mem_top
    rw [he]
    exact ⟨1, IsPinLift.one n⟩
  · have hs : ℝ ∙ NormedSpace.normalize u = ℝ ∙ u :=
      span_singleton_smul_eq (isUnit_iff_ne_zero.mpr (inv_ne_zero (norm_ne_zero_iff.mpr hu))) u
    have he : (ℝ ∙ NormedSpace.normalize u)ᗮ.reflection = (ℝ ∙ u)ᗮ.reflection :=
      congrArg (fun K : Submodule ℝ (V n) => Kᗮ.reflection) hs
    rw [← he]
    exact ⟨_, IsPinLift.reflection (NormedSpace.norm_normalize hu)⟩

/-- Any real orthogonal transformation has a lift on the Atlas spinor space. -/
theorem exists_pin_lift (R : V n ≃ₗᵢ[ℝ] V n) : ∃ U, IsPinLift R U := by
  obtain ⟨l, hlen, rfl⟩ := R.reflections_generate_dim
  clear hlen
  induction l with
  | nil =>
    rw [List.map_nil, List.prod_nil]
    exact ⟨1, IsPinLift.one n⟩
  | cons u l ih =>
    rw [List.map_cons, List.prod_cons]
    obtain ⟨U, hU⟩ := reflection_has_pin_lift u
    obtain ⟨W, hW⟩ := ih
    exact ⟨U * W, hU.mul hW⟩

/-- Orientation-preserving transformations admit a parity-preserving lift.
All directions are implemented by the same unitary. -/
theorem exists_spin_lift (R : V n ≃ₗᵢ[ℝ] V n) (hR : LinearMap.det R.toLinearMap = 1) :
    ∃ U : Matrix (Spin n) (Spin n) ℂ, U ∈ Matrix.unitaryGroup (Spin n) ℂ ∧
      U * parity n = parity n * U ∧ ∀ v, U * gamma v * Uᴴ = gamma (R v) := by
  obtain ⟨U, hU⟩ := exists_pin_lift R
  exact ⟨U, hU.unitary, hU.commute_parity hR, hU.conjugate⟩

end SYK
