module

public import SYK.ParsevalPair
public import SYK.TiltColumn
public import SYK.ParsevalRotation
import Mathlib.Data.List.Nodup

/-!
# The two signs in the ambient derivative cancel

For each active support, isolate the position of the variable column.
The front coefficient of a repeated index is zero. For every other index
the real phase is the sign obtained by crossing the letters on the left.
The same sign occurs in the derivative and in the original value.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix RealInnerProductSpace

namespace SYK.Tilt

variable {ι : Type*} [LinearOrder ι] {m n : ℕ}

theorem split_sort_erase {s : Finset ι} {i : ι} (hi : i ∈ s) :
    ∃ u w : List ι, s.sort (· ≤ ·) = u ++ i :: w ∧
      (s.erase i).sort (· ≤ ·) = u ++ w ∧ i ∉ u ∧ i ∉ w := by
  obtain ⟨u, w, hl⟩ := List.mem_iff_append.mp ((Finset.mem_sort (· ≤ ·)).mpr hi)
  have hn := s.sort_nodup (· ≤ ·)
  have hp := s.pairwise_sort (· ≤ ·)
  rw [hl] at hn hp
  have hu : i ∉ u := fun h => hn.disjoint h List.mem_cons_self
  have hw : i ∉ w := (List.nodup_cons.mp hn.of_append_right).1
  have hsub : List.Sublist (u ++ w) (u ++ i :: w) := (List.sublist_cons_self i w).append_left _
  have hm : (u ++ w).toFinset = s.erase i := by
    ext a
    rw [List.mem_toFinset, Finset.mem_erase, ← Finset.mem_sort (· ≤ ·), hl]
    by_cases ha : a = i
    · subst a
      simp [hu, hw]
    · simp [ha]
  refine ⟨u, w, hl, ?_, hu, hw⟩
  rw [← hm]
  exact (List.toFinset_sort _ (hn.sublist hsub)).mpr (hp.sublist hsub)

theorem move_left_past {v : Fin (2*m) → V n} (hv : Orthonormal ℝ v)
    (u : List (Fin (2*m))) {j : Fin (2*m)} (hj : j ∉ u) :
    (u.map (gamma ∘ v)).prod * gamma (v j) =
      ((-1 : ℝ)^u.length) • (gamma (v j) * (u.map (gamma ∘ v)).prod) := by
  induction u with
  | nil => simp
  | cons a u ih =>
    have ha : a ≠ j := fun h => hj (List.mem_cons.mpr (.inl h.symm))
    have hju : j ∉ u := fun h => hj (List.mem_cons.mpr (.inr h))
    rw [List.map_cons, List.prod_cons, Function.comp_apply, List.length_cons,
      Matrix.mul_assoc, ih hju, Matrix.mul_smul, ← Matrix.mul_assoc,
      gamma_anticommute (hv.2 ha), Matrix.neg_mul, Matrix.mul_assoc,
      pow_succ, mul_neg_one, neg_smul, smul_neg]

theorem frameCoeff_update_front (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) (s : Finset (Fin (2*m)))
    (hi : i ∈ s) (he : Even s.card) (hj : j ∉ s.erase i)
    (u w : List (Fin (2*m))) (hs : s.sort (· ≤ ·) = u ++ i :: w)
    (hk : (s.erase i).sort (· ≤ ·) = u ++ w) (hu : i ∉ u) (hw : i ∉ w) :
    frameCoeff ρ (gamma ∘ Function.update v i (v j)) s =
      ((-1 : ℝ)^u.length) * frontCoeff ρ (gamma ∘ v) j (s.erase i) := by
  have hju : j ∉ u := by
    intro h
    apply hj
    exact (Finset.mem_sort (· ≤ ·)).mp (by rw [hk]; exact List.mem_append.mpr (.inl h))
  have hmap (l : List (Fin (2*m))) (h : i ∉ l) :
      l.map (gamma ∘ Function.update v i (v j)) = l.map (gamma ∘ v) := by
    apply List.map_congr_left
    intro a ha
    have hai : a ≠ i := fun e => h (e ▸ ha)
    simp only [Function.comp_apply, Function.update_of_ne hai]
  have hp :
      ((s.sort (· ≤ ·)).map (gamma ∘ Function.update v i (v j))).prod =
        ((-1 : ℝ)^u.length) •
          (gamma (v j) * (((s.erase i).sort (· ≤ ·)).map (gamma ∘ v)).prod) := by
    rw [hs, hk, List.map_append, List.map_append, List.map_cons, hmap u hu, hmap w hw,
      List.prod_append, List.prod_append, List.prod_cons, Function.comp_apply,
      Function.update_self, ← Matrix.mul_assoc, move_left_past hv u hju, Matrix.smul_mul,
      Matrix.mul_assoc]
  have hn : (j :: (s.erase i).sort (· ≤ ·)).Nodup := by simp [hj]
  have hl : (j :: (s.erase i).sort (· ≤ ·)).length = s.card := by
    rw [List.length_cons, Finset.length_sort, Finset.card_erase_add_one hi]
  rw [frameCoeff, ite_eq_left he, hp, Matrix.mul_smul, trace_smul,
    mul_smul_comm, Complex.smul_re, frontCoeff, orderedCoeff,
    ite_eq_left ⟨hl.symm ▸ he, hn⟩, hl, List.map_cons, List.prod_cons, Function.comp_apply, smul_eq_mul]

theorem colCoeff_update_fresh (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) {i j : Fin (2*m)} {s : Finset (Fin (2*m))}
    (hj : j ∉ s.erase i) :
    colCoeff ρ (Function.update v i (v j)) s =
      frameCoeff ρ (gamma ∘ Function.update v i (v j)) s := by
  let f := Function.update v i (v j)
  let e := s.orderEmbOfFin rfl
  have ho : Pairwise (fun a b => ⟪(f ∘ e) a,(f ∘ e) b⟫ = 0) := by
    intro a b hab
    have hne : e a ≠ e b := e.injective.ne hab
    have hf (c : Fin s.card) (hc : e c ≠ i) : j ≠ e c := by
      intro hjc
      exact hj (hjc.symm ▸ Finset.mem_erase.mpr ⟨hc, s.orderEmbOfFin_mem rfl c⟩)
    change ⟪Function.update v i (v j) (e a),Function.update v i (v j) (e b)⟫ = 0
    by_cases ha : e a = i
    · have hb : e b ≠ i := fun h => hne (ha.trans h.symm)
      rw [ha, Function.update_self, Function.update_of_ne hb]
      exact hv.2 (hf b hb)
    rw [Function.update_of_ne ha]
    by_cases hb : e b = i
    · rw [hb, Function.update_self]
      exact hv.2 (Ne.symm (hf a ha))
    rw [Function.update_of_ne hb]
    exact hv.2 hne
  have hp : gammaProd (f ∘ e) = ((s.sort (· ≤ ·)).map (gamma ∘ f)).prod := by
    unfold e
    rw [gammaProd, List.ofFn_eq_map, ← Finset.listMap_orderEmbOfFin_finRange _ rfl,
      List.map_map] <;> rfl
  change angularForm ρ s.card (f ∘ e) = frameCoeff ρ (gamma ∘ f) s
  rw [angularForm_of_orthogonal ρ ho, hp, frameCoeff]

theorem colRep_inner_front (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) (s : Finset (Fin (2*m)))
    (hi : i ∈ s) (he : Even s.card)
    (u w : List (Fin (2*m))) (hs : s.sort (· ≤ ·) = u ++ i :: w)
    (hk : (s.erase i).sort (· ≤ ·) = u ++ w) (hu : i ∉ u) (hw : i ∉ w) :
    ⟪colRep ρ v i s,v j⟫ =
      ((-1 : ℝ)^u.length) * frontCoeff ρ (gamma ∘ v) j (s.erase i) := by
  by_cases hj : j ∈ s.erase i
  · obtain ⟨hji, hj'⟩ := Finset.mem_erase.mp hj
    rw [colRep_inner_repeat ρ v i hi hj' hji.symm]
    simp [frontCoeff, orderedCoeff, hj]
  rw [colRep_inner ρ v i hi, colCoeff_update_fresh ρ hv hj]
  exact frameCoeff_update_front ρ hv i j s hi he hj u w hs hk hu hw

theorem colRep_inner_product (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) (s : Finset (Fin (2*m)))
    (hi : i ∈ s) (he : Even s.card) :
    colCoeff ρ v s * ⟪colRep ρ v i s,v j⟫ =
      frontCoeff ρ (gamma ∘ v) i (s.erase i) * frontCoeff ρ (gamma ∘ v) j (s.erase i) := by
  obtain ⟨u, w, hs, hk, hu, hw⟩ := split_sort_erase hi
  rw [← colRep_inner_self ρ v i hi, colRep_inner_front ρ hv i i s hi he u w hs hk hu hw,
    colRep_inner_front ρ hv i j s hi he u w hs hk hu hw,
    mul_mul_mul_comm, ← mul_pow, neg_one_mul, neg_neg, one_pow, one_mul]

end SYK.Tilt

end

/-!
## Reading X from the ambient derivative

Summation over the supports active at `i` is equivalent to summation
over all odd suffixes not containing `i`. The unused suffixes contribute
zero by the conventions on ordered coefficients.
-/


noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix RealInnerProductSpace ComplexOrder

namespace SYK.Tilt

variable {m n : ℕ}

theorem colH_inner (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) :
    ⟪colH ρ v i,v j⟫ = contractionX ρ (gamma ∘ v) i j := by
  let f := fun k => frontCoeff ρ (gamma ∘ v) i k * frontCoeff ρ (gamma ∘ v) j k
  let t := Finset.univ.filter fun k : Finset (Fin (2*m)) => i ∉ k ∧ ¬ Even k.card
  have hf : (∑ k ∈ t, f k) = ∑ k, f k := by
    unfold t
    refine Finset.sum_filter_of_ne fun k _ hk => ?_
    constructor
    · intro hi
      exact hk (by simp [f, frontCoeff, orderedCoeff, hi])
    · intro he
      exact hk (by simp [f, frontCoeff, orderedCoeff, he, Nat.even_add_one])
  change ⟪colH ρ v i,v j⟫ = ∑ k, f k
  rw [colH, sum_inner, ← hf]
  refine Finset.sum_bij (fun s _ => s.val.erase i) ?_ ?_ ?_ ?_
  · intro s _
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, Finset.notMem_erase _ _,
      Nat.even_add_one.mp ?_⟩
    rw [Finset.card_erase_add_one s.property.1]
    exact s.property.2
  · intro s _ u _ hsu
    apply Subtype.ext
    exact (Finset.insert_erase s.property.1).symm.trans
      ((congrArg (insert i) hsu).trans (Finset.insert_erase u.property.1))
  · intro k hk
    obtain ⟨hi, ho⟩ := (Finset.mem_filter.mp hk).2
    have he : Even (insert i k).card := by
      rw [Finset.card_insert_of_notMem hi, Nat.even_add_one]
      exact ho
    refine ⟨⟨insert i k, Finset.mem_insert_self _ _, he⟩, Finset.mem_univ _, ?_⟩
    exact Finset.erase_insert hi
  · intro s _
    rw [real_inner_smul_left]
    exact colRep_inner_product ρ hv i j s.val s.property.1 s.property.2

/-- Both directions of (3). The first index denotes the testing column. -/
theorem colH_inner_flip (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) :
    ⟪v j,colH ρ v i⟫ = contractionX ρ (gamma ∘ v) j i := by
  rw [real_inner_comm, colH_inner ρ hv, contractionX_symmetric]

theorem contractionX_diag (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i : Fin (2*m)) :
    contractionX ρ (gamma ∘ v) i i = colVar ρ v i := by
  rw [← colH_inner ρ hv, colH_inner_self]

/-- The term subtracted from the ambient gradient contains all the other columns. -/
theorem colGr_eq (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i : Fin (2*m)) :
    colGr ρ v i = colH ρ v i - ∑ j ∈ Finset.univ.erase i,
      contractionX ρ (gamma ∘ v) j i • v j := by
  simp only [colGr, removeOthers, colH_inner_flip ρ hv]

theorem colMass_rotateColumns (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : SpinMat n) (hA : A.PosSemidef)
    (O : V m ≃ₗᵢ[ℝ] V m) : colMass A (rotateColumns v O) = colMass A v := by
  rw [colMass_eq A _ (rotateColumns_orthonormal hv O), colMass_eq A _ hv]
  exact sum_frameCoeff_sq_rotateColumns h hv A hA O

theorem colVar_rotateColumns (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : SpinMat n) (hA : A.PosSemidef)
    (O : V m ≃ₗᵢ[ℝ] V m) (i : Fin (2*m)) :
    colVar A (rotateColumns v O) i =
      ((columnMatrix O)ᵀ * contractionX A (gamma ∘ v) * columnMatrix O) i i := by
  rw [← contractionX_diag A (rotateColumns_orthonormal hv O), contractionX_rotateColumns h hv A hA]

end SYK.Tilt
