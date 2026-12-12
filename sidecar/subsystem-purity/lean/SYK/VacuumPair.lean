module

public import SYK.Vacuum
public import SYK.Phase
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.List.Induction
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# A finite-error vacuum lower bound

Only supports made of whole pairs enter this lower bound. Move the creation
part of the penultimate Majorana to the left end of the word. Its vacuum
row vanishes there. Every crossing contributes at most twice the absolute
cross-covariance with that *first* member of the last pair. In particular no
smallness condition on the cross-covariances of the second member is needed.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK Matrix
open scoped Matrix InnerProductSpace ComplexOrder

namespace SYK

variable {m n : ℕ}

private lemma vacuum_matrix_list_unitary {ι : Type*} (x : ι → V n)
    (hx : ∀ i, ‖x i‖ = 1) (l : List ι) :
    (l.map (fun i => gamma (x i))).prod ∈ unitaryGroup (Spin n) ℂ := by
  induction l with
  | nil => exact (unitaryGroup _ _).one_mem
  | cons i l ih =>
    exact (unitaryGroup _ _).mul_mem (gamma_unitary (hx i)) ih

/-- Crossing a creator through a word with uniformly small contractions. -/
theorem vacuum_creator_estimate {ι : Type*} (x : ι → V n)
    (hx : ∀ i, ‖x i‖ = 1) (u : V n) (l : List ι) {δ : ℝ}
    (horth : ∀ i ∈ l, inner ℝ u (x i) = 0)
    (hcross : ∀ i ∈ l, |inner ℝ (vacuumDirection n u) (x i)| ≤ δ)
    (B : Matrix (Spin n) (Spin n) ℂ) (hB : B ∈ unitaryGroup (Spin n) ℂ) :
    ‖((l.map (fun i => gamma (x i))).prod * vacuumCreator u * B)
      (vacuumWord n) (vacuumWord n)‖ ≤ 2 * (l.length : ℝ) * δ := by
  revert horth hcross B
  induction l using List.reverseRecOn with
  | nil => simp [vacuumCreator_row]
  | append_singleton l i ih =>
    intro horth hcross B hB
    let A := (l.map (fun k => gamma (x k))).prod
    let z := vacuumWord n
    let d := inner ℝ (vacuumDirection n u) (x i)
    have hil : i ∈ l ++ [i] := by simp
    have hAB : A * B ∈ unitaryGroup (Spin n) ℂ :=
      (unitaryGroup _ _).mul_mem (vacuum_matrix_list_unitary x hx l) hB
    have he : A * gamma (x i) * vacuumCreator u * B =
        (2 * (d : ℂ)) • (A * B) - A * vacuumCreator u * (gamma (x i) * B) := by
      have hc := eq_sub_of_add_eq' (vacuumCreator_car u (x i) (horth i hil))
      rw [Matrix.mul_assoc A (gamma (x i)), hc, mul_sub, sub_mul, Matrix.mul_smul,
        mul_one, Matrix.smul_mul, ← Matrix.mul_assoc A (vacuumCreator u), Matrix.mul_assoc (A * vacuumCreator u) (gamma (x i)) B]
    have hi := ih (fun j hj => horth j (List.mem_append_left _ hj))
      (fun j hj => hcross j (List.mem_append_left _ hj)) _
      ((unitaryGroup _ _).mul_mem (gamma_unitary (hx i)) hB)
    have hd : ‖(2 * (d : ℂ)) * (A * B) z z‖ ≤ 2 * δ := by
      rw [norm_mul, norm_mul, Complex.norm_two, Complex.norm_real, Real.norm_eq_abs]
      exact (mul_le_of_le_one_right (by positivity)
        (entry_norm_bound_of_unitary hAB z z)).trans
          (mul_le_mul_of_nonneg_left (hcross i hil) (by norm_num))
    rw [List.map_append, List.prod_append, List.map_singleton, List.prod_singleton,
      he, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
    refine (norm_sub_le _ _).trans ((add_le_add hd hi).trans_eq ?_)
    simp only [List.length_append, List.length_singleton, Nat.cast_add, Nat.cast_one]
    ring

/-- The finite-error last-pair step of Wick contraction. -/
theorem vacuum_pair_estimate {ι : Type*} (x : ι → V n)
    (hx : ∀ i, ‖x i‖ = 1) (u v : V n) (hv : ‖v‖ = 1) (huv : inner ℝ u v = 0)
    (l : List ι) {δ : ℝ}
    (horth : ∀ i ∈ l, inner ℝ u (x i) = 0)
    (hcross : ∀ i ∈ l, |inner ℝ (vacuumDirection n u) (x i)| ≤ δ) :
    let A := (l.map (fun k => gamma (x k))).prod
    let z := vacuumWord n
    ‖(A * gamma u * gamma v) z z - Complex.I * (inner ℝ (vacuumDirection n u) v : ℂ) *
      A z z‖ ≤ (l.length : ℝ) * δ := by
  have h := vacuum_creator_estimate x hx u l horth hcross (gamma v) (gamma_unitary hv)
  rw [vacuum_last_pair _ u v huv, norm_mul, norm_mul, Complex.norm_two, Complex.norm_I,
    mul_one, mul_assoc (2 : ℝ) (l.length : ℝ) δ] at h
  exact le_of_mul_le_mul_left h (by norm_num : 0 < (2 : ℝ))

/-- Support of an ordered product of complete pairs. -/
def vacuumSupport (s : Finset (Fin m)) : Finset (Fin (2*m)) :=
  s.biUnion fun i => {evenIndex i, oddIndex i}

theorem mem_vacuumSupport (s : Finset (Fin m)) (i : Fin (2*m)) :
    i ∈ vacuumSupport s ↔ ∃ k ∈ s, i = evenIndex k ∨ i = oddIndex k := by
  simp [vacuumSupport]

theorem vacuumSupport_injective :
    Function.Injective (vacuumSupport (m := m)) := by
  have h (s : Finset (Fin m)) (j : Fin m) : evenIndex j ∈ vacuumSupport s ↔ j ∈ s := by
    rw [mem_vacuumSupport]
    refine ⟨?_, fun hj => ⟨j, hj, Or.inl rfl⟩⟩
    rintro ⟨i, hi, he | he⟩
    · have hji : j = i := by simpa using congrArg site he
      exact hji.symm ▸ hi
    · have ht := congrArg Fin.val he
      simp only [evenIndex, oddIndex] at ht
      omega
  intro s t hst
  ext i
  rw [← h, hst, h]

private lemma vacuumSupport_prev {s : Finset (Fin m)} {j : Fin m}
    (hj : ∀ i ∈ s, i < j) {i : Fin (2*m)} (hi : i ∈ vacuumSupport s) : i < evenIndex j := by
  rcases (mem_vacuumSupport s i).mp hi with ⟨k, hk, rfl | rfl⟩
  · have h := hj k hk
    simp only [Fin.lt_def, evenIndex]
    omega
  · have h := hj k hk
    simp only [Fin.lt_def, evenIndex, oddIndex]
    omega

private lemma vacuumSupport_append {s : Finset (Fin m)} {j : Fin m}
    (hj : ∀ i ∈ s, i < j) :
    (vacuumSupport (insert j s)).sort (· ≤ ·) =
      (vacuumSupport s).sort (· ≤ ·) ++ [evenIndex j, oddIndex j] := by
  have heo : evenIndex j < oddIndex j := by simp [Fin.lt_def, evenIndex, oddIndex]
  have hsort : ((vacuumSupport s).sort (· ≤ ·) ++ [evenIndex j, oddIndex j]).SortedLT := by
    refine List.sortedLT_append.mpr ⟨Finset.sortedLT_sort _, ?_, ?_⟩
    · simp [List.sortedLT_iff_pairwise, heo]
    · intro i hi k hk
      have h := vacuumSupport_prev hj ((Finset.mem_sort (· ≤ ·)).mp hi)
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hk
      rcases hk with rfl | rfl
      · exact h
      · exact h.trans heo
  have he : vacuumSupport (insert j s) =
      ((vacuumSupport s).sort (· ≤ ·) ++ [evenIndex j, oddIndex j]).toFinset := by
    ext i
    simp [mem_vacuumSupport, or_assoc]
  rw [he, hsort.sort_toFinset]

theorem vacuumSupport_card (s : Finset (Fin m)) :
    (vacuumSupport s).card = 2 * s.card := by
  induction s using Finset.induction_on_max with
  | empty => simp [vacuumSupport]
  | insert i s hi ih =>
    have his : i ∉ s := fun hh => lt_irrefl _ (hi i hh)
    have h := congrArg List.length (vacuumSupport_append hi)
    simp only [Finset.length_sort, List.length_append, List.length_cons, List.length_nil] at h
    rw [h, ih, Finset.card_insert_of_notMem his]
    omega

def pairedAmplitude (x : Fin (2*m) → V n) (s : Finset (Fin m)) : ℂ :=
  (((vacuumSupport s).sort (· ≤ ·)).map (fun i => gamma (x i))).prod
    (vacuumWord n) (vacuumWord n)

lemma pairedAmplitude_abs (x : Fin (2*m) → V n) (hx : Orthonormal ℝ x)
    (s : Finset (Fin m)) :
    |frameCoeff (vacuumDensity n) (fun i => gamma (x i)) (vacuumSupport s)| =
      ‖pairedAmplitude x s‖ := by
  have he : Even (vacuumSupport s).card := by rw [vacuumSupport_card]; exact even_two.mul_right _
  obtain ⟨hh, -, hac⟩ := gamma_orthonormal hx
  unfold pairedAmplitude
  rw [← Real.norm_eq_abs, ← Complex.norm_real,
    ofReal_frameCoeff _ _ (vacuumDensity_posSemidef n).isHermitian hh hac he,
    vacuumDensity_expect, norm_mul, norm_pow, Complex.norm_I, one_pow, one_mul]

/-- Lower bound for one paired minor, with no upper or sign constraint
on the in-pair covariances. -/
theorem vacuum_paired_coeff_lower (x : Fin (2*m) → V n) (hx : Orthonormal ℝ x)
    {b δ : ℝ} (hb : 0 ≤ b) (hb1 : b ≤ 1) (hd : 0 ≤ δ)
    (hpair : ∀ j : Fin m, b ≤ |inner ℝ (vacuumDirection n (x (evenIndex j))) (x (oddIndex j))|)
    (hcross : ∀ (j : Fin m) (i : Fin (2*m)), i < evenIndex j →
      |inner ℝ (vacuumDirection n (x (evenIndex j))) (x i)| ≤ δ)
    (s : Finset (Fin m)) :
    b ^ s.card ≤ |frameCoeff (vacuumDensity n) (fun i => gamma (x i)) (vacuumSupport s)| +
      (s.card : ℝ) * (2 * (m : ℝ) * δ) := by
  rw [pairedAmplitude_abs x hx]
  induction s using Finset.induction_on_max with
  | empty => simp [pairedAmplitude, vacuumSupport]
  | insert j s hj ih =>
    have hjs : j ∉ s := fun hh => lt_irrefl _ (hj j hh)
    let u := x (evenIndex j)
    let v := x (oddIndex j)
    let d := inner ℝ (vacuumDirection n u) v
    let z := vacuumWord n
    let l := (vacuumSupport s).sort (· ≤ ·)
    let A := (l.map (fun k => gamma (x k))).prod
    have heo : evenIndex j < oddIndex j := by simp [Fin.lt_def, evenIndex, oddIndex]
    have hprev (i : Fin (2*m)) (hi : i ∈ l) : i < evenIndex j :=
      vacuumSupport_prev hj ((Finset.mem_sort (· ≤ ·)).mp hi)
    have hap : pairedAmplitude x (insert j s) = (A * gamma u * gamma v) z z := by
      rw [pairedAmplitude, vacuumSupport_append hj, List.map_append, List.prod_append,
        List.map_cons, List.map_cons, List.map_nil, List.prod_cons, List.prod_cons,
        List.prod_nil, mul_one, ← Matrix.mul_assoc]
    have hest : ‖pairedAmplitude x (insert j s) -
        Complex.I * (d : ℂ) * pairedAmplitude x s‖ ≤ (l.length : ℝ) * δ := by
      rw [hap]
      exact vacuum_pair_estimate x hx.1 u v (hx.1 _) (hx.2 heo.ne) l
        (fun i hi => hx.2 (hprev i hi).ne') (fun i hi => hcross j i (hprev i hi))
    have hlen : (l.length : ℝ) ≤ 2 * (m : ℝ) := by
      have hl : l.length ≤ 2 * m := by
        rw [show l.length = (vacuumSupport s).card from Finset.length_sort (· ≤ ·)]
        simpa using Finset.card_le_univ (vacuumSupport s)
      exact_mod_cast hl
    have hstep : ‖pairedAmplitude x s‖ * b ≤
        ‖pairedAmplitude x (insert j s)‖ + 2 * (m : ℝ) * δ := by
      calc
        _ ≤ ‖pairedAmplitude x s‖ * |d| :=
          mul_le_mul_of_nonneg_left (hpair j) (norm_nonneg _)
        _ = ‖Complex.I * (d : ℂ) * pairedAmplitude x s‖ := by
          rw [norm_mul, norm_mul, Complex.norm_I, one_mul, Complex.norm_real,
            Real.norm_eq_abs, mul_comm]
        _ ≤ ‖pairedAmplitude x (insert j s)‖ +
            ‖pairedAmplitude x (insert j s) - Complex.I * (d : ℂ) * pairedAmplitude x s‖ := by
          simpa only [sub_sub_cancel] using norm_sub_le (pairedAmplitude x (insert j s))
            (pairedAmplitude x (insert j s) - Complex.I * (d : ℂ) * pairedAmplitude x s)
        _ ≤ _ := add_le_add_right (hest.trans (mul_le_mul_of_nonneg_right hlen hd)) _
    rw [Finset.card_insert_of_notMem hjs, pow_succ, Nat.cast_add, Nat.cast_one]
    calc
      _ ≤ (‖pairedAmplitude x s‖ + (s.card : ℝ) * (2 * m * δ)) * b :=
        mul_le_mul_of_nonneg_right ih hb
      _ ≤ _ := by
        have herr := mul_le_of_le_one_right
          (show 0 ≤ (s.card : ℝ) * (2 * (m : ℝ) * δ) by positivity) hb1
        linarith only [hstep, herr]

/-- Explicit loss from at most `m` contractions in each of `2^m` paired minors. -/
def vacuumLoss (m : ℕ) : ℝ := (2 : ℝ) ^ m * (4 * (m : ℝ) ^ 2)

theorem vacuumLoss_nonneg (m : ℕ) : 0 ≤ vacuumLoss m := by
  unfold vacuumLoss
  positivity

private theorem vacuum_pair_square {a c d : ℝ} (ha : 0 ≤ a) (ha1 : a ≤ 1) (hd : 0 ≤ d)
    (h : a ≤ |c| + d) : a^2 - 2 * d ≤ c^2 := by
  have ha2 := mul_le_mul_of_nonneg_left h ha
  have h3 := mul_le_of_le_one_left hd ha1
  nlinarith only [ha2, h3, sq_nonneg (a - |c|), sq_abs c]

/-- Deterministic vacuum part of purity.md (2). The volume and the error
tolerance are separate finite-dimensional parameters. -/
theorem vacuum_purity_lower (x : Fin (2*m) → V n) (hx : Orthonormal ℝ x)
    {b δ : ℝ} (hb : 0 ≤ b) (hb1 : b ≤ 1) (hd : 0 ≤ δ)
    (hpair : ∀ j : Fin m, b ≤ |inner ℝ (vacuumDirection n (x (evenIndex j))) (x (oddIndex j))|)
    (hcross : ∀ (j : Fin m) (i : Fin (2*m)), i < evenIndex j →
      |inner ℝ (vacuumDirection n (x (evenIndex j))) (x i)| ≤ δ) :
    (1+b^2)^m - vacuumLoss m * δ ≤
      ∑ s, frameCoeff (vacuumDensity n) (fun i => gamma (x i)) s ^ 2 := by
  let F := frameCoeff (vacuumDensity n) (fun i => gamma (x i))
  have hsq (s : Finset (Fin m)) :
      (b ^ 2) ^ s.card - 4 * (m : ℝ)^2 * δ ≤ F (vacuumSupport s)^2 := by
    have hc : (s.card : ℝ) ≤ m := by
      exact_mod_cast (show s.card ≤ m by simpa using Finset.card_le_univ s)
    have hs := vacuum_pair_square (pow_nonneg hb s.card) (pow_le_one₀ hb hb1)
      (by positivity : 0 ≤ (s.card : ℝ) * (2 * (m : ℝ) * δ))
      (vacuum_paired_coeff_lower x hx hb hb1 hd hpair hcross s)
    rw [← pow_mul, Nat.mul_comm, pow_mul]
    refine le_trans ?_ hs
    have hmul := mul_le_mul_of_nonneg_right hc (show 0 ≤ 2 * (m : ℝ) * δ by positivity)
    linarith only [hmul]
  have hprod : (1+b^2)^m = ∑ s : Finset (Fin m), (b ^ 2) ^ s.card := by
    have he := Finset.prod_one_add (f := fun _ : Fin m => b ^ 2) Finset.univ
    rw [Finset.powerset_univ] at he
    refine Eq.trans ?_ (he.trans ?_)
    · have hp := Finset.prod_const (s := (Finset.univ : Finset (Fin m))) (b := 1 + b^2)
      rw [Finset.card_univ, Fintype.card_fin] at hp
      exact hp.symm
    · exact Finset.sum_congr rfl fun s _ => Finset.prod_const (s := s) (b := b^2)
  calc
    _ = ∑ s : Finset (Fin m), ((b ^ 2) ^ s.card - 4 * (m : ℝ)^2 * δ) := by
      rw [hprod, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
        Fintype.card_finset, Fintype.card_fin, nsmul_eq_mul, vacuumLoss]
      push_cast
      ring
    _ ≤ ∑ s : Finset (Fin m), F (vacuumSupport s) ^ 2 := Finset.sum_le_sum fun s _ => hsq s
    _ = ∑ t ∈ Finset.univ.image (vacuumSupport (m := m)), F t ^ 2 :=
      (Finset.sum_image (f := fun t => F t ^ 2) vacuumSupport_injective.injOn).symm
    _ ≤ ∑ t, F t ^ 2 :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun t _ _ => sq_nonneg _)

end SYK
