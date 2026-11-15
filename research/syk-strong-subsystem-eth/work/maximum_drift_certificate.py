# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "sympy>=1.14", "python-flint>=0.8"]
# ///
"""Certify scalar maximum drift using exact roots and Arb ball arithmetic.

No floating eigensystem from the discovery JSON is used by the certificate.
The rational coefficient vector, its exact JW matrix, and exact root intervals
determine all projectors and reduced resolvents.
"""

from __future__ import annotations

import argparse
import hashlib
from itertools import combinations
import json
from pathlib import Path
import time

import flint
from flint import acb, acb_mat, arb, ctx, fmpq
import numpy as np
import sympy as sp

from diag_probe import monomial_action, sector_basis


def matrix_identity(size: int) -> acb_mat:
    return acb_mat([[int(i == j) for j in range(size)] for i in range(size)])


def exact_action(N: int):
    basis = sector_basis(N // 2)
    lookup = {int(state): j for j, state in enumerate(basis)}
    action = []
    for support in combinations(range(N), 4):
        state, phase = monomial_action(support, basis, N // 2)
        rows = [lookup[int(x)] for x in state]
        phases = []
        for p in -phase:
            real, imag = int(p.real), int(p.imag)
            assert complex(real, imag) == p and real * real + imag * imag == 1
            phases.append((real, imag))
        action.append((rows, phases))
    return action


def covariance(matrix: acb_mat, action) -> acb_mat:
    """The unnormalized sum Gamma_I matrix Gamma_I, exactly all directions."""
    size = matrix.nrows()
    out = acb_mat(size, size)
    for rows, phases in action:
        for c in range(size):
            pr, pi = phases[c]
            for d in range(size):
                qr, qi = phases[d]
                factor = acb(pr * qr + pi * qi, pi * qr - pr * qi)
                out[rows[c], rows[d]] += factor * matrix[c, d]
    return out


def as_ball(interval):
    lo, hi = (sp.Rational(x) for x in interval)
    mid, rad = (lo + hi) / 2, (hi - lo) / 2
    return arb(fmpq(str(mid)), fmpq(str(rad)))


def real_trace(matrix: acb_mat):
    # Coherent terms require Re Tr; their imaginary parts need not vanish.
    return matrix.trace().real


def enclose(value: arb):
    return value.str(35, radius=True)


def certify(path: Path, selector: str, precision: int, root_digits: int):
    started = time.monotonic()
    payload = path.read_bytes()
    data = json.loads(payload)
    N, D, M = (data[k] for k in ("N", "D", "M"))
    assert N == 10 and D == 16 and M == 210
    denominator = int(data["rational_denominator"])
    coefficient = [int(x) for x in data["rational_coefficient_numerator"]]
    action = exact_action(N)
    assert len(action) == M == len(coefficient)

    real = [[0] * D for _ in range(D)]
    imag = [[0] * D for _ in range(D)]
    for value, (rows, phases) in zip(coefficient, action):
        for col, (row, phase) in enumerate(zip(rows, phases)):
            real[row][col] += value * phase[0]
            imag[row][col] += value * phase[1]
    assert real == data["B_numerator_real"]
    assert imag == data["B_numerator_imag"]
    for i in range(D):
        for j in range(D):
            assert real[i][j] == real[j][i] and imag[i][j] == -imag[j][i]

    exact_matrix = sp.Matrix([
        [sp.Integer(real[i][j]) + sp.I * sp.Integer(imag[i][j]) for j in range(D)]
        for i in range(D)
    ])
    cp = exact_matrix.charpoly()
    polynomial = sp.Poly(cp.as_expr(), cp.gen, domain=sp.ZZ)
    coefficients = [int(c) for c in polynomial.all_coeffs()]
    root_intervals = polynomial.intervals(eps=sp.Rational(1, 10**root_digits))
    assert len(root_intervals) == D and all(multiplicity == 1 for _, multiplicity in root_intervals)
    assert all(root_intervals[i][0][1] < root_intervals[i + 1][0][0] for i in range(D - 1))
    print(f"{path.name}: exact characteristic polynomial and {D} simple real root intervals", flush=True)

    ctx.prec = precision
    identity = matrix_identity(D)
    H = acb_mat([[acb(real[i][j], imag[i][j]) for j in range(D)] for i in range(D)])
    A = acb_mat([[data["A_diagonal"][i] if i == j else 0 for j in range(D)] for i in range(D)])
    roots = [as_ball(bounds) for bounds, _ in root_intervals]
    # adj(zI-H) = sum_{k=0}^{D-1} z^(D-1-k) B_k,
    # B_0=I, B_k=H B_(k-1)+c_k I (Faddeev--LeVerrier).
    adj_coefficient = [identity]
    for k in range(1, D):
        adj_coefficient.append(H * adj_coefficient[-1] + coefficients[k] * identity)
    projectors = []
    for root in roots:
        adj = adj_coefficient[0]
        for coefficient_matrix in adj_coefficient[1:]:
            adj = root * adj + coefficient_matrix
        derivative = arb(D)
        for k in range(1, D):
            derivative = root * derivative + (D - k) * coefficients[k]
        assert not derivative.contains(0)
        projector = adj / derivative
        assert real_trace(projector).contains(1)
        projectors.append(projector)

    raw_energy = [root / denominator for root in roots]
    physical_energy = [energy / arb(M).sqrt() for energy in raw_energy]
    diagonal = [real_trace(A * P) for P in projectors]
    central = []
    for index, energy in enumerate(physical_energy):
        if abs(energy) < 1:
            central.append(index)
        else:
            assert abs(energy) > 1
    selected = central if selector == "central" else list(range(D))
    j = int(data["record"]["rational_six_decimal"]["index_zero_based"])
    assert j in selected
    assert diagonal[j] > 0 or diagonal[j] < 0
    sign = 1 if diagonal[j] > 0 else -1
    maximum = sign * diagonal[j]
    margins = [maximum - abs(diagonal[k]) for k in selected if k != j]
    assert all(margin > 0 for margin in margins)
    assert all(abs(physical_energy[k] - physical_energy[j]) > fmpq(1, 25) for k in range(D) if k != j)
    assert all(abs(abs(energy) - 1) > fmpq(1, 1000) for energy in physical_energy)

    P = projectors[j]
    R = acb_mat(D, D)
    for k in range(D):
        if k != j:
            R += projectors[k] / (raw_energy[j] - raw_energy[k])
    S = covariance(P, action)
    T = covariance(R, action)
    term_one_and_four = 2 * real_trace((A - diagonal[j] * identity) * R * S * R)
    term_two = 4 * real_trace(P * A * R * T)
    term_three = -4 * real_trace(P * A * R * R * S)
    raw_drift = term_one_and_four + term_two + term_three
    drift = sign * raw_drift
    pair = arb(0)
    for k in range(D):
        if k == j:
            continue
        weight = real_trace(projectors[k] * S)
        assert weight > 0
        pair += 2 * weight * (diagonal[k] - diagonal[j]) / (raw_energy[j] - raw_energy[k])**2
    pair *= sign
    coherent = drift - pair
    assert drift > 0 and pair < 0 and coherent > 0
    strong_drift_bound = fmpq(17, 10) if selector == "central" else fmpq(4, 5)
    margin_bound = fmpq(1, 200) if selector == "central" else fmpq(1, 2000)
    assert drift > strong_drift_bound
    assert all(margin > margin_bound for margin in margins)
    print(f"{path.name}: certified positive drift {enclose(drift)}", flush=True)

    return {
        "input": path.name,
        "input_sha256": hashlib.sha256(payload).hexdigest(),
        "N": N, "D": D, "M": M, "selector": selector,
        "index_zero_based": j,
        "arithmetic": {"sympy": sp.__version__, "python_flint": flint.__version__,
                       "arb_precision_bits": precision, "root_interval_decimal_width_exponent": root_digits},
        "method": "Exact integer characteristic polynomial; exact rational real-root isolation; Arb Faddeev-LeVerrier projectors and full quartic covariance evaluation. Floating eigendata unused.",
        "normalization": "B=sum J_I Gamma_I=sqrt(M)H; R_B and all unscaled Gamma_I give exactly the original standardized-coefficient OU drift.",
        "characteristic_polynomial_coefficient": [str(c) for c in coefficients],
        "integer_matrix_root_interval": [[str(lo), str(hi), multiplicity] for ((lo, hi), multiplicity) in root_intervals],
        "physical_energy_ball": [enclose(x) for x in physical_energy],
        "diagonal_ball": [enclose(x) for x in diagonal],
        "central_index": central,
        "maximum_ball": enclose(maximum),
        "positive_maximum_margin_ball": [enclose(x) for x in margins],
        "signed_total_drift_ball": enclose(drift),
        "signed_pair_drift_ball": enclose(pair),
        "signed_coherent_drift_ball": enclose(coherent),
        "signed_term_ball": [enclose(sign * x) for x in (term_one_and_four, term_two, term_three)],
        "certified_strict_rational_bound": {"total_drift_lower": str(strong_drift_bound),
                                            "maximum_margin_lower": str(margin_bound),
                                            "selected_nearest_gap_lower": "1/25",
                                            "all_level_band_boundary_margin_lower": "1/1000",
                                            "pair_drift_negative": True},
        "elapsed_seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--precision", type=int, default=512)
    parser.add_argument("--root-digits", type=int, default=60)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("maximum-drift-certificate.json"))
    args = parser.parse_args()
    work = Path(__file__).parent
    result = {
        "central": certify(work / "maximum-drift-witness.json", "central", args.precision, args.root_digits),
        "global": certify(work / "maximum-drift-global-witness.json", "global", args.precision, args.root_digits),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"certificate saved to {args.output}", flush=True)


if __name__ == "__main__":
    main()
