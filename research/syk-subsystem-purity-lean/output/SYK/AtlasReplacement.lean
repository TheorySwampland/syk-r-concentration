module

public import SYK.Amplification
public import SYK.Replacement
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum

/-!
# Purity bound from two families of residual tests

For a fixed tolerance, the upper bound uses only the column lengths,
the same-group approximations and the one-residual tests with complex
ordered words. There is no lower bound on the lengths of the replacement
columns. The two groups need not have equal size.
-/

@[expose] public section

noncomputable section

namespace SYK

open ResearchAtlas.Foundation.SYK
open scoped Matrix ComplexOrder Topology
open Finset Filter

variable {m n : ℕ} {ι : Type*} [Fintype ι] [LinearOrder ι]

/-- Scalar upper bound after the two groups have each been replaced once. -/
def replacementBound (m : ℕ) (Y η : ℝ) : ℝ :=
  let δ := replacementError (2 * m) 3 η
  (1 + (Y + η)) ^ m + 2 ^ (2 * m) * (δ * (2 + δ))

@[simp] theorem replacementBound_zero (m : ℕ) (Y : ℝ) :
    replacementBound m Y 0 = (1 + Y) ^ m := by
  simp [replacementBound, replacementError]

theorem continuous_replacementBound (m : ℕ) (Y : ℝ) :
    Continuous (replacementBound m Y) := by
  unfold replacementBound replacementError
  fun_prop

theorem tendsto_replacementBound (m : ℕ) (Y : ℝ) :
    Tendsto (replacementBound m Y) (𝓝 0) (𝓝 ((1 + Y) ^ m)) := by
  simpa only [replacementBound_zero] using (continuous_replacementBound m Y).tendsto 0

/-- The columnwise scalar square law with the coefficient type of the
abstract replacement lemma. -/
theorem gamma_scaled_isometry (v : V n) :
    (gammaLin n v)ᴴ * gammaLin n v =
      ((‖v‖ : ℂ) ^ 2) • (1 : Matrix (Spin n) (Spin n) ℂ) := by
  rw [gammaLin_apply, (gamma_hermitian v).eq, gamma_mul_self, ← Complex.ofReal_pow]
  exact RCLike.real_smul_eq_coe_smul (K := ℂ) (‖v‖ ^ 2) (1 : Matrix (Spin n) (Spin n) ℂ)

/-- All earlier replacements occur within precisely one of the two groups.
This predicate states only the individual test bounds, before telescoping. -/
def ResidualTests (ρ : Matrix (Spin n) (Spin n) ℂ)
    (v b : ι → V n) (p : ι → ι → V n) (I : Finset ι) (η : ℝ) : Prop :=
  ∀ (i : ι) (s : Finset ι), i ∈ s → ∀ J ⊆ s, i ∉ J →
    (∀ j ∈ J, (i ∈ I ↔ j ∈ I)) →
    ‖rawFrameCoeff ρ (gamma ∘ residualColumns v b (p i) i J) s‖ ≤ η

/-- From the one-residual tests to the normalized purity estimate on the
original frame. Both replacements are restarted from the same frame.
The input density matrix is arbitrary and may be mixed. -/
theorem purity_le_of_residual_tests (ρ : Matrix (Spin n) (Spin n) ℂ)
    (v b : ι → V n) (p : ι → ι → V n) (I : Finset ι)
    {Y η : ℝ} (hd : Fintype.card ι = 2 * m)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1) (hv : Orthonormal ℝ v)
    (hY : Y ∈ Set.Icc (0 : ℝ) 1) (hη : η ∈ Set.Icc (0 : ℝ) 1)
    (hy : ∀ i, ‖b i‖ ^ 2 ≤ Y + η)
    (he : ∀ i j, j ≠ i → (i ∈ I ↔ j ∈ I) → ‖b j - p i j‖ ≤ η)
    (ht : ResidualTests ρ v b p I η) :
    ∑ s : Finset ι, frameCoeff ρ (gamma ∘ v) s ^ 2 ≤ replacementBound m Y η := by
  obtain ⟨hherm, hsq, hanti⟩ := gamma_orthonormal hv
  have hγ : ∀ i, ((gamma ∘ v) i).IsHermitian := hherm
  have hγ₂ : ∀ i, (gamma ∘ v) i * (gamma ∘ v) i = 1 := hsq
  have hv' : ∀ j, ‖v j‖ ≤ 3 := fun j => by rw [hv.1 j]; norm_num
  have hb : ∀ j, ‖b j‖ ≤ 2 := by
    intro j
    nlinarith [hy j, hY.2, hη.2]
  have hg : ∀ j, ‖v j - b j‖ ≤ 3 := by
    intro j
    refine (norm_sub_le _ _).trans ?_
    rw [hv.1 j]
    linarith [hb j]
  have hp : ∀ i j, j ≠ i → (i ∈ I ↔ j ∈ I) → ‖p i j‖ ≤ 3 := by
    intro i j hji hij
    calc
      ‖p i j‖ = ‖(p i j - b j) + b j‖ := by rw [sub_add_cancel]
      _ ≤ ‖p i j - b j‖ + ‖b j‖ := norm_add_le _ _
      _ ≤ 3 := by
        rw [norm_sub_rev]
        linarith [he i j hji hij, hη.2, hb j]
  have group (R : Finset ι) (hR : ∀ i ∈ R, ∀ j ∈ R, i ∈ I ↔ j ∈ I)
      (s : Finset ι) :
      ‖rawFrameCoeff ρ (gamma ∘ changeColumns v b R) s -
        (frameCoeff ρ (gamma ∘ v) s : ℂ)‖ ≤ replacementError (2 * m) 3 η := by
    rw [← rawFrameCoeff_eq_frameCoeff ρ (gamma ∘ v) hρ.isHermitian hγ hanti, ← hd]
    refine rawFrameCoeff_group_replace ρ (gammaLin n) hρ hρ₁ gamma_scaled_isometry
      (by norm_num) hη.1 v b p R hv' (fun j _ => by linarith [hb j]) (fun j _ => hg j)
      (fun i hi j hj hn => hp i j hn (hR i hi j hj))
      (fun i hi j hj hn => he i j hn (hR i hi j hj)) s ?_
    intro i hi his J hJ hiJ
    exact ht i s his J (hJ.trans inter_subset_right) hiJ
      (fun j hj => hR i hi j (mem_inter.mp (hJ hj)).1)
  have hpair (i : ι) :
      ‖changeColumns v b I i‖ ^ 2 * ‖changeColumns v b Iᶜ i‖ ^ 2 ≤ Y + η := by
    by_cases hi : i ∈ I <;> simpa [changeColumns, hi, hv.1 i] using hy i
  exact amplification_gamma ρ ρ (changeColumns v b I) (changeColumns v b Iᶜ)
    (frameCoeff ρ (gamma ∘ v)) hd hρ hρ₁ hρ hρ₁ (add_nonneg hY.1 hη.1)
    hpair (frameCoeff_abs_le_one ρ (gamma ∘ v) hρ hρ₁ hγ hγ₂)
    (group I (fun _ hi _ hj => iff_of_true hi hj))
    (group Iᶜ (fun _ hi _ hj => iff_of_false (mem_compl.mp hi) (mem_compl.mp hj)))

end SYK
