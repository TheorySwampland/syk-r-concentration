"""Exploratory scalar Volterra integration in unit-variance time u=4t.

Solves c'(u) = - integral_0^u c(u-v)c(v)^3 dv by trapezoidal
convolution and an implicit trapezoidal time step. This numerical probe
does not establish positivity or asymptotic decay.
"""

from __future__ import annotations

import argparse
import json

import numpy as np


def solve(step: float, stop: float):
    count = int(round(stop / step))
    values = np.zeros(count + 1)
    cubes = np.zeros(count + 1)
    values[0] = cubes[0] = 1.0
    derivative = 0.0
    for n in range(count):
        convolution_inner = float(np.dot(values[1 : n + 1][::-1], cubes[1 : n + 1]))
        right = values[n] + step * derivative / 2 - step**2 * convolution_inner / 2
        new_value = values[n] + step * derivative
        for _ in range(5):
            residual = new_value + step**2 * (new_value + new_value**3) / 4 - right
            slope = 1 + step**2 * (1 + 3 * new_value**2) / 4
            new_value -= residual / slope
        values[n + 1] = new_value
        cubes[n + 1] = new_value**3
        derivative = -step * (convolution_inner + (new_value + new_value**3) / 2)
    samples = {}
    for time in [1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 40]:
        if time <= stop:
            samples[str(time)] = float(values[int(round(time / step))])
    negative = np.flatnonzero(values < -1e-10)
    return {
        "step": step,
        "stop": stop,
        "minimum": float(values.min()),
        "first_negative_above_tolerance": float(negative[0] * step) if negative.size else None,
        "samples": samples,
        "integral_c2_one_sided": float(np.trapezoid(values**2, dx=step)),
        "integral_abs_c3_one_sided": float(np.trapezoid(np.abs(values) ** 3, dx=step)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--step", type=float, nargs="+", default=[0.01, 0.005])
    parser.add_argument("--stop", type=float, default=30)
    args = parser.parse_args()
    print(json.dumps([solve(step, args.stop) for step in args.step], indent=2))


if __name__ == "__main__":
    main()
