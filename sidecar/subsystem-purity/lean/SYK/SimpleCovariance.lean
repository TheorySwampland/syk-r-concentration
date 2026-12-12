module

public import SYK.SimpleEven
public import SYK.QuarticTrace
public import Mathlib.Basic.Complex.BigOperators

/-!
# Pointwise covariance of ordered energies and entire eigenspaces

All statements hold on the collision set too. The positive block is taken
before comparing the characteristic polynomials. A unitary may be fixed
separately for each orthogonal transformation.
-/

@[expose] public section

noncomputable section

open Matrix ResearchAtlas.Foundation.SYK
open scoped Matrix

namespace SYK

variable {n : ℕ} {J J' : Quartet n → ℝ} {U : Matrix (Spin n) (Spin n) ℂ}

theorem normSq_sum_mulVec_unitary {σ : Type*} [Fintype σ] [DecidableEq σ]
    {W : Matrix σ σ ℂ} (hW : W ∈ Matrix.unitaryGroup σ ℂ) (v : σ → ℂ) :
    ∑ x, Complex.normSq ((W *ᵥ v) x) = ∑ x, Complex.normSq (v x) := by
  have hcast (w : σ → ℂ) : ((∑ x, Complex.normSq (w x) : ℝ) : ℂ) = star w ⬝ᵥ w := by
    simp only [Complex.ofReal_sum, Complex.normSq_eq_conj_mul_self,
      dotProduct, Pi.star_apply, Complex.star_def]
  have hWW : Wᴴ * W = 1 := Unitary.star_mul_self_of_mem hW
  apply Complex.ofReal_injective
  rw [hcast, hcast, Matrix.star_mulVec, ← Matrix.dotProduct_mulVec, Matrix.mulVec_mulVec,
    hWW, Matrix.one_mulVec]

theorem parity_intertwine_adjoint (hP : U * parity n = parity n * U) :
    Uᴴ * parity n = parity n * Uᴴ := by
  have h := congrArg Matrix.conjTranspose hP.symm
  rwa [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, (parity_hermitian n).eq] at h

theorem hamiltonian_intertwine_adjoint
    (hH : U * hamiltonian n J = hamiltonian n J' * U) :
    Uᴴ * hamiltonian n J' = hamiltonian n J * Uᴴ := by
  have h := congrArg Matrix.conjTranspose hH.symm
  rwa [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, (hamiltonian_hermitian J).eq,
    (hamiltonian_hermitian J').eq] at h

theorem evenHamiltonian_charpoly_eq_of_intertwine
    (hU : U ∈ Matrix.unitaryGroup (Spin n) ℂ)
    (hP : U * parity n = parity n * U)
    (hH : U * hamiltonian n J = hamiltonian n J' * U) :
    (evenHamiltonian n J).charpoly = (evenHamiltonian n J').charpoly := by
  have hUV : U * Uᴴ = 1 := Unitary.mul_star_self_of_mem hU
  have hVU : Uᴴ * U = 1 := Unitary.star_mul_self_of_mem hU
  have hBC : positiveBlock U * positiveBlock Uᴴ = 1 := by
    rw [← positiveBlock_mul hP.symm, hUV, positiveBlock_one]
  have hCB : positiveBlock Uᴴ * positiveBlock U = 1 := by
    rw [← positiveBlock_mul (parity_intertwine_adjoint hP).symm, hVU, positiveBlock_one]
  have hblock : positiveBlock U * evenHamiltonian n J =
      evenHamiltonian n J' * positiveBlock U := by
    change positiveBlock U * positiveBlock (hamiltonian n J) =
      positiveBlock (hamiltonian n J') * positiveBlock U
    rw [← positiveBlock_mul hP.symm, ← positiveBlock_mul (parity_comm_hamiltonian J'), hH]
  calc
    _ = ((positiveBlock Uᴴ * positiveBlock U) * evenHamiltonian n J).charpoly := by
      rw [hCB, one_mul]
    _ = _ := by
      rw [Matrix.mul_assoc, hblock, Matrix.charpoly_mul_comm,
        Matrix.mul_assoc, hBC, mul_one]

/-- The ordering comparison uses the sorted list of roots, with multiplicities. -/
theorem orderedEnergy_eq_of_charpoly_eq
    (hc : (evenHamiltonian n J).charpoly = (evenHamiltonian n J').charpoly)
    (i : Fin (Fintype.card (EvenSpin n))) : orderedEnergy n i J = orderedEnergy n i J' := by
  have h : (evenHamiltonian_hermitian J).eigenvalues₀ =
      (evenHamiltonian_hermitian J').eigenvalues₀ := by
    rw [← List.ofFn_inj, ← (evenHamiltonian_hermitian J).sort_roots_charpoly_eq_eigenvalues₀,
      ← (evenHamiltonian_hermitian J').sort_roots_charpoly_eq_eigenvalues₀, hc]
  exact congrFun h i

theorem orderedEnergy_eq_of_intertwine
    (hU : U ∈ Matrix.unitaryGroup (Spin n) ℂ)
    (hP : U * parity n = parity n * U)
    (hH : U * hamiltonian n J = hamiltonian n J' * U)
    (i : Fin (Fintype.card (EvenSpin n))) : orderedEnergy n i J = orderedEnergy n i J' :=
  orderedEnergy_eq_of_charpoly_eq (evenHamiltonian_charpoly_eq_of_intertwine hU hP hH) i

theorem orderedStates_map_of_intertwine
    (hU : U ∈ Matrix.unitaryGroup (Spin n) ℂ)
    (hP : U * parity n = parity n * U)
    (hH : U * hamiltonian n J = hamiltonian n J' * U)
    (i : Fin (Fintype.card (EvenSpin n))) {ψ : Spin n → ℂ} (hψ : ψ ∈ orderedStates n i J) :
    U *ᵥ ψ ∈ orderedStates n i J' := by
  refine ⟨(normSq_sum_mulVec_unitary hU ψ).trans hψ.1, ?_, ?_⟩
  · have hp : parity n *ᵥ ψ = ψ := by
      funext w
      rw [parity, Matrix.mulVec_diagonal]
      exact hψ.2.1 w
    have hp' : parity n *ᵥ (U *ᵥ ψ) = U *ᵥ ψ := by
      rw [Matrix.mulVec_mulVec, ← hP, ← Matrix.mulVec_mulVec, hp]
    intro w
    have h := congrFun hp' w
    rwa [parity, Matrix.mulVec_diagonal] at h
  · rw [Matrix.mulVec_mulVec, ← hH, ← Matrix.mulVec_mulVec, hψ.2.2, Matrix.mulVec_smul,
      orderedEnergy_eq_of_intertwine hU hP hH i]

theorem orderedStates_image_of_intertwine
    (hU : U ∈ Matrix.unitaryGroup (Spin n) ℂ)
    (hP : U * parity n = parity n * U)
    (hH : U * hamiltonian n J = hamiltonian n J' * U)
    (i : Fin (Fintype.card (EvenSpin n))) :
    (fun ψ => U *ᵥ ψ) '' orderedStates n i J = orderedStates n i J' := by
  apply Set.Subset.antisymm
  · rintro _ ⟨ψ,hψ,rfl⟩
    exact orderedStates_map_of_intertwine hU hP hH i hψ
  · intro φ hφ
    have hU' : Uᴴ ∈ Matrix.unitaryGroup (Spin n) ℂ := Unitary.star_mem hU
    have hUV : U * Uᴴ = 1 := Unitary.mul_star_self_of_mem hU
    refine ⟨Uᴴ *ᵥ φ, orderedStates_map_of_intertwine hU' (parity_intertwine_adjoint hP)
      (hamiltonian_intertwine_adjoint hH) i hφ, ?_⟩
    change U *ᵥ (Uᴴ *ᵥ φ) = φ
    rw [Matrix.mulVec_mulVec, hUV, Matrix.one_mulVec]

end SYK
