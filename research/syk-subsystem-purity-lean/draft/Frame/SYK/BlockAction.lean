module

public import SYK.SmallPair
public import SYK.PrefixChange
public import SYK.FixedProbeTail

/-!
# Realizing a local basis choice by right multiplication on the Haar group

The extension to all columns is fixed before the frame is drawn. No
measurability in that extension or in the basis choice is needed.
-/

@[expose] public section
noncomputable section

open MeasureTheory
open scoped InnerProductSpace Matrix ComplexOrder
open scoped TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {m n : ℕ}

def blockMatrix (q : BasisChoice m) : Frame m := q.1.repr.symm

@[simp] lemma blockMatrix_single (q : BasisChoice m) (i : Fin (2*m)) :
    blockMatrix q (EuclideanSpace.single i 1) = q.1 i :=
  q.1.repr_symm_single i

/-- Select any extension of the prescribed small frame to an ambient isometry. -/
def extension (h : m ≤ n) (q : BasisChoice m) : Frame n :=
  Classical.choose (exists_rotation_of_frame h
    (rotateColumns_orthonormal (Tilt.initial_orthonormal h) (blockMatrix q)))

lemma extension_initial (h : m ≤ n) (q : BasisChoice m) (j : Fin (2*m)) :
    extension h q (Tilt.initial h j) =
      rotateColumns (Tilt.initial h) (blockMatrix q) j :=
  Classical.choose_spec (exists_rotation_of_frame h
    (rotateColumns_orthonormal (Tilt.initial_orthonormal h) (blockMatrix q))) j

def blockAct (m n : ℕ) (q : BasisChoice m) (R : Frame n) : Frame n :=
  R * (if h : m ≤ n then extension h q else 1)

theorem measurePreserving_blockAct (m n : ℕ) (q : BasisChoice m) :
    MeasurePreserving (blockAct m n q) (frameLaw n) (frameLaw n) :=
  measurePreserving_mul_right _ _

theorem testedFrame_blockAct (h : m ≤ n) (q : BasisChoice m) (R : Frame n) :
    Tilt.testedFrame m n (blockAct m n q R) =
      rotateColumns (Tilt.testedFrame m n R) (blockMatrix q) := by
  rw [Tilt.testedFrame_of_le h, Tilt.testedFrame_of_le h, blockAct, dite_eq_left h]
  funext j
  change R (extension h q (Tilt.initial h j)) =
    rotateColumns (R ∘ Tilt.initial h) (blockMatrix q) j
  rw [extension_initial, rotateColumns, rotateColumns, map_sum]
  simp only [map_smul, Function.comp_apply]

theorem samplePurity_testedFrame (h : m ≤ n) (ρ : Density n) (R : Frame n) :
    samplePurity m n ρ R =
      ∑ s : Finset (Fin (2*m)), frameCoeff ρ.val (gamma ∘ Tilt.testedFrame m n R) s ^ 2 := by
  rw [samplePurity_of_le h, Tilt.testedFrame_of_le h]
  rfl

theorem samplePurity_blockAct (m n : ℕ) (ρ : Density n) (q : BasisChoice m) (R : Frame n) :
    samplePurity m n ρ (blockAct m n q R) = samplePurity m n ρ R := by
  by_cases h : m ≤ n
  · rw [samplePurity_testedFrame h, testedFrame_blockAct h, samplePurity_testedFrame h]
    exact sum_frameCoeff_sq_rotateColumns h (Tilt.testedFrame_orthonormal h R)
      ρ.val ρ.property.1 (blockMatrix q)
  · simp [samplePurity, h]

end SYK
