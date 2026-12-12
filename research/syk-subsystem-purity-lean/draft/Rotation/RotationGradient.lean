module

public import SYK.RotationTilt
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Choose
import Mathlib.Tactic.Ring

/-!
# Signs at two removed slots and the Riesz gradient difference (draft)

The permutation sends the sorted indices to the order with `j,i`
in front. This choice of sign is used on the two terms of the
corresponding linear operator.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK InnerProductSpace
open scoped Matrix ComplexOrder

namespace SYK.Tilt

variable {m n k : ℕ} {s : Finset (Fin (2*m))} {i j : Fin (2*m)}

def frontOrder (j i : Fin (2*m)) (a : Fin k → Fin (2*m)) : Fin (k + 2) → Fin (2*m) :=
  Fin.cons j (Fin.cons i a)

/-- A fixed permutation suffices for every tuple of vectors at a given support. -/
theorem exists_front_order (hj : j ∈ s) (hi : i ∈ s) (hij : i ≠ j) :
    let t := (s.erase j).erase i
    ∃ (hcard : s.card = t.card + 2) (σ : Equiv.Perm (Fin (t.card + 2))),
      ⇑(s.orderEmbOfFin hcard) = frontOrder j i (t.orderEmbOfFin rfl) ∘ σ := by
  let t := (s.erase j).erase i
  have hi' : i ∈ s.erase j := Finset.mem_erase.mpr ⟨hij,hi⟩
  have hc : s.card = t.card + 2 := by
    have hp := Finset.card_pos.mpr ⟨i, hi'⟩
    unfold t
    rw [Finset.card_erase_of_mem hi', Finset.card_erase_of_mem hj]
    rw [Finset.card_erase_of_mem hj] at hp
    omega
  let f := frontOrder j i (t.orderEmbOfFin rfl)
  let q := s.orderEmbOfFin hc
  have hr (a : Fin (t.card + 2)) : q a ∈ Set.range f := by
    have hqa : q a ∈ s := s.orderEmbOfFin_mem hc a
    rw [show f = frontOrder j i (t.orderEmbOfFin rfl) from rfl, frontOrder,
      Fin.range_cons, Fin.range_cons, Finset.range_orderEmbOfFin]
    by_cases hja : q a = j
    · simp [hja]
    by_cases hia : q a = i
    · simp [hia]
    exact Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _
      (Finset.mem_erase.mpr ⟨hia, Finset.mem_erase.mpr ⟨hja, hqa⟩⟩))
  have hr' (a : Fin (t.card + 2)) : ∃ b, f b = q a := hr a
  choose p hp using hr'
  have hp' : Function.Injective p := by
    intro a b h
    exact q.injective ((hp a).symm.trans ((congrArg f h).trans (hp b)))
  have hb : Function.Bijective p :=
    (Fintype.bijective_iff_injective_and_card p).mpr ⟨hp',rfl⟩
  exact ⟨hc, Equiv.ofBijective p hb, funext fun a => (hp a).symm⟩

def gammaResponse (ρ : SpinMat n) (y : V n) : V n :=
  (toDual ℝ (V n)).symm (twoFormAtRight ρ y).toContinuousLinearMap

theorem gammaResponse_inner (ρ : SpinMat n) (x y : V n) :
    inner ℝ (gammaResponse ρ y) x =
      angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n)) := by
  rw [gammaResponse, toDual_symm_apply]
  rfl

/-- The two-point response, as a continuous linear operator in the second slot. -/
def gammaResponseLinear (ρ : SpinMat n) : V n →L[ℝ] V n :=
  LinearMap.toContinuousLinearMap {
    toFun := gammaResponse ρ
    map_add' := by
      intro y z
      refine ext_inner_right ℝ fun x => ?_
      rw [inner_add_left, gammaResponse_inner, gammaResponse_inner, gammaResponse_inner]
      exact (twoFormAtLeft ρ x).map_add y z
    map_smul' := by
      intro r y
      refine ext_inner_right ℝ fun x => ?_
      rw [RingHom.id_apply, real_inner_smul_left, gammaResponse_inner, gammaResponse_inner]
      exact (twoFormAtLeft ρ x).map_smul r y }

theorem norm_gammaResponse_le (ρ : Density n) (y : V n) :
    ‖gammaResponse ρ.val y‖ ≤ ‖y‖ := by
  by_cases h : gammaResponse ρ.val y = 0
  · rw [h, norm_zero]
    exact norm_nonneg _
  have hb := abs_twoForm_le ρ.val ρ.property.1 ρ.property.2 (gammaResponse ρ.val y) y
  rw [← gammaResponse_inner, real_inner_self_eq_norm_sq, abs_of_nonneg (sq_nonneg _), sq] at hb
  exact (mul_le_mul_iff_of_pos_left (norm_pos_iff.mpr h)).mp hb

theorem measurable_gammaResponse (ρ : Density n) : Measurable (gammaResponse ρ.val) :=
  (gammaResponseLinear ρ.val).continuous.measurable

lemma colCoeff_of_card (ρ : SpinMat n) (v : Fin (2*m) → V n) (h : s.card = k) :
    colCoeff ρ v s = angularForm ρ k (v ∘ s.orderEmbOfFin h) := by subst k; rfl

lemma front_update (v : Fin (2*m) → V n) (x y : V n) (hij : i ≠ j)
    (a : Fin k → Fin (2*m)) (hai : ∀ t, a t ≠ i) (haj : ∀ t, a t ≠ j) :
    Function.update (Function.update v i y) j x ∘ frontOrder j i a =
      prependPair x y (v ∘ a) := by
  funext t
  cases t using Fin.cases with
  | zero => simp [frontOrder, prependPair]
  | succ u =>
    cases u using Fin.cases with
    | zero => simp [frontOrder, prependPair, hij]
    | succ l => simp [frontOrder, prependPair, hai l, haj l]

theorem colRep_inner_pair_front (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (hj : j ∈ s) (hij : i ≠ j) (x y : V n)
    (a : Fin k → Fin (2*m)) (hai : ∀ t, a t ≠ i) (haj : ∀ t, a t ≠ j)
    (hc : s.card = k + 2) (σ : Equiv.Perm (Fin (k + 2)))
    (hperm : ⇑(s.orderEmbOfFin hc) = frontOrder j i a ∘ σ) :
    inner ℝ (colRep ρ (Function.update v i y) j s) x =
      ((Equiv.Perm.sign σ : ℤ) : ℝ) * angularForm ρ (k + 2) (prependPair x y (v ∘ a)) := by
  rw [colRep_inner ρ _ j hj, colCoeff_of_card ρ _ hc, hperm, ← Function.comp_assoc,
    front_update v x y hij a hai haj, AlternatingMap.map_perm, Units.smul_def, zsmul_eq_mul]

/-- One exact summand of the difference in purity (17). The coefficient
in front of this summand in `colH` remains at its original value. -/
theorem colRep_change_front (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (hj : j ∈ s) (hij : i ≠ j) (y : V n)
    (a : Fin k → Fin (2*m)) (hai : ∀ t, a t ≠ i) (haj : ∀ t, a t ≠ j)
    (hc : s.card = k + 2) (σ : Equiv.Perm (Fin (k + 2)))
    (hperm : ⇑(s.orderEmbOfFin hc) = frontOrder j i a ∘ σ) :
    let sign : ℝ := (Equiv.Perm.sign σ : ℤ)
    colRep ρ v j s - colRep ρ (Function.update v i y) j s =
      (sign * angularForm ρ k (v ∘ a)) • gammaResponse ρ (v i - y) +
        sign • slotOperator ρ (v ∘ a) (v i - y) := by
  dsimp only
  refine ext_inner_right ℝ fun x => ?_
  have h₁ := colRep_inner_pair_front ρ v hj hij x (v i) a hai haj hc σ hperm
  rw [Function.update_eq_self] at h₁
  have h₂ := colRep_inner_pair_front ρ v hj hij x y a hai haj hc σ hperm
  have hlin : angularForm ρ (k+2) (prependPair x (v i-y) (v ∘ a)) =
      angularForm ρ (k+2) (prependPair x (v i) (v ∘ a)) -
      angularForm ρ (k+2) (prependPair x y (v ∘ a)) :=
    (angularFreeRight ρ (v ∘ a) x).map_sub (v i) y
  rw [inner_sub_left, h₁, h₂, inner_add_left, real_inner_smul_left,
    real_inner_smul_left, gammaResponse_inner, real_inner_comm x (slotOperator _ _ _),
    inner_slotOperator, slotResidual, hlin]
  ring

end SYK.Tilt
