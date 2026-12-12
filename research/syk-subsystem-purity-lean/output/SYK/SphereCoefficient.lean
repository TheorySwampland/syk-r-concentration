module

public import SYK.SphereHaar
public import SYK.Rotation
public import Mathlib.Topology.Instances.Matrix
public import SYK.TwoCopy
public import SYK.SelectionRate

/-!
# A single coefficient of the Atlas spin representation

The input density matrix is fixed independently of the Haar rotation. Only
the first entry of the sorted support is varied in the proof. For arbitrary
unit directions its ordered word is still a product of unitaries, which is
enough for the Riesz-vector bound. No purity or parity assumption on the
density matrix is imposed.
-/

@[expose] public section

noncomputable section
open ResearchAtlas.Foundation.SYK MeasureTheory Matrix
open scoped ComplexOrder RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {n m : ℕ} {ι : Type*} [LinearOrder ι]

/-- Dependence on the directions indexed by the support only. -/
theorem frameCoeff_gamma_congr (ρ : Matrix (Spin n) (Spin n) ℂ)
    (s : Finset ι) {a b : ι → V n} (hab : ∀ i ∈ s, a i = b i) :
    frameCoeff ρ (fun i ↦ gamma (a i)) s = frameCoeff ρ (fun i ↦ gamma (b i)) s := by
  have h : ((s.sort (· ≤ ·)).map (fun i ↦ gamma (a i))) =
      ((s.sort (· ≤ ·)).map (fun i ↦ gamma (b i))) :=
    List.map_congr_left fun i hi ↦ congrArg gamma (hab i ((Finset.mem_sort _).mp hi))
  rw [frameCoeff, frameCoeff, h]

/-- Real linearity in the first direction of the ordered word. -/
theorem frameCoeff_gamma_update (ρ : Matrix (Spin n) (Spin n) ℂ)
    {s : Finset ι} {i : ι} {t : List ι} (hs : s.sort (· ≤ ·) = i :: t)
    (a : ι → V n) :
    ∃ L : V n →ₗ[ℝ] ℝ, ∀ y, frameCoeff ρ (fun j ↦ gamma (Function.update a i y j)) s = L y := by
  by_cases h : Even s.card
  · have hi : i ∉ t := by
      have hn := s.sort_nodup (· ≤ ·)
      rw [hs] at hn
      exact (List.nodup_cons.mp hn).1
    let P := (t.map (fun j ↦ gamma (a j))).prod
    let L : V n →ₗ[ℝ] ℝ := {
      toFun := fun y ↦ (Complex.I ^ (s.card/2) * (ρ * (gamma y * P)).trace).re
      map_add' := by
        intro x y
        simp only [gamma_add, add_mul, mul_add, Matrix.trace_add, Complex.add_re]
      map_smul' := by
        intro r y
        simp only [gamma_smul, smul_mul_assoc, mul_smul_comm, Matrix.trace_smul,
          Complex.smul_re, RingHom.id_apply] }
    refine ⟨L, fun y ↦ ?_⟩
    have ht : (t.map (fun j ↦ gamma (Function.update a i y j))) =
        t.map (fun j ↦ gamma (a j)) := by
      apply List.map_congr_left
      intro j hj
      rw [Function.update_of_ne (show j ≠ i from fun hji ↦ hi (hji ▸ hj))]
    change _ = (Complex.I ^ (s.card/2) * (ρ * (gamma y * P)).trace).re
    simp only [frameCoeff, ite_eq_left h, hs, List.map_cons, ht, Function.update_self, List.prod_cons, P]
  · exact ⟨0, fun y ↦ by simp [frameCoeff, h]⟩

variable [Fintype ι]

/-- A coordinate event is measurable before imposing any orthogonality condition. -/
theorem measurable_frameCoeff_gamma (ρ : Matrix (Spin n) (Spin n) ℂ) (s : Finset ι) :
    Measurable (fun a : ι → V n ↦ frameCoeff ρ (fun i ↦ gamma (a i)) s) := by
  let G := fun a : ι → V n ↦ frameCoeff ρ (fun i ↦ gamma (a i)) s
  change Measurable G
  by_cases heven : Even s.card
  · have hp : Continuous fun a : ι → V n ↦
        ((s.sort (· ≤ ·)).map (fun i ↦ gamma (a i))).prod :=
      continuous_list_prod (f := fun i (a : ι → V n) ↦ gamma (a i)) _
        (fun i _ ↦ continuous_gamma.comp (continuous_apply i))
    have hρc : Continuous (fun _ : ι → V n ↦ ρ) := continuous_const
    simp only [G, frameCoeff, ite_eq_left heven]
    exact (Complex.continuous_re.comp
      (continuous_const.mul (hρc.matrix_mul hp).matrix_trace)).measurable
  · simp only [G, frameCoeff, ite_eq_right heven]
    exact measurable_const

/-- Exact last-column dimension for a nonempty support in any orthonormal family. -/
theorem frameCoeff_gamma_tail (ρ : Matrix (Spin n) (Spin n) ℂ) (hρ : ρ.PosSemidef)
    (htr : ρ.trace = 1) (X : ι → V n) (hX : Orthonormal ℝ X)
    {s : Finset ι} (hs : s ≠ ∅) {x : ℝ} (hx : 0 < x) :
    (orthogonalHaar (V n)).real {R | x < |frameCoeff ρ (fun i ↦ gamma (R (X i))) s|} ≤
      2 * Real.exp (-((2 * (n : ℝ) - s.card + 1) * x^2) / 2) := by
  let G := fun a : ι → V n ↦ frameCoeff ρ (fun i ↦ gamma (a i)) s
  have hG : Measurable G := measurable_frameCoeff_gamma ρ s
  obtain ⟨i, t, hit⟩ : ∃ i t, s.sort (· ≤ ·) = i :: t := by
    cases hl : s.sort (· ≤ ·) with
    | nil =>
      have hlen : s.card = 0 := by rw [← s.length_sort (· ≤ ·), hl, List.length_nil]
      exact (hs (Finset.card_eq_zero.mp hlen)).elim
    | cons i t => exact ⟨i, t, rfl⟩
  have hi : i ∈ s := (Finset.mem_sort (· ≤ ·)).mp (by rw [hit]; simp)
  have hnorm (a : ι → V n) (ha : ∀ i, ‖a i‖ = 1)
      (_ho : Orthonormal ℝ (fun j : s ↦ a j)) : |G a| ≤ 1 :=
    frameCoeff_abs_le_one ρ (fun i ↦ gamma (a i)) hρ htr (fun _ ↦ gamma_hermitian _)
      (fun i ↦ gamma_sq_one (ha i)) s
  have ht := frame_tail_of_component (haar_rightFrame (V n)) haar_measurable_apply hX hi hG
    (fun _ _ h ↦ frameCoeff_gamma_congr ρ s h) (frameCoeff_gamma_update ρ hit) hnorm hx
  have hdim : Module.finrank ℝ (V n) = 2 * n := by
    exact (finrank_euclideanSpace (𝕜 := ℝ) (ι := Fin (2*n))).trans (Fintype.card_fin _)
  rw [hdim, Nat.cast_mul, Nat.cast_ofNat] at ht
  exact ht

/-- A single prefix coefficient, with the common exponent needed by selection (6). -/
theorem rotatedPrefix_tail (h : m ≤ n) (ρ : Matrix (Spin n) (Spin n) ℂ)
    (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) (s : Finset (Fin (2*m))) (hs : s ∈ supports m)
    (x : ℝ) (hx : 0 < x) :
    (orthogonalHaar (V n)).real {R | x < |frameCoeff ρ
        (fun i ↦ gamma (R (EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 h)) 1))) s|} ≤
      2 * Real.exp (-((2 * (n : ℝ) - 2*m + 1) * x^2) / 2) := by
  let X := fun i : Fin (2*m) ↦
    (EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 h)) 1 : V n)
  have hX : Orthonormal ℝ X :=
    EuclideanSpace.orthonormal_single.comp
      (fun i : Fin (2*m) ↦ i.castLE (Nat.mul_le_mul_left 2 h))
      (fun _ _ e ↦ Fin.castLE_inj.mp e)
  have hs' : s.card ≤ 2*m := (Finset.card_le_univ s).trans_eq (Fintype.card_fin _)
  have hsr : (s.card : ℝ) ≤ 2*m := by exact_mod_cast hs'
  refine (frameCoeff_gamma_tail ρ hρ htr X hX ((mem_supports s).mp hs).1 hx).trans ?_
  apply mul_le_mul_of_nonneg_left _ zero_le_two
  rw [Real.exp_le_exp]
  exact div_le_div_of_nonneg_right (neg_le_neg
    (mul_le_mul_of_nonneg_right (by linarith) (sq_nonneg x))) zero_le_two

end SYK
