"""Exact scalar Dyson moments and zero-frequency Christoffel certificates.

Run with uv run --no-project python research/syk-strong-subsystem-eth/work/transfer_christoffel.py.
Moments use frequency divided by four; Christoffel values are scale invariant.
This computes deterministic limiting-law constants, not finite-SYK estimates.
"""

from fractions import Fraction
import json
from math import comb
from pathlib import Path


def convolve_even(left, right, degree):
    return [sum(comb(2*r, 2*j) * left[j] * right[r-j]
                for j in range(r+1)) for r in range(degree+1)]


def dyson_moment(degree):
    moment = [1]
    cubic = []
    for r in range(1, degree+1):
        k = r-1
        value = sum(comb(2*k, 2*i) * comb(2*(k-i), 2*j)
                    * moment[i] * moment[j] * moment[k-i-j]
                    for i in range(k+1) for j in range(k-i+1))
        cubic.append(value)
        moment.append(sum(cubic[j] * moment[r-1-j] for j in range(r)))
    assert moment[:5] == [1, 1, 4, 37, 640]
    return moment


def solve(matrix, vector):
    size = len(vector)
    rows = [[Fraction(x) for x in row] + [Fraction(value)]
            for row, value in zip(matrix, vector)]
    for index in range(size):
        pivot = next(j for j in range(index, size) if rows[j][index])
        rows[index], rows[pivot] = rows[pivot], rows[index]
        scale = rows[index][index]
        rows[index] = [x / scale for x in rows[index]]
        for j in range(size):
            if j != index:
                factor = rows[j][index]
                rows[j] = [a - factor*b for a,b in zip(rows[j], rows[index])]
    return [row[-1] for row in rows]


def certificate(moment, degree):
    solution = solve([[moment[i+j] for j in range(1, degree+1)]
                      for i in range(1, degree+1)], moment[1:degree+1])
    coefficient = [Fraction(1)] + [-x for x in solution]
    value = sum(coefficient[i] * coefficient[j] * moment[i+j]
                for i in range(degree+1) for j in range(degree+1))
    assert value == sum(coefficient[i] * moment[i] for i in range(degree+1))
    for j in range(1, degree+1):
        assert sum(coefficient[i] * moment[i+j] for i in range(degree+1)) == 0
    assert 0 < value <= 1
    return {"degree_in_squared_frequency": degree,
            "lambda_exact": str(value), "lambda_decimal": float(value),
            "polynomial_coefficient": [str(x) for x in coefficient]}


def main():
    degrees = [1, 2, 4, 8, 12, 16]
    maximum = 2*max(degrees)
    base = dyson_moment(maximum)
    moment = [1] + [0]*maximum
    law = []
    for order in range(1, 8):
        moment = convolve_even(moment, base, maximum)
        if order % 2:
            rows = [certificate(moment, degree) for degree in degrees]
            law.append({"convolution_order": order,
                        "even_moment_frequency_divided_by_four": moment,
                        "certificate": rows})
            print(json.dumps({"order": order, "lambda": [r["lambda_decimal"] for r in rows]}), flush=True)
    result = {"purpose": "Exact limiting-law constants for the positive transfer-moment criterion",
              "variable": "x=omega^2/16", "degree": degrees, "law": law}
    Path(__file__).with_name("transfer-christoffel.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
