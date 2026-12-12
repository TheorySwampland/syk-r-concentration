"""Recreate the small Tau Ceti slice for product Gaussian mixed moments."""
from pathlib import Path
import hashlib
import subprocess

REV = 'e0c9948c9a026d0ec4127fb1b9869c43aac2c83c'
BASE = f'https://raw.githubusercontent.com/TauCetiProject/TauCeti/{REV}/'
CACHE = Path("draft/.cache/MajoranaSource")
lines = {}
def cut(module, a, b):
    rel = Path(f"TauCeti/{module}.lean")
    file = CACHE / rel
    if not file.exists():
        file.parent.mkdir(exist_ok=True, parents=True)
        data = subprocess.check_output(["curl", "-fsSL", "--retry", "3", BASE + str(rel)])
        file.write_bytes(data)
    else:
        data = file.read_bytes()
    lines[str(rel)] = hashlib.sha256(data).hexdigest()
    part = data.decode().splitlines()[a-1:b]
    return f"\n-- {rel} L{a}–{b}\n" + "\n".join(part) + "\n"

header = f""" /-
Copyright (c) 2026 The Tau Ceti contributors. All rights reserved.
Released under Apache 2.0 license as described in the file license/TauCeti.
Authors: The Tau Ceti contributors, Codex

Adapted for SYK from https://github.com/TauCetiProject/TauCeti/tree/{REV}/TauCeti
Selected declarations are collected below with file names and line ranges.
Imports and scopes are localized to this slice at the Atlas Mathlib revision.
-/
module

public import Mathlib.Probability.Distributions.Gaussian.Multivariate
public import Mathlib.Probability.Distributions.Gaussian.Fernique
public import Mathlib.MeasureTheory.Integral.Pi
public import Mathlib.MeasureTheory.Integral.Prod
public import Mathlib.MeasureTheory.Integral.IntegralEqImproper
public import Mathlib.MeasureTheory.Function.LpSeminorm.CompareExp
public import Mathlib.Probability.HasLaw
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

public section
noncomputable section

open MeasureTheory ProbabilityTheory
open scoped ENNReal NNReal

""".lstrip()
G = "Probability/Distributions/Gaussian/"
M = "MeasureTheory/"
s = header
s += cut(M+"MeasurableSpace/Pi/SplitAt", 23, 68) + "\nend MeasurableEquiv\n"
s += cut(M+"Integral/Prod/Basic",809,825) + "\nend MeasureTheory\n"
s += "\nnamespace TauCeti\nopen Function Set\n"
s += cut(M+"Constructions/Pi",447,473) + cut(M+"Constructions/Pi",538,570)
s += cut(M+"Integral/Pi",132,138) + "\nend TauCeti\n"
s += cut(M+"Function/L1Space/CenteredMoment",23,45)
s += "\nnamespace ENNReal\n"+cut("Data/ENNReal/Inv",457,460)+"\nend ENNReal\n"
s += "\nnamespace TauCeti\n"+cut(M+"Function/LpSeminorm/CompareExp",134,143)
s += cut(M+"Function/L1Space/Integrable",594,612)+"\nend TauCeti\n"
s += "\nnamespace TauCeti.Probability\nopen Real\n"+cut(G+"Basic",223,245)+"\nend TauCeti.Probability\n"
s += cut(G+"IntegrationByParts/Basic",31,83)+"\nend TauCeti.Probability\n"
s += cut(G+"Pi",47,74)
s += cut(G+"MixedMoments",41,61)+"\nend ProbabilityTheory.IsGaussian\n"
s += "\nopen Finset\n"+cut(G+"MomentRecursion",62,187)+"\nend TauCeti.Probability\n"
dest = Path("output/TauCeti/Probability/Distributions/Gaussian/MomentRecursion.lean")
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(s)
Path("draft/MajoranaSource.sha256").write_text("".join(f"{v}  {k}\n" for k,v in sorted(lines.items())))
