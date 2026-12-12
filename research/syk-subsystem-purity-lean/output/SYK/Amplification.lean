module

public import SYK.AmplificationCore
public import SYK.TwoCopy
public import SYK.Rotation

/-!
# Two-copy stability for Atlas Majorana directions
-/

@[expose] public section

noncomputable section

namespace SYK

open ResearchAtlas.Foundation.SYK
open scoped Matrix ComplexOrder
open Finset

variable {m : ℕ} {ι : Type*} [Fintype ι] [LinearOrder ι]
variable {n p : ℕ}

/-- Nonorthogonal two-copy inequality directly for real directions in
the Atlas Jordan–Wigner representation, without normalization. -/
theorem twoCopy_gamma_raw_le (ρ : Matrix (Spin n) (Spin n) ℂ)
    (σ : Matrix (Spin p) (Spin p) ℂ) (v : ι → V n) (w : ι → V p)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1) (hσ : σ.PosSemidef) (hσ₁ : σ.trace = 1) :
    ∑ s : Finset ι, (rawFrameCoeff ρ (gamma ∘ v) s * rawFrameCoeff σ (gamma ∘ w) s).re ≤
      ∏ i, Real.sqrt (1 + ‖v i‖ ^ 2 * ‖w i‖ ^ 2) := by
  simpa only [one_pow, one_mul, prod_const_one, mul_one] using
    twoCopy_raw_weighted_le ρ σ (gamma ∘ v) (gamma ∘ w) (fun _ => 1)
      (fun i => ‖v i‖ ^ 2) (fun i => ‖w i‖ ^ 2) hρ hρ₁ hσ hσ₁
      (fun i => gamma_hermitian (v i)) (fun i => gamma_hermitian (w i))
      (fun _ => sq_nonneg _) (fun _ => sq_nonneg _)
      (fun i => gamma_mul_self (v i)) (fun i => gamma_mul_self (w i))

/-- From two approximations on complementary groups to a global coefficient
bound. The approximating directions may vanish or be linearly dependent. -/
theorem amplification_gamma (ρ : Matrix (Spin n) (Spin n) ℂ)
    (σ : Matrix (Spin p) (Spin p) ℂ) (v : ι → V n) (w : ι → V p)
    (x : Finset ι → ℝ) {Y δ : ℝ} (hd : Fintype.card ι = 2 * m)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1) (hσ : σ.PosSemidef) (hσ₁ : σ.trace = 1)
    (hY : 0 ≤ Y) (hy : ∀ i, ‖v i‖ ^ 2 * ‖w i‖ ^ 2 ≤ Y)
    (hx : ∀ s, |x s| ≤ 1)
    (hv : ∀ s, ‖rawFrameCoeff ρ (gamma ∘ v) s - (x s : ℂ)‖ ≤ δ)
    (hw : ∀ s, ‖rawFrameCoeff σ (gamma ∘ w) s - (x s : ℂ)‖ ≤ δ) :
    ∑ s, x s ^ 2 ≤ (1 + Y) ^ m + 2 ^ (2 * m) * (δ * (2 + δ)) :=
  amplification_stable x _ _ _ hd hY hy hx hv hw
    (twoCopy_gamma_raw_le ρ σ v w hρ hρ₁ hσ hσ₁)

end SYK
