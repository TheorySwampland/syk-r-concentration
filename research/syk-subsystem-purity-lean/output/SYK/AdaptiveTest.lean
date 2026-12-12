module

public import SYK.ResidualTest
public import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# One residual with adaptively chosen bounded columns

The remaining columns may depend arbitrarily on the residual. The only
restriction is that the moving columns lie in a fixed finite-dimensional
subspace on this probability space. Expanding one column at a time in
an orthonormal basis reduces the estimate to finitely many deterministic
tests. All measures in this reduction can be read as outer measures.
-/

@[expose] public section

noncomputable section

namespace SYK

open MeasureTheory Finset Module
open scoped Matrix ComplexOrder

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {Ω : Type*} [MeasurableSpace Ω] {n ι : Type*} [Fintype n] [DecidableEq n]
variable [LinearOrder ι] [Fintype ι]

/-- A bounded vector in a fixed subspace has coefficients bounded by its
norm in every orthonormal basis of that subspace. -/
private theorem test_on_basis {k H : ℕ} (hk : k ≤ H)
    (K : Submodule ℝ E) (B : OrthonormalBasis (Fin k) ℝ K) (L : E →L[ℝ] ℂ)
    {x : E} (hx : x ∈ K) {C δ : ℝ} (hxC : ‖x‖ ≤ C) (hδ : 0 ≤ δ)
    (hB : ∀ j, ‖L ↑(B j)‖ ≤ δ) :
    ‖L x‖ ≤ (((H : ℝ) + 1) * C) * δ := by
  let y : K := ⟨x, hx⟩
  let T : K →L[ℝ] ℂ := L.comp K.subtypeL
  have hC := (norm_nonneg _).trans hxC
  have hc (j : Fin k) : ‖B.repr y j‖ ≤ C := by
    rw [B.repr_apply_apply, Real.norm_eq_abs]
    refine (abs_real_inner_le_norm _ _).trans ?_
    rw [B.norm_eq_one j, one_mul]
    exact hxC
  calc
    ‖L x‖ = ‖T (∑ j, B.repr y j • B j)‖ := by rw [B.sum_repr] <;> rfl
    _ ≤ ∑ j, ‖B.repr y j‖ * ‖T (B j)‖ := by
      rw [map_sum]
      simp only [map_smul]
      simpa only [norm_smul] using
        (norm_sum_le (univ : Finset (Fin k)) fun j => B.repr y j • T (B j))
    _ ≤ ∑ _ : Fin k, C * δ := sum_le_sum fun j _ =>
      mul_le_mul (hc j) (hB j) (norm_nonneg _) hC
    _ = (k : ℝ) * (C * δ) := by rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
    _ ≤ (((H : ℝ) + 1) * C) * δ := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_right ((Nat.cast_le.mpr hk).trans
        (le_add_of_nonneg_right zero_le_one)) (mul_nonneg hC hδ)

/-- Fixed-basis test reduction in one slot. The other columns need only
be fixed for this pointwise comparison. -/
private theorem raw_test_on_basis (ρ : Matrix n n ℂ)
    (β : E →ₗ[ℝ] Matrix n n ℂ) (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    {k H : ℕ} (hk : k ≤ H) (K : Submodule ℝ E) (B : OrthonormalBasis (Fin k) ℝ K)
    {s : Finset ι} {j : ι} (hj : j ∈ s) (u : ι → E)
    {C δ : ℝ} (hu : u j ∈ K) (huC : ‖u j‖ ≤ C) (hδ : 0 ≤ δ)
    (hB : ∀ a, ‖rawFrameCoeff ρ (β ∘ Function.update u j (↑(B a) : E)) s‖ ≤ δ) :
    ‖rawFrameCoeff ρ (β ∘ u) s‖ ≤ (((H : ℝ) + 1) * C) * δ := by
  let M := 1 + ∑ l, ‖u l‖
  have hM : 1 ≤ M := le_add_of_nonneg_right (sum_nonneg fun _ _ => norm_nonneg _)
  have hbound (l : ι) (_ : l ≠ j) : ‖u l‖ ≤ M :=
    (single_le_sum (f := fun q => ‖u q‖) (fun _ _ => norm_nonneg _) (mem_univ l)).trans
      (le_add_of_nonneg_left zero_le_one)
  obtain ⟨L, _, heq⟩ := rawFrameCoeff_test_map ρ β hρ hρ₁ hβ hM hj u hbound
  have hself := heq (u j)
  rw [Function.update_eq_self] at hself
  rw [hself]
  exact test_on_basis hk K B L hu huC hδ (fun a => by rw [← heq]; exact hB a)

/-- One factor per adaptive slot. The addend one allows a zero-dimensional
subspace and avoids division by its dimension. -/
def adaptiveCost (H : ℕ) (C : ℝ) : ℝ :=
  ((H : ℝ) + 1) * (((H : ℝ) + 1) * C) ^ 2

def residualWord (ρ : Matrix n n ℂ) (β : E →ₗ[ℝ] Matrix n n ℂ)
    (s : Finset ι) (i : ι) (g : Ω → E) (r : Ω → ι → E)
    (J : Finset ι) (v : ι → E) (ω : Ω) : ℂ :=
  rawFrameCoeff ρ (β ∘ Function.update (changeColumns v (r ω) J) i (g ω)) s

/-- Adaptive one-residual estimate for complex words. In applications the
subspace is formed after fixing all original columns except `i`. Its rank
bound may depend on the number of modes, independently of the ambient
dimension. Neither orthogonality nor independence of the adapted columns
is imposed. -/
theorem adaptive_residual_tail [CompleteSpace E] (ρ : Matrix n n ℂ)
    (β : E →ₗ[ℝ] Matrix n n ℂ) (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    {C : ℝ} (hC : 1 ≤ C) {s : Finset ι} {i : ι} (hi : i ∈ s)
    (K : Submodule ℝ E) [FiniteDimensional ℝ K] {H : ℕ} (hK : finrank ℝ K ≤ H)
    {μ : Measure Ω} [IsFiniteMeasure μ] {g : Ω → E} {κ : ℝ}
    (hg : ColumnSecondMoment μ g κ) (hκ : 0 ≤ κ)
    (r : Ω → ι → E) (J : Finset ι) :
    J ⊆ s → i ∉ J → (∀ ω, ∀ j ∈ J, r ω j ∈ K ∧ ‖r ω j‖ ≤ C) →
    ∀ v : ι → E, (∀ l, ‖v l‖ ≤ C) → ∀ ε : ℝ, 0 < ε →
      μ.real {ω | ε < ‖residualWord ρ β s i g r J v ω‖} ≤
        adaptiveCost H C ^ J.card * (2 * κ * (C ^ Fintype.card ι) ^ 2) / ε ^ 2 := by
  classical
  let k := finrank ℝ K
  let B := stdOrthonormalBasis ℝ K
  let A : ℝ := ((H : ℝ) + 1) * C
  have hC₀ : 0 < C := zero_lt_one.trans_le hC
  have hA : 0 < A := by unfold A; positivity
  have hcost : 0 < adaptiveCost H C := by unfold adaptiveCost; positivity
  induction J using Finset.induction_on with
  | empty =>
    intro _ _ _ v hv ε hε
    simpa only [residualWord, changeColumns_empty, card_empty, pow_zero, one_mul] using
      rawFrameCoeff_test_tail ρ β hρ hρ₁ hβ hC hi v (fun l _ => hv l) hg hκ hε
  | @insert j J hj ih =>
    intro hJs hiJ hr v hv ε hε
    have hj' : j ∈ insert j J := mem_insert_self _ _
    have hji : j ≠ i := fun e => hiJ (e ▸ hj')
    have hJI : J ⊆ insert j J := subset_insert _ _
    have hδ := div_pos hε hA
    let U (a : Fin k) : ι → E := Function.update v j (B a : E)
    let event (a : Fin k) : Set Ω := {ω | ε / A < ‖residualWord ρ β s i g r J (U a) ω‖}
    have hs : {ω | ε < ‖residualWord ρ β s i g r (insert j J) v ω‖} ⊆ ⋃ a, event a := by
      intro ω hω
      by_contra hn
      let x : ι → E := Function.update (changeColumns v (r ω) (insert j J)) i (g ω)
      have hx : x j = r ω j := by simp [x, hji, changeColumns]
      have hxu : x j ∈ K ∧ ‖x j‖ ≤ C := by rw [hx]; exact hr ω j hj'
      have hb : ∀ a : Fin k,
          ‖rawFrameCoeff ρ (β ∘ Function.update x j (B a : E)) s‖ ≤ ε / A := by
        intro a
        have he : Function.update x j (B a : E) =
            Function.update (changeColumns (U a) (r ω) J) i (g ω) := by
          funext l
          by_cases hlj : l = j
          · subst l
            simp [x, U, changeColumns, hj, hji]
          · by_cases hli : l = i
            · subst l
              simp [x, U, changeColumns, Ne.symm hji]
            · simp [x, U, changeColumns, hlj, hli]
        rw [he]
        exact le_of_not_gt fun h => hn (Set.mem_iUnion.mpr ⟨a, h⟩)
      have hu := raw_test_on_basis ρ β hρ hρ₁ hβ hK K B (hJs hj') x hxu.1 hxu.2 hδ.le hb
      change ‖rawFrameCoeff ρ (β ∘ x) s‖ ≤ A * (ε / A) at hu
      rw [mul_div_cancel₀ _ hA.ne'] at hu
      exact (not_lt_of_ge hu) hω
    have hu (a : Fin k) (l : ι) : ‖U a l‖ ≤ C := by
      by_cases hlj : l = j
      · subst l
        change ‖Function.update v j (B a : E) j‖ ≤ C
        rw [Function.update_self]
        change ‖B a‖ ≤ C
        rw [B.norm_eq_one]
        exact hC
      · simpa only [U, Function.update_of_ne hlj] using hv l
    let Z := 2 * κ * (C ^ Fintype.card ι) ^ 2
    let D := adaptiveCost H C ^ J.card * Z / (ε / A) ^ 2
    have hD : 0 ≤ D := by unfold D Z; positivity
    have hrec (a : Fin k) : μ.real (event a) ≤ D :=
      ih (hJI.trans hJs) (fun h => hiJ (hJI h)) (fun ω l hl => hr ω l (hJI hl))
        (U a) (hu a) _ hδ
    calc
      _ ≤ μ.real (⋃ a, event a) := measureReal_mono hs
      _ ≤ ∑ a, μ.real (event a) := measureReal_iUnion_fintype_le event
      _ ≤ ∑ _a : Fin k, D := sum_le_sum fun a _ => hrec a
      _ = (k : ℝ) * D := by rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
      _ ≤ ((H : ℝ) + 1) * D := mul_le_mul_of_nonneg_right
        ((Nat.cast_le.mpr hK).trans (le_add_of_nonneg_right zero_le_one)) hD
      _ = _ := by
        rw [card_insert_of_notMem hj, pow_succ]
        dsimp only [D, Z, adaptiveCost, A]
        field_simp
        <;> ring

end SYK
