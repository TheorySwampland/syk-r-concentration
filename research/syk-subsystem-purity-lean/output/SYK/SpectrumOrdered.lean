module

public import SYK.SimpleWitness
public import SYK.SpectrumWeyl
public import SYK.EvenSpace
public import Mathlib.Analysis.Matrix.MeasurableSpace

/-!
# Ordered energies and eigenvectors of a Hermitian family

The energies are in Mathlib's nonincreasing order. We use only compact
quantification over states, so there is no measurable choice of an eigenbasis.
-/

@[expose] public section

noncomputable section

open Matrix WithLp MeasureTheory

namespace SYK

variable {σ : Type*} [Fintype σ] [DecidableEq σ]
variable {H : Matrix σ σ ℂ}

/-- Continuity includes repeated eigenvalues. -/
theorem continuous_ordered_eigenvalues {X : Type*} [TopologicalSpace X] {M : X → Matrix σ σ ℂ}
    (hM : ∀ x, (M x).IsHermitian) (hc : Continuous M) :
    Continuous fun x => (hM x).eigenvalues₀ := by
  exact (Matrix.continuous_eigenvalues₀ (n := σ) (𝕜 := ℂ)).comp (hc.subtype_mk hM)

/-- Every eigenvalue of an actual nonzero eigenvector appears in the ordered list. -/
theorem exists_ordered_index (hH : H.IsHermitian)
    {v : σ → ℂ} (hv : v ≠ 0) {E : ℝ} (he : H *ᵥ v = (E : ℂ) • v) :
    ∃ i, hH.eigenvalues₀ i = E := by
  have hvec : Module.End.HasEigenvector H.toEuclideanLin (E : ℂ) (toLp 2 v) :=
    ⟨Module.End.mem_eigenspace_iff.mpr (congrArg (toLp 2) he),
      (WithLp.toLp_eq_zero 2).ne.mpr hv⟩
  obtain ⟨i, hi⟩ := (Matrix.isSymmetric_toEuclideanLin_iff.mpr hH).exists_eigenvalues_eq
    finrank_euclideanSpace (Module.End.hasEigenvalue_of_hasEigenvector hvec)
  exact ⟨i, Complex.ofReal_injective hi⟩

/-- Each ordered energy has a normalized eigenvector, whether or not it is repeated. -/
theorem exists_ordered_unit (hH : H.IsHermitian) (i : Fin (Fintype.card σ)) :
    ∃ v : σ → ℂ, (∑ x, Complex.normSq (v x)) = 1 ∧
      H *ᵥ v = (hH.eigenvalues₀ i : ℂ) • v := by
  let hT := Matrix.isSymmetric_toEuclideanLin_iff.mpr hH
  let b := hT.eigenvectorBasis finrank_euclideanSpace
  refine ⟨⇑(b i), ?_, congrArg (WithLp.ofLp) (hT.apply_eigenvectorBasis finrank_euclideanSpace i)⟩
  simp_rw [Complex.normSq_eq_norm_sq]
  rw [← EuclideanSpace.norm_sq_eq, b.orthonormal.1 i, one_pow]

/-- At a simple ordered energy each eigenvector is a multiple of the
orthonormal eigenvector, including the zero solution of the eigen-equation. -/
private theorem ordered_proportional (hH : H.IsHermitian)
    (hs : Function.Injective hH.eigenvalues₀)
    (i : Fin (Fintype.card σ)) {v : σ → ℂ} (hv : H *ᵥ v = (hH.eigenvalues₀ i : ℂ) • v) :
    ∃ c : ℂ, toLp 2 v = c •
      ((Matrix.isSymmetric_toEuclideanLin_iff.mpr hH).eigenvectorBasis finrank_euclideanSpace i) := by
  let hT := Matrix.isSymmetric_toEuclideanLin_iff.mpr hH
  let b := hT.eigenvectorBasis finrank_euclideanSpace
  have hT' : H.toEuclideanLin (toLp 2 v) = (hH.eigenvalues₀ i : ℂ) • toLp 2 v :=
    congrArg (toLp 2) hv
  refine ⟨b.repr (toLp 2 v) i, ?_⟩
  conv_lhs => rw [← b.sum_repr (toLp 2 v)]
  rw [Finset.sum_eq_single i]
  · intro j _ hji
    have hz : b.repr (toLp 2 v) j = 0 := by
      by_contra hn
      have he := b.eq_of_repr_ne_zero_of_apply_eq_smul
        (hT.apply_eigenvectorBasis finrank_euclideanSpace) hT' hn
      exact hji (hs (Complex.ofReal_injective he))
    rw [hz, zero_smul]
  · simp

/-- At a simple ordered energy, a nonzero vector spans the *entire* eigenspace. -/
theorem ordered_eigenvector_span (hH : H.IsHermitian)
    (hs : Function.Injective hH.eigenvalues₀) (i : Fin (Fintype.card σ))
    {v w : σ → ℂ} (hv₀ : v ≠ 0) (hv : H *ᵥ v = (hH.eigenvalues₀ i : ℂ) • v)
    (hw : H *ᵥ w = (hH.eigenvalues₀ i : ℂ) • w) :
    ∃ c : ℂ, w = c • v := by
  obtain ⟨a, ha⟩ := ordered_proportional hH hs i hv
  obtain ⟨b, hb⟩ := ordered_proportional hH hs i hw
  have ha₀ : a ≠ 0 := by
    intro he
    rw [he, zero_smul] at ha
    exact hv₀ ((WithLp.toLp_eq_zero 2).mp ha)
  refine ⟨b / a, WithLp.toLp_injective 2 ?_⟩
  change toLp 2 w = (b / a) • toLp 2 v
  rw [hb, ha, smul_smul, div_mul_cancel₀ _ ha₀]

end SYK
