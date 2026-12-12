module

public import SYK.RotationForm
public import SYK.ParsevalContraction
import Mathlib.Data.List.Nodup

/-!
# Bridge to ordered coefficient lists (draft)

This is outside the build graph until reviewed. Repeated indices are zero
because the real angular form is alternating, including the leading pair
of repeated indices that appears on the diagonal of the skew contraction.
-/

@[expose] public section
noncomputable section

namespace SYK

variable {ι : Type*} [LinearOrder ι] {n : ℕ}

theorem angularForm_eq_orderedCoeff (ρ : SpinMat n) {f : ι → V n}
    (hf : Orthonormal ℝ f) (l : List ι) :
    angularForm ρ l.length (f ∘ l.get) = orderedCoeff ρ (gamma ∘ f) l := by
  by_cases hn : l.Nodup
  · have ho := hf.comp l.get hn.injective_get
    have hw : gammaProd (f ∘ l.get) = (l.map (gamma ∘ f)).prod := by
      change (List.ofFn ((gamma ∘ f) ∘ l.get)).prod = _
      rw [← List.map_ofFn, List.ofFn_get]
    simp only [angularForm_of_orthogonal ρ ho.2, hw, orderedCoeff, hn, and_true]
  · have hc : ¬ Function.Injective l.get := mt List.nodup_iff_injective_get.mpr hn
    obtain ⟨i,j,hij,hne⟩ := Function.not_injective_iff.mp hc
    have he : (f ∘ l.get) i = (f ∘ l.get) j := congrArg f hij
    rw [(angularForm ρ l.length).map_eq_zero_of_eq _ he hne, orderedCoeff]
    exact (ite_eq_right (fun h => hn h.2)).symm

theorem angularForm_frontCoeff (ρ : SpinMat n) {f : ι → V n}
    (hf : Orthonormal ℝ f) (i : ι) (s : Finset ι) :
    let l := i :: s.sort (· ≤ ·)
    angularForm ρ l.length (f ∘ l.get) = frontCoeff ρ (gamma ∘ f) i s :=
  angularForm_eq_orderedCoeff ρ hf _

theorem angularForm_pairCoeff (ρ : SpinMat n) {f : ι → V n}
    (hf : Orthonormal ℝ f) (j i : ι) (s : Finset ι) :
    let l := j :: i :: s.sort (· ≤ ·)
    angularForm ρ l.length (f ∘ l.get) = pairCoeff ρ (gamma ∘ f) j i s :=
  angularForm_eq_orderedCoeff ρ hf _

end SYK
