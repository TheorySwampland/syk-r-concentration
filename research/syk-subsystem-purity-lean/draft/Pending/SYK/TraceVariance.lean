module

public import SYK.TraceCalculus
public import SYK.EmptyBandCore

/-!
# A fourth-trace variance bound by one Gaussian integration by parts

Let `Vᵢ` be trace-orthogonal scaled Hermitian involutions with `Vᵢ² = k I`,
`k = 1 / M`. For `H = ∑ xᵢ Vᵢ` put `F = τ(H⁴)`, `Pᵢ = τ(Vᵢ H³)`,
`R = F − EF`. Then `∂ᵢ F = 4Pᵢ`. Gaussian integration by parts gives

    E R² = E Q R + 4 E ∑ Pᵢ²,

where `Q` is a centered diagonal quadratic form obtained from `∑ ∂ᵢ Pᵢ`.
Conjugation of each `Vⱼ` by `Vᵢ` must equal a scalar times `Vⱼ`. This is the
hypothesis that makes the quadratic form diagonal. Its variance is at most
`18k`, and Bessel bounds `∑ Pᵢ²` by `k τ(H⁶)`.
-/

@[expose] public section

noncomputable section
open Matrix MeasureTheory
open scoped BigOperators

namespace SYK.Gauss

variable {ι σ : Type*} [Fintype ι] [Fintype σ] [DecidableEq ι] [DecidableEq σ]

/-- Exact identity for the uncentered divergence and any fixed centering constant. -/
theorem integral_quartic_balance (A : ι → Mat σ) (d : ℝ) :
    (∫ x, quartic A x * (quartic A x - d) ∂law ι) =
      ∫ x, (∑ i, curvature A i x) * (quartic A x - d) +
        4 * (∑ i, current A i x ^ 2) ∂law ι := by
  let R := fun x ↦ quartic A x - d
  have hR : Moments R := (quartic_moments A).sub (Moments.const d)
  have hd (i : ι) : Partial i R (fun x ↦ 4 * current A i x) :=
    fun x t ↦ (partial_quartic A i x t).sub_const d
  let L := fun (i : ι) (x : ι → ℝ) ↦ x i * (current A i x * R x)
  let U := fun (i : ι) (x : ι → ℝ) ↦ curvature A i x * R x + current A i x * (4 * current A i x)
  have hl (i : ι) : Integrable (L i) (law ι) :=
    ((Moments.coord i).mul ((current_moments A i).mul hR)).integrable
  have hu (i : ι) : Integrable (U i) (law ι) :=
    (((curvature_moments A i).mul hR).add
      ((current_moments A i).mul ((Moments.const 4).mul (current_moments A i)))).integrable
  calc
    _ = ∫ x, ∑ i, L i x ∂law ι := by
      apply integral_congr_ae
      exact ae_of_all _ fun x ↦ by
        change quartic A x * R x = _
        conv_lhs => lhs; rw [quartic_eq_sum]
        simp only [L, Finset.sum_mul, mul_assoc]
    _ = ∫ x, ∑ i, U i x ∂law ι := by
      rw [integral_finsetSum _ (fun i _ ↦ hl i), integral_finsetSum _ (fun i _ ↦ hu i)]
      exact Finset.sum_congr rfl fun i _ ↦ integral_coord_mul
        ((partial_current A i).mul (hd i)) (hl i) (hu i)
    _ = _ := by
      apply integral_congr_ae
      exact ae_of_all _ fun x ↦ by
        change (∑ i, U i x) = (∑ i, curvature A i x) * R x + 4 * (∑ i, current A i x ^ 2)
        rw [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun i _ ↦ by dsimp only [U]; ring

/-- Center the diagonal quadratic form exactly. -/
theorem integral_quartic_centered {A : ι → Mat σ} {w : ι → ℝ}
    (hc : ∀ x, ∑ i, curvature A i x = ∑ j, w j * x j ^ 2)
    {d : ℝ} (hd : (∫ x, quartic A x ∂law ι) = d) :
    (∫ x, (quartic A x - d)^2 ∂law ι) =
      (∫ x, diagQuad w x * (quartic A x - d) ∂law ι) +
      4 * (∫ x, ∑ i, current A i x ^ 2 ∂law ι) := by
  let R := fun x ↦ quartic A x - d
  let P := fun x ↦ ∑ i, current A i x ^ 2
  have hR : Moments R := (quartic_moments A).sub (Moments.const d)
  have hP : Moments P := Moments.sum (F := fun i x ↦ current A i x ^ 2)
    fun i ↦ (current_moments A i).pow 2
  have hzero : (∫ x, R x ∂law ι) = 0 := by
    unfold R
    rw [integral_sub (quartic_moments A).integrable (integrable_const d), hd, integral_const,
      probReal_univ, one_smul, sub_self]
  have hq := ((diagQuad_moments w).mul hR).integrable
  have hF := ((quartic_moments A).mul hR).integrable
  have hleft : (∫ x, quartic A x * R x ∂law ι) =
      (∫ x, (quartic A x - d)^2 ∂law ι) := by
    have he (x) : (quartic A x - d)^2 = quartic A x * R x - d * R x := by
      unfold R
      ring
    rw [show (fun x ↦ (quartic A x - d)^2) = _ from funext he,
      integral_sub hF (hR.integrable.const_mul d), integral_const_mul, hzero, mul_zero, sub_zero]
  rw [← hleft]
  calc
    _ = ∫ x, (∑ i, curvature A i x) * R x + 4 * P x ∂law ι :=
      integral_quartic_balance A d
    _ = ∫ x, (diagQuad w x * R x + (∑ j, w j) * R x) + 4 * P x ∂law ι := by
      apply integral_congr_ae
      exact ae_of_all _ fun x ↦ by
        have hQ : diagQuad w x + (∑ j, w j) = ∑ j, w j * x j ^ 2 := by
          simp only [diagQuad, mul_sub, mul_one, Finset.sum_sub_distrib, sub_add_cancel]
        rw [hc, ← hQ, add_mul]
    _ = _ := by
      have hi : Integrable (fun x ↦ diagQuad w x * R x + (∑ j, w j)*R x) (law ι) :=
        hq.add (hR.integrable.const_mul _)
      change (∫ x, (diagQuad w x * R x + (∑ j, w j) * R x) + 4 * P x ∂law ι) =
        (∫ x, diagQuad w x * R x ∂law ι) + 4 * (∫ x, P x ∂law ι)
      rw [integral_add hi (hP.integrable.const_mul 4),
        integral_add hq (hR.integrable.const_mul (∑ j, w j)), integral_const_mul,
        integral_const_mul, hzero, mul_zero, add_zero]

/-- Explicit finite-size variance estimate. The original `240/M` follows by weakening
`138/M`, with no change to the model or to the sixth-moment assumption. -/
theorem quartic_variance {A : ι → Mat σ} {k : ℝ} {s : ι → ι → ℝ}
    (hk : 0 < k) (hn : (Fintype.card ι : ℝ) * k = 1)
    (hA : ∀ i, (A i).IsHermitian)
    (hg : ∀ i j, tr (A i * A j) = if i = j then k else 0)
    (hs : ∀ i, A i * A i = k • (1 : Mat σ))
    (hc : ∀ i j, A i * A j * A i = s i j • A j) (habs : ∀ i j, |s i j| ≤ k)
    (h₆ : (∫ x, sixth A x ∂law ι) ≤ 15) :
    MeanSquareBound (law ι) (quartic A) (∫ x, quartic A x ∂law ι) (138*k) := by
  let w := divWeight k s
  let d := ∫ x, quartic A x ∂law ι
  let R := fun x ↦ quartic A x - d
  let P := fun x ↦ ∑ i, current A i x ^ 2
  have hQ := diagQuad_moments w
  have hR : Moments R := (quartic_moments A).sub (Moments.const d)
  have hP : Moments P := Moments.sum (F := fun i x ↦ current A i x ^ 2)
    fun i ↦ (current_moments A i).pow 2
  have hp : (∫ x, P x ∂law ι) ≤ 15*k := by
    calc
      _ ≤ ∫ x, k * sixth A x ∂law ι := integral_mono hP.integrable
        ((sixth_moments A).integrable.const_mul k) (fun x ↦ current_sum_sq_le hk hA hg x)
      _ ≤ 15*k := by
        rw [integral_const_mul, mul_comm 15]
        exact mul_le_mul_of_nonneg_left h₆ hk.le
  have hq : (∫ x, diagQuad w x ^ 2 ∂law ι) ≤ 18*k := by
    rw [integral_sq_diagQuad]
    have hs' : (∑ j, w j ^ 2) ≤ 9*k := sum_sq_divWeight hk hn habs
    linarith only [hs']
  have he : (∫ x, R x ^ 2 ∂law ι) = (∫ x, diagQuad w x * R x ∂law ι) +
      4 * (∫ x, P x ∂law ι) :=
    integral_quartic_centered (A := A) (w := w) (sum_curvature hg hs hc) rfl
  have hqr : 0 ≤ ∫ x, (diagQuad w x ^ 2 + R x ^ 2) - 2 * (diagQuad w x * R x) ∂law ι :=
    integral_nonneg fun x ↦ by nlinarith only [sq_nonneg (diagQuad w x - R x)]
  have hi : Integrable (fun x ↦ diagQuad w x ^ 2 + R x ^ 2) (law ι) :=
    (hQ.pow 2).integrable.add (hR.pow 2).integrable
  rw [integral_sub hi ((hQ.mul hR).integrable.const_mul 2),
    integral_add (hQ.pow 2).integrable (hR.pow 2).integrable, integral_const_mul] at hqr
  refine ⟨(hR.pow 2).integrable, ?_⟩
  change (∫ x, R x ^ 2 ∂law ι) ≤ 138*k
  linarith only [hp, hq, he, hqr]

end SYK.Gauss
