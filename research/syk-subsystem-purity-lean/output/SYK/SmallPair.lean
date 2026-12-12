module

public import TauCeti.Analysis.InnerProductSpace.SkewSymmetric.NormalForm
public import Mathlib.Analysis.InnerProductSpace.ProdL2
public import Mathlib.Analysis.InnerProductSpace.Spectrum
public import SYK.AdaptiveCover
public import SYK.Rotation

/-!
# Complementary groups for a skew form and a symmetric form

The raw two-copy estimate does not require equally many indices in the two
groups. We may therefore put the whole skew kernel into the second group.
-/

@[expose] public section

noncomputable section

open Module Submodule
open scoped InnerProductSpace

namespace SYK

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [FiniteDimensional ℝ E]

/-- A real alternating form is zero on each of two orthogonal complements. -/
theorem exists_isotropic_complements (L : E →ₗ[ℝ] E)
    (hL : ∀ x y, ⟪L x, y⟫_ℝ = -⟪x, L y⟫_ℝ) :
    ∃ K : Submodule ℝ E, (∀ v ∈ K, L v ∈ Kᗮ) ∧ ∀ v ∈ Kᗮ, L v ∈ K := by
  obtain ⟨r, q, p, a, hqp, hrot, _, hker⟩ :=
    TauCeti.exists_orthonormal_apply_eq_smul_of_skew (fun _ : Unit => L)
      (fun _ => hL) (fun _ _ _ => Commute.refl L)
  let K := span ℝ (Set.range q)
  let P := span ℝ (Set.range p)
  have hperp : P ≤ Kᗮ := by
    rw [← isOrtho_iff_le]
    apply isOrtho_span.mpr
    rintro _ ⟨i, rfl⟩ _ ⟨j, rfl⟩
    exact hqp.2 (show Sum.inr i ≠ (Sum.inl j : Fin r ⊕ Fin r) from by simp)
  have hk : K ≤ Pᗮ := isOrtho_iff_le.mp (isOrtho_iff_le.mpr hperp).symm
  have hKP : K ≤ P.comap L := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    change L (q i) ∈ P
    rw [(hrot i ()).1]
    exact P.smul_mem _ (subset_span (Set.mem_range_self i))
  have hPK : P ≤ K.comap L := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    change L (p i) ∈ K
    rw [(hrot i ()).2]
    exact K.smul_mem _ (subset_span (Set.mem_range_self i))
  have hplanes : span ℝ (Set.range (Sum.elim q p)) ≤ K ⊔ P := by
    apply span_le.mpr
    rintro _ ⟨i | i, rfl⟩
    · exact (le_sup_left : K ≤ K ⊔ P) (subset_span (Set.mem_range_self i))
    · exact (le_sup_right : P ≤ K ⊔ P) (subset_span (Set.mem_range_self i))
  refine ⟨K, fun v hv => hperp (hKP hv), ?_⟩
  intro v hv
  let w := K.starProjection (L v)
  let z := L v - w
  have hw : w ∈ K := (K.orthogonalProjectionOnto (L v)).property
  have hz : z ∈ Kᗮ := sub_starProjection_mem_orthogonal _
  have hzP : z ∈ Pᗮ := by
    have hd : L v ∈ Pᗮ := by
      apply (P.mem_orthogonal' _).mpr
      intro y hy
      rw [hL v y, (K.mem_orthogonal' _).mp hv _ (hPK hy), neg_zero]
    exact Pᗮ.sub_mem hd (hk hw)
  have hz0 : L z = 0 := by
    have hh : z ∈ (K ⊔ P)ᗮ := by
      rw [← inf_orthogonal]
      exact ⟨hz, hzP⟩
    have h : z ∈ (span ℝ (Set.range (Sum.elim q p)))ᗮ :=
      orthogonal_le hplanes hh
    rw [hker] at h
    exact LinearMap.mem_ker.mp ((Submodule.mem_iInf _).mp h ())
  have hz' : z = 0 := by
    apply (inner_self_eq_zero (𝕜 := ℝ)).mp
    calc
      ⟪z, z⟫_ℝ = ⟪L v, z⟫_ℝ - ⟪w,z⟫_ℝ := inner_sub_left _ _ _
      _ = 0 := by rw [hL, hz0, inner_zero_right, (K.mem_orthogonal _).mp hz w hw]; simp
  exact (sub_eq_zero.mp hz').symm ▸ hw

/-- The compression of the symmetric form has an orthonormal eigenbasis. -/
theorem compressed_basis (X : E →ₗ[ℝ] E) (hX : X.IsSymmetric) (K : Submodule ℝ E) :
    ∃ b : OrthonormalBasis (Fin (finrank ℝ K)) ℝ K,
      ∀ i j, i ≠ j → ⟪(b i : E), X (b j)⟫_ℝ = 0 := by
  let T : K →ₗ[ℝ] K := K.orthogonalProjectionOnto.toLinearMap.comp (X.comp K.subtype)
  have hT : T.IsSymmetric := by
    intro u v
    change ⟪K.orthogonalProjectionOnto (X u), v⟫_ℝ =
      ⟪u, K.orthogonalProjectionOnto (X v)⟫_ℝ
    rw [inner_orthogonalProjectionOnto_eq_of_mem_right,
      inner_orthogonalProjectionOnto_eq_of_mem_left]
    exact hX u v
  let b := hT.eigenvectorBasis rfl
  refine ⟨b, fun i j hij => ?_⟩
  rw [← inner_orthogonalProjectionOnto_eq_of_mem_left]
  change ⟪b i, T (b j)⟫_ℝ = 0
  rw [show T (b j) = (hT.eigenvalues rfl j : ℝ) • b j from
    hT.apply_eigenvectorBasis rfl j, real_inner_smul_right, b.orthonormal.2 hij, mul_zero]

/-- An adaptive basis for purity.md (20), without a choice of coordinates on
the null space of the skew form. -/
theorem paired_basis {d : ℕ} (hd : finrank ℝ E = d) (L X : E →ₗ[ℝ] E)
    (hL : ∀ x y, ⟪L x, y⟫_ℝ = -⟪x, L y⟫_ℝ) (hX : X.IsSymmetric) :
    ∃ (b : OrthonormalBasis (Fin d) ℝ E) (I : Finset (Fin d)),
      ∀ i j, i ≠ j → (i ∈ I ↔ j ∈ I) →
        ⟪b i, L (b j)⟫_ℝ = 0 ∧ ⟪b i, X (b j)⟫_ℝ = 0 := by
  classical
  obtain ⟨K, hK, hK'⟩ := exists_isotropic_complements L hL
  obtain ⟨a, ha⟩ := compressed_basis X hX K
  obtain ⟨b, hb⟩ := compressed_basis X hX Kᗮ
  let J := Fin (finrank ℝ K) ⊕ Fin (finrank ℝ Kᗮ)
  let c : OrthonormalBasis J ℝ E := (a.prod b).map K.orthogonalDecomposition.symm
  let e : J ≃ Fin d := Fintype.equivFinOfCardEq
    ((Module.finrank_eq_card_basis c.toBasis).symm.trans hd)
  have hl (i : Fin (finrank ℝ K)) : c (Sum.inl i) = a i := by
    change K.orthogonalDecomposition.symm ((a.prod b) (Sum.inl i)) = _
    rw [OrthonormalBasis.prod_apply]
    simp [Submodule.orthogonalDecomposition_symm_apply]
  have hr (i : Fin (finrank ℝ Kᗮ)) : c (Sum.inr i) = b i := by
    change K.orthogonalDecomposition.symm ((a.prod b) (Sum.inr i)) = _
    rw [OrthonormalBasis.prod_apply]
    simp [Submodule.orthogonalDecomposition_symm_apply]
  let I := Finset.univ.filter fun i => (e.symm i).isLeft = true
  refine ⟨c.reindex e, I, ?_⟩
  intro i j hij hsame
  rw [OrthonormalBasis.reindex_apply, OrthonormalBasis.reindex_apply]
  have hne : e.symm i ≠ e.symm j := e.symm.injective.ne hij
  simp only [I, Finset.mem_filter, Finset.mem_univ, true_and] at hsame
  cases h1 : e.symm i with
  | inl s =>
    cases h2 : e.symm j with
    | inl t =>
      have hst : s ≠ t := by
        intro heq
        apply hne
        rw [h1, h2, heq]
      rw [hl, hl]
      exact ⟨(K.mem_orthogonal _).mp (hK _ (a t).property) _ (a s).property, ha s t hst⟩
    | inr t => simp [h1, h2] at hsame
  | inr s =>
    cases h2 : e.symm j with
    | inl t => simp [h1, h2] at hsame
    | inr t =>
      have hst : s ≠ t := by
        intro heq
        apply hne
        rw [h1, h2, heq]
      rw [hr, hr]
      exact ⟨(K.mem_orthogonal' _).mp (b s).property _ (hK' _ (b t).property), hb s t hst⟩

end SYK

end

/-!
## A finite list depending only on the small matrix pair

Use operator norms for the compact set. The dimension of the ambient SYK
sample and the rank of the conditional projection never enter this list.
-/


noncomputable section

open Module MeasureTheory Filter Set
open scoped InnerProductSpace

namespace SYK

abbrev SmallPair (m : ℕ) := (V m →L[ℝ] V m) × (V m →L[ℝ] V m)
abbrev BasisChoice (m : ℕ) := OrthonormalBasis (Fin (2*m)) ℝ (V m) × Finset (Fin (2*m))

variable {m : ℕ}

/-- Data are ordered as the skew operator L followed by the symmetric operator X. -/
def smallPairs (m : ℕ) (C : ℝ) : Set (SmallPair m) :=
  Metric.closedBall 0 C ∩
  {p | (∀ x y, ⟪p.1 x, y⟫_ℝ = -⟪x,p.1 y⟫_ℝ) ∧
       (∀ x y, ⟪p.2 x, y⟫_ℝ = ⟪x,p.2 y⟫_ℝ)}

theorem compact_smallPairs (m : ℕ) (C : ℝ) : IsCompact (smallPairs m C) := by
  let := FiniteDimensional.proper ℝ (SmallPair m)
  refine (isCompact_closedBall _ _).inter_right ?_
  rw [Set.ofPred_and]
  apply IsClosed.inter
  · simp only [Set.ofPred_forall]
    refine isClosed_iInter fun x => isClosed_iInter fun y => isClosed_eq ?_ ?_
    · exact (continuous_fst.clm_apply continuous_const).inner (𝕜 := ℝ) continuous_const
    · exact (continuous_const.inner (𝕜 := ℝ) (continuous_fst.clm_apply continuous_const)).neg
  · simp only [Set.ofPred_forall]
    refine isClosed_iInter fun x => isClosed_iInter fun y => isClosed_eq ?_ ?_
    · exact (continuous_snd.clm_apply continuous_const).inner (𝕜 := ℝ) continuous_const
    · exact continuous_const.inner (𝕜 := ℝ) (continuous_snd.clm_apply continuous_const)

/-- Small loss term in (17), retaining the contribution from the projection. -/
def pairEntry (q : BasisChoice m) (p : SmallPair m) (i j : Fin (2*m)) : ℝ :=
  |⟪q.1 j,p.1 (q.1 i)⟫_ℝ| + |⟪q.1 i,p.2 (q.1 j)⟫_ℝ|

def blockTest (q : BasisChoice m) (z : Fin (2*m) × Fin (2*m)) (p : SmallPair m) : ℝ :=
  if z.2 ≠ z.1 ∧ (z.1 ∈ q.2 ↔ z.2 ∈ q.2) then pairEntry q p z.1 z.2 else 0

theorem continuous_blockTest (q : BasisChoice m) (z : Fin (2*m) × Fin (2*m)) :
    Continuous (blockTest q z) := by
  unfold blockTest
  by_cases h : z.2 ≠ z.1 ∧ (z.1 ∈ q.2 ↔ z.2 ∈ q.2)
  · simp only [ite_eq_left h, pairEntry]
    exact (continuous_const.inner (𝕜 := ℝ) (continuous_fst.clm_apply continuous_const)).abs.add
      (continuous_const.inner (𝕜 := ℝ) (continuous_snd.clm_apply continuous_const)).abs
  · simp only [ite_eq_right h]
    exact continuous_const

theorem exists_zero_blockTest (C : ℝ) (p : SmallPair m) (hp : p ∈ smallPairs m C) :
    ∃ q : BasisChoice m, ∀ z, blockTest q z p = 0 := by
  have hd : finrank ℝ (V m) = 2*m :=
    (finrank_euclideanSpace (𝕜 := ℝ) (ι := Fin (2*m))).trans (Fintype.card_fin _)
  obtain ⟨b, I, h⟩ := paired_basis hd p.1.toLinearMap p.2.toLinearMap hp.2.1 hp.2.2
  refine ⟨(b,I), ?_⟩
  rintro ⟨i,j⟩
  change (if j ≠ i ∧ (i ∈ I ↔ j ∈ I) then
    |⟪b j,p.1 (b i)⟫_ℝ| + |⟪b i,p.2 (b j)⟫_ℝ| else 0) = 0
  split
  · next hij =>
    have hl : ⟪b j,p.1 (b i)⟫_ℝ = 0 := (h _ _ hij.1 hij.2.symm).1
    have hx : ⟪b i,p.2 (b j)⟫_ℝ = 0 := (h _ _ hij.1.symm hij.2).2
    rw [hl, hx, abs_zero, add_zero]
  · rfl

theorem finite_block_choices (m : ℕ) (C : ℝ) {η : ℝ} (hη : 0 < η) :
    ∃ F : Finset (BasisChoice m), ∀ p ∈ smallPairs m C, ∃ q ∈ F,
      ∀ i j, j ≠ i → (i ∈ q.2 ↔ j ∈ q.2) → pairEntry q p i j < η := by
  obtain ⟨F, hF⟩ := compact_test_list _ (compact_smallPairs m C) blockTest
    continuous_blockTest (exists_zero_blockTest C) hη
  refine ⟨F, ?_⟩
  intro p hp
  obtain ⟨q, hq, htest⟩ := hF p hp
  refine ⟨q, hq, fun i j hij hgroup => ?_⟩
  have ht := (le_abs_self _).trans_lt (htest (i,j))
  simpa only [blockTest, ite_eq_left (show j ≠ i ∧ (i ∈ q.2 ↔ j ∈ q.2)
    from ⟨hij,hgroup⟩)] using ht

end SYK
