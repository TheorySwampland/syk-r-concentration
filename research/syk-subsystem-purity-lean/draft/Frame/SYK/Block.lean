module

public import TauCeti.Analysis.InnerProductSpace.SkewSymmetric.NormalForm
public import Mathlib.Analysis.InnerProductSpace.ProdL2
public import Mathlib.Analysis.InnerProductSpace.Spectrum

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
    exact LinearMap.mem_ker.mp ((Submodule.mem_iInf.mp h) ())
  have hz' : z = 0 := by
    apply inner_self_eq_zero.mp (𝕜 := ℝ)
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
      inner_orthogonalProjectionOnto_eq_of_mem_left, hX]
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
    simp [c, Submodule.orthogonalDecomposition_symm_apply]
  have hr (i : Fin (finrank ℝ Kᗮ)) : c (Sum.inr i) = b i := by
    simp [c, Submodule.orthogonalDecomposition_symm_apply]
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
      have hst : s ≠ t := by simpa [h1, h2] using hne
      rw [hl, hl]
      exact ⟨(K.mem_orthogonal _).mp (hK _ (a t).property) _ (a s).property, ha s t hst⟩
    | inr t => simp [h1, h2] at hsame
  | inr s =>
    cases h2 : e.symm j with
    | inl t => simp [h1, h2] at hsame
    | inr t =>
      have hst : s ≠ t := by simpa [h1, h2] using hne
      rw [hr, hr]
      exact ⟨(K.mem_orthogonal' _).mp (b s).property _ (hK' _ (b t).property), hb s t hst⟩

end SYK
