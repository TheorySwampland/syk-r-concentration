"""Extract only eigenvalue continuity dependencies from TauCeti e0c9948."""
import csv
from hashlib import sha256
from pathlib import Path
import subprocess

base = Path(__file__).parent / "Spectrum"
cache = base / ".cache"
cache.mkdir(exist_ok=True)
manifest = {
    row["file"]: row for row in csv.DictReader(
        (base / "source.tsv").read_text().splitlines(), delimiter="\t"
    )
}

def source(name):
    entry = manifest[name]
    file = cache / name
    data = file.read_bytes() if file.is_file() else subprocess.check_output(
        ["curl", "-fsSL", "--retry", "2", entry["url"]]
    )
    if sha256(data).hexdigest() != entry["sha256"]:
        raise ValueError(f"Checksum mismatch in {name}")
    if not file.is_file():
        file.write_bytes(data)
    return data.decode()


def block(file, *lines):
    src = source(file + ".lean").splitlines()
    return "".join("\n".join(src[lo-1:hi]) + "\n" for lo, hi in lines)

header = """/-
Copyright (c) 2026 The Tau Ceti contributors. All rights reserved.
Copyright (c) 2026 Kitware, Inc. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: The Tau Ceti contributors, Jon Crall, Claude Fable 5, Claude Opus 4.8

Modified for this project: selected declarations in one file, imports restricted
to Mathlib. Source: TauCeti e0c9948c9a026d0ec4127fb1b9869c43aac2c83c.
The selected-span and Courant–Fischer development originates in
https://github.com/AIQ-Kitware/aiq-dkps-formalization .
-/
module

public import Mathlib.Analysis.CStarAlgebra.Matrix
public import Mathlib.Analysis.Matrix.Spectrum
public import Mathlib.Analysis.Matrix.MeasurableSpace
public import Mathlib.Analysis.InnerProductSpace.Adjoint
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Analysis.InnerProductSpace.Positive
public import Mathlib.Analysis.InnerProductSpace.Spectrum
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

/-! # Extract for ordered eigenvalues of Hermitian matrices -/

public section

open Module

"""
s = header
s += "-- TauCeti/LinearAlgebra/LinearIndependent/SpanEq.lean\n"
s += block('SpanEq', (89,97))
s += "\n-- TauCeti/LinearAlgebra/Dimension/Submodule.lean\n"
s += block("Submodule", (103,110),(124,129))
s += "\nend DivisionRing\nend Submodule\n\n"
s += "-- TauCeti/Analysis/InnerProductSpace/BasisSpan.lean\n"
s += block("BasisSpan", (42,60), (79,106))
s += "-- TauCeti/Analysis/InnerProductSpace/Orthonormal/Coordinates.lean\n"
s += block("Coordinates",(152,160),(178,186))
s += "end OrthonormalBasis\n\n"
s += "section\n\n-- TauCeti/Analysis/InnerProductSpace/CourantFischer/Basic.lean\n"
s += block("CourantFischer",(80,92),(103,149),(187,190),(205,227),(245,280),(296,318),(436,512))
s += "end LinearMap.IsSymmetric\nend\n\n"
s += "-- TauCeti/Analysis/Matrix/Eigenvalues/Basic.lean\n"
s += "namespace Matrix\nvariable {ι 𝕜 : Type*} [Fintype ι] [DecidableEq ι] [RCLike 𝕜] {A B : Matrix ι ι 𝕜}\n"
s += block("Basic", (443,460))
s += "end Matrix\n\n-- TauCeti/Analysis/Matrix/Eigenvalues/Continuous.lean\n"
s += block("Continuous", (44,68), (159,167), (174,174))
expected = base.parent.parent / "output/SYK/SpectrumWeyl.lean"
if expected.read_text() != s:
    raise ValueError("SpectrumWeyl differs from the selected declarations")
zero = base.parent.parent / "output/TauCeti/MeasureTheory/Measure/MvPolynomialZeroLocus.lean"
if zero.read_text() != source("MvPolynomialZeroLocus.lean"):
    raise ValueError("MvPolynomialZeroLocus differs from the upstream file")
print("Both extracts match the pinned sources.")
