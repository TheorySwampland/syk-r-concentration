module

public import SYK.SpectrumOrdered
public import SYK.Word
public import ResearchAtlas.Atlas0063SykStrongSubsystemEth.Definition
public import Mathlib.Algebra.Module.Torsion.Free

/-!
# Actual positive-parity spectrum of quartic SYK

The diagonal separation takes place inside the span of the *actual* quartic
couplings. All state predicates are on the original full spin space, and are
defined before any almost-sure argument.
-/

@[expose] public section

noncomputable section

open Matrix MeasureTheory ResearchAtlas.Foundation.SYK
open scoped Classical

namespace SYK

variable {n : ℕ}

theorem evenHamiltonian_hermitian (J : Quartet n → ℝ) : (evenHamiltonian n J).IsHermitian :=
  (hamiltonian_hermitian J).submatrix Subtype.val

/-- Coefficient of a coupling, including the minus sign and variance-one normalization. -/
def evenQuartet (a : Quartet n) : Matrix (EvenSpin n) (EvenSpin n) ℂ :=
  (-(Real.sqrt ((2 * n).choose 4 : ℝ))⁻¹ : ℝ) •
    (quartetProduct a).submatrix Subtype.val Subtype.val

theorem evenHamiltonian_eq_pencil (n : ℕ) :
    evenHamiltonian n = pencil (evenQuartet (n := n)) := by
  funext J
  ext x y
  simp only [evenHamiltonian_apply, hamiltonian, pencil, evenQuartet, quartetProduct,
    Matrix.submatrix_apply, Matrix.sum_apply, Matrix.smul_apply, Finset.smul_sum]
  exact Finset.sum_congr rfl fun a _ => smul_comm _ _ _

theorem continuous_evenHamiltonian (n : ℕ) : Continuous (evenHamiltonian n) := by
  rw [evenHamiltonian_eq_pencil]
  exact continuous_pencil _

/-- Only paired quartets are needed to separate diagonal coordinates. -/
theorem evenQuartet_separates (hn : Odd n) (hn4 : 4 ≤ 2 * n)
    (x y : EvenSpin n) (h : x ≠ y) :
    ∃ a : Quartet n, (evenQuartet a).IsDiag ∧ evenQuartet a x x ≠ evenQuartet a y y := by
  obtain ⟨i,j,hij,hsep⟩ :=
    exists_pair_separating hn x.property y.property (Subtype.val_injective.ne h)
  refine ⟨pairedQuartet hij, ?_, ?_⟩
  · rw [evenQuartet, quartic_pair, siteZ, siteZ, Matrix.diagonal_mul_diagonal]
    exact ((Matrix.isDiag_diagonal _).neg.submatrix Subtype.val_injective).smul _
  · have hc : (-(Real.sqrt ((2 * n).choose 4 : ℝ))⁻¹ : ℝ) ≠ 0 :=
      neg_ne_zero.mpr (inv_ne_zero (Real.sqrt_pos.2 (Nat.cast_pos.mpr
        (Nat.choose_pos hn4))).ne')
    simp only [evenQuartet, Matrix.smul_apply, Matrix.submatrix_apply,
      quartic_pair, Matrix.neg_apply, siteZ, Matrix.diagonal_mul_diagonal,
      Matrix.diagonal_apply_eq]
    intro he
    exact hsep (neg_inj.mp (smul_right_injective ℂ hc he))

/-- All eigenvalues of the positive-parity block are simple almost surely under
the Atlas disorder law, for every odd number of spins with at least four Majoranas. -/
theorem ae_simple_evenHamiltonian (hn : Odd n) (hn4 : 4 ≤ 2 * n) :
    ∀ᵐ J ∂couplingLaw n, Function.Injective (evenHamiltonian_hermitian J).eigenvalues₀ := by
  have hA : ∀ J, (pencil (evenQuartet (n := n)) J).IsHermitian := by
    rw [← evenHamiltonian_eq_pencil]
    exact evenHamiltonian_hermitian
  have hw := exists_simple_pencil_of_diagonal_separation _ hA (evenQuartet_separates hn hn4)
  filter_upwards [ae_simple_gaussianPencil _ hA hw] with J hJ
  rw [simple_iff_separable, evenHamiltonian_eq_pencil]
  exact (simple_iff_separable _).mp hJ

/-- The Atlas sizes start at ten Majoranas. -/
theorem ae_simple_spinCount (j : ℕ) :
    ∀ᵐ J ∂couplingLaw (spinCount j),
      Function.Injective (evenHamiltonian_hermitian J).eigenvalues₀ :=
  ae_simple_evenHamiltonian ⟨2 * (j + 1), by unfold spinCount; omega⟩
    (by unfold spinCount; omega)

/-- The ordered energies of the actual positive-parity block, in decreasing order. -/
def orderedEnergy (n : ℕ) (i : Fin (Fintype.card (EvenSpin n))) (J : Quartet n → ℝ) : ℝ :=
  (evenHamiltonian_hermitian J).eigenvalues₀ i

theorem orderedEnergy_antitone (J : Quartet n → ℝ) :
    Antitone (fun i => orderedEnergy n i J) :=
  (evenHamiltonian_hermitian J).eigenvalues₀_antitone

theorem continuous_orderedEnergy (n : ℕ) (i : Fin (Fintype.card (EvenSpin n))) :
    Continuous (orderedEnergy n i) :=
  (continuous_apply i).comp
    (continuous_ordered_eigenvalues evenHamiltonian_hermitian (continuous_evenHamiltonian n))

theorem measurable_orderedEnergy (n : ℕ) (i : Fin (Fintype.card (EvenSpin n))) :
    Measurable (orderedEnergy n i) := (continuous_orderedEnergy n i).measurable

/-- All unit eigenstates at index `i`. An energy tie repeats the entire unit
sphere of the eigenspace, with no arbitrary choice of basis or phase. -/
def orderedStates (n : ℕ) (i : Fin (Fintype.card (EvenSpin n)))
    (J : Quartet n → ℝ) : Set (Spin n → ℂ) :=
  {ψ | (∑ w, Complex.normSq (ψ w)) = 1 ∧
    (∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) ∧
    (hamiltonian n J).mulVec ψ = (orderedEnergy n i J : ℂ) • ψ}

private theorem sum_even {R : Type*} [AddCommMonoid R] (f : Spin n → R)
    (hf : ∀ w, (∏ j, zSign (w j)) ≠ 1 → f w = 0) :
    ∑ w : EvenSpin n, f w.val = ∑ w, f w :=
  Fintype.sum_of_injective (fun x : EvenSpin n => x.val) Subtype.val_injective
    (fun x => f x.val) f
    (fun w hw => hf w fun h => hw ⟨⟨w,h⟩,rfl⟩) (fun _ => rfl)

/-- Restricting a normalized positive-parity vector preserves its normalization. -/
theorem normSq_restrict_even {ψ : Spin n → ℂ}
    (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) :
    (∑ w : EvenSpin n, Complex.normSq (ψ w.val)) = ∑ w, Complex.normSq (ψ w) :=
  sum_even (fun w => Complex.normSq (ψ w)) fun w hw => by
    rw [eq_zero_of_mul_eq_self_left hw (hp w), map_zero]

theorem mulVec_restrict_even (J : Quartet n → ℝ) {ψ : Spin n → ℂ}
    (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) (w : EvenSpin n) :
    (evenHamiltonian n J *ᵥ (fun x => ψ x.val)) w = (hamiltonian n J *ᵥ ψ) w.val :=
  sum_even (fun x => hamiltonian n J w.val x * ψ x) fun x hx => by
    rw [eq_zero_of_mul_eq_self_left hx (hp x), mul_zero]

theorem restrict_even_ne_zero {ψ : Spin n → ℂ}
    (hψ : (∑ w, Complex.normSq (ψ w)) = 1)
    (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) :
    (fun x : EvenSpin n => ψ x.val) ≠ 0 := by
  intro h
  have hu := (normSq_restrict_even hp).trans hψ
  have hz (x : EvenSpin n) : ψ x.val = 0 := congrFun h x
  simp [hz] at hu

/-- Exact restriction to the principal block recovers an index. No simplicity
or energy-band hypothesis enters this result. -/
theorem exists_orderedEnergy_eq {J : Quartet n → ℝ} {ψ : Spin n → ℂ} {E : ℝ}
    (hψ : (∑ w, Complex.normSq (ψ w)) = 1)
    (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w)
    (he : (hamiltonian n J).mulVec ψ = (E : ℂ) • ψ) :
    ∃ i, orderedEnergy n i J = E := by
  refine exists_ordered_index (evenHamiltonian_hermitian J)
    (restrict_even_ne_zero hψ hp) ?_
  funext x
  exact (mulVec_restrict_even J hp x).trans (congrFun he x.val)

/-- Zero extension embeds the even principal block into the full spin space. -/
def evenExtend (v : EvenSpin n → ℂ) (w : Spin n) : ℂ :=
  if h : (∏ j, zSign (w j)) = 1 then v ⟨w,h⟩ else 0

@[simp] theorem evenExtend_val (v : EvenSpin n → ℂ) (x : EvenSpin n) :
    evenExtend v x.val = v x := dite_eq_left x.property

theorem evenExtend_parity (v : EvenSpin n → ℂ) (w : Spin n) :
    (∏ j, zSign (w j)) * evenExtend v w = evenExtend v w := by
  unfold evenExtend
  split
  · next h => rw [h, one_mul]
  · rw [mul_zero]

theorem hamiltonian_mulVec_parity (J : Quartet n → ℝ) {ψ : Spin n → ℂ}
    (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) (w : Spin n) :
    (∏ j, zSign (w j)) * (hamiltonian n J *ᵥ ψ) w = (hamiltonian n J *ᵥ ψ) w := by
  have hv : parity n *ᵥ ψ = ψ := by
    funext x
    rw [parity, Matrix.mulVec_diagonal]
    exact hp x
  have h : parity n *ᵥ (hamiltonian n J *ᵥ ψ) = hamiltonian n J *ᵥ ψ := by
    rw [Matrix.mulVec_mulVec, parity_comm_hamiltonian, ← Matrix.mulVec_mulVec, hv]
  have h' := congrFun h w
  rwa [parity, Matrix.mulVec_diagonal] at h'

theorem hamiltonian_evenExtend (J : Quartet n → ℝ) (v : EvenSpin n → ℂ) :
    (hamiltonian n J *ᵥ evenExtend v) = evenExtend (evenHamiltonian n J *ᵥ v) := by
  funext w
  by_cases hw : (∏ j, zSign (w j)) = 1
  · let x : EvenSpin n := ⟨w,hw⟩
    change (hamiltonian n J *ᵥ evenExtend v) x.val = evenExtend _ x.val
    rw [← mulVec_restrict_even J (evenExtend_parity v), evenExtend_val]
    simp only [evenExtend_val]
  · rw [eq_zero_of_mul_eq_self_left hw
      (hamiltonian_mulVec_parity J (evenExtend_parity v) w), evenExtend, dite_eq_right hw]

/-- Every ordered energy is actually realized in the full positive sector. -/
theorem orderedStates_nonempty (n : ℕ) (i : Fin (Fintype.card (EvenSpin n)))
    (J : Quartet n → ℝ) : (orderedStates n i J).Nonempty := by
  obtain ⟨v, hv, he⟩ := exists_ordered_unit (evenHamiltonian_hermitian J) i
  refine ⟨evenExtend v, ?_, evenExtend_parity v, ?_⟩
  · rw [← normSq_restrict_even (evenExtend_parity v)]
    simpa only [evenExtend_val] using hv
  · rw [hamiltonian_evenExtend, he]
    funext w
    simp only [evenExtend, Pi.smul_apply, orderedEnergy]
    split <;> simp

/-- No uniqueness assertion is made on the exceptional set of collisions. -/
theorem orderedStates_phase_same {J : Quartet n → ℝ}
    (hs : Function.Injective (evenHamiltonian_hermitian J).eigenvalues₀)
    (i : Fin (Fintype.card (EvenSpin n))) {ψ φ : Spin n → ℂ}
    (hψ : ψ ∈ orderedStates n i J) (hφ : φ ∈ orderedStates n i J) :
    ∃ c : ℂ, ‖c‖ = 1 ∧ φ = c • ψ := by
  have hres (u : Spin n → ℂ) (hu : u ∈ orderedStates n i J) :
      evenHamiltonian n J *ᵥ (fun x => u x.val) =
        (orderedEnergy n i J : ℂ) • (fun x => u x.val) := by
    funext x
    exact (mulVec_restrict_even J hu.2.1 x).trans (congrFun hu.2.2 x.val)
  obtain ⟨c, hc⟩ := ordered_eigenvector_span (evenHamiltonian_hermitian J)
    hs i (restrict_even_ne_zero hψ.1 hψ.2.1) (hres ψ hψ) (hres φ hφ)
  have he : φ = c • ψ := by
    funext w
    by_cases hw : (∏ j, zSign (w j)) = 1
    · exact congrFun hc ⟨w,hw⟩
    · rw [Pi.smul_apply, eq_zero_of_mul_eq_self_left hw (hφ.2.1 w),
        eq_zero_of_mul_eq_self_left hw (hψ.2.1 w), smul_zero]
  have hn := hφ.1
  rw [he] at hn
  simp only [Pi.smul_apply, smul_eq_mul, map_mul, ← Finset.mul_sum, hψ.1, mul_one] at hn
  exact ⟨c, by rw [Complex.norm_def, hn, Real.sqrt_one], he⟩

/-- One null set suffices simultaneously for every index and all its vectors. -/
theorem ae_orderedStates_phase_same (j : ℕ) :
    ∀ᵐ J ∂couplingLaw (spinCount j), ∀ i, ∀ ψ ∈ orderedStates (spinCount j) i J,
      ∀ φ ∈ orderedStates (spinCount j) i J, ∃ c : ℂ, ‖c‖ = 1 ∧ φ = c • ψ := by
  filter_upwards [ae_simple_spinCount j] with J hJ
  exact fun i _ hψ _ hφ => orderedStates_phase_same hJ i hψ hφ

end SYK
