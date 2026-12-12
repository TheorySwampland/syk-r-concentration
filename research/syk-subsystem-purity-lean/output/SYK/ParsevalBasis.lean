/-
The coefficient test and dimension count below generalize the proof pattern
of Google DeepMind, PaperLib/LinearAlgebra/QuantumInformation/PauliBasis.lean
at 6fbdced1 (Apache-2.0, see license/PaperLib). The family need not consist
of Pauli matrices, the unnormalized trace scale may be arbitrary, and the
coefficient formula is for a pair of matrices.
-/
module

public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.LinearAlgebra.Matrix.Hermitian
public import Mathlib.LinearAlgebra.Matrix.Trace
public import Mathlib.Basic.Complex.BigOperators
public import Mathlib.Data.Fintype.Powerset

/-!
# A finite trace-orthogonal basis

The local ordered Majorana words will provide the family. Their adjoints
pair with the words under the *unnormalized* complex trace.
-/

@[expose] public section

noncomputable section

open Matrix
open scoped Matrix

namespace SYK

variable {ι σ : Type*} [Fintype ι] [DecidableEq ι] [Fintype σ]

/-- A trace-orthogonal family is linearly independent. -/
theorem linearIndependent_trace_family (W : ι → Matrix σ σ ℂ)
    {d : ℂ} (hd : d ≠ 0)
    (hW : ∀ i j, ((W i)ᴴ * W j).trace = if i = j then d else 0) :
    LinearIndependent ℂ W := by
  rw [Fintype.linearIndependent_iff]
  intro c hc i
  have ht := congrArg (fun A : Matrix σ σ ℂ => ((W i)ᴴ * A).trace) hc
  simp only [Matrix.mul_sum, Matrix.mul_smul, trace_sum, trace_smul, smul_eq_mul,
    hW, mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ite_true, trace_zero] at ht
  exact (mul_eq_zero.mp ht).resolve_right hd

/-- The count of words suffices for completeness, without constructing
a normalized family or picking an ordering of the spin basis. -/
theorem trace_family_expansion (W : ι → Matrix σ σ ℂ)
    {d : ℂ} (hd : d ≠ 0)
    (hW : ∀ i j, ((W i)ᴴ * W j).trace = if i = j then d else 0)
    (hc : Fintype.card ι = Fintype.card σ * Fintype.card σ)
    (A : Matrix σ σ ℂ) :
    d • A = ∑ i, ((W i)ᴴ * A).trace • W i := by
  have hdim : Fintype.card ι = Module.finrank ℂ (Matrix σ σ ℂ) := by
    rw [Module.finrank_matrix, Module.finrank_self, mul_one, hc]
  have hs := (linearIndependent_trace_family W hd hW).span_eq_top_of_card_eq_finrank' hdim
  obtain ⟨c, rfl⟩ := (Submodule.mem_span_range_iff_exists_fun ℂ (v := W) (x := A)).mp
    (by rw [hs]; exact Submodule.mem_top)
  rw [Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Matrix.mul_sum, Matrix.mul_smul, trace_sum, trace_smul, smul_eq_mul,
    hW, mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ite_true, smul_smul]
  rw [mul_comm d]

/-- Bilinear trace pairing in the dual bases. -/
theorem trace_family_pairing (W : ι → Matrix σ σ ℂ)
    {d : ℂ} (hd : d ≠ 0)
    (hW : ∀ i j, ((W i)ᴴ * W j).trace = if i = j then d else 0)
    (hc : Fintype.card ι = Fintype.card σ * Fintype.card σ)
    (A B : Matrix σ σ ℂ) :
    d * (A * B).trace = ∑ i, ((W i)ᴴ * A).trace * (B * W i).trace := by
  change d • (A * B).trace = _
  rw [← trace_smul, ← Matrix.smul_mul, trace_family_expansion W hd hW hc,
    Matrix.sum_mul, trace_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Matrix.smul_mul, trace_smul, smul_eq_mul, trace_mul_comm (W i) B]

/-- For Hermitian matrices the coefficients enter by absolute square,
even when the individual unphased words are skew-Hermitian. -/
theorem trace_family_normSq (W : ι → Matrix σ σ ℂ)
    {d : ℝ} (hd : d ≠ 0)
    (hW : ∀ i j, ((W i)ᴴ * W j).trace = if i = j then (d : ℂ) else 0)
    (hc : Fintype.card ι = Fintype.card σ * Fintype.card σ)
    (A : Matrix σ σ ℂ) (hA : A.IsHermitian) :
    d * (A * A).trace.re = ∑ i, Complex.normSq (A * W i).trace := by
  have ht := trace_family_pairing W (Complex.ofReal_ne_zero.mpr hd) hW hc A A
  have hf (i : ι) : ((W i)ᴴ * A).trace * (A * W i).trace =
      ((Complex.normSq (A * W i).trace : ℝ) : ℂ) := by
    rw [Complex.normSq_eq_conj_mul_self, ← Complex.star_def, ← trace_conjTranspose,
      Matrix.conjTranspose_mul, hA.eq]
  simp_rw [hf] at ht
  simpa only [Complex.re_sum, Complex.ofReal_re, Complex.re_ofReal_mul] using
    congrArg Complex.re ht

end SYK
