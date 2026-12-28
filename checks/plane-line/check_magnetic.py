"""Finite sign, normalization and projection checks for magnetic.md."""
from collections import Counter
from math import comb, factorial, pi, sqrt

import numpy as np


def derivatives():
    # g=e^{in theta} x^d, x=(u e^{-i theta}+v e^{i theta})/2,
    # u=q+ip, v=q-ip. Multiply all coefficients by 2^d.
    count = 0
    for d in range(25):
        for n in range(-36, 37):
            if (d + n) % 2:
                continue
            dy_b, dx_a = Counter(), Counter()
            for j in range(d + 1):
                r = n - d + 2 * j
                sign = (r > 0) - (r < 0)
                c = comb(d, j)
                if d - j:
                    index = (d - j - 1, j, r + 1)
                    dy_b[index] -= sign * c * (d - j)
                    if not r:
                        dx_a[index] += c * (d - j)
                if j:
                    index = (d - j, j - 1, r - 1)
                    dy_b[index] += sign * c * j
                    if not r:
                        dx_a[index] += c * j
            assert dy_b == dx_a
            count += 1
    return count


def angular_projection(size):
    # Work at one fixed z, using a smooth angular weight without balancing.
    theta = 2 * pi * np.arange(size) / size
    q, p = 1.35, -0.875
    x = q * np.cos(theta) + p * np.sin(theta)
    y = p * np.cos(theta) - q * np.sin(theta)
    g = 0.5 + 0.25 * np.cos(2.3 * x) + 0.2 * np.sin(2 * theta) * np.cos(1.2 * x)
    b = np.fft.ifft(1j * np.sign(np.fft.fftfreq(size)) * np.fft.fft(g)).real
    err = 0.0
    h = pi ** (-0.25)
    for j in range(9):
        coeff = [0] * j + [1]
        hj = np.polynomial.hermite.hermval(x, coeff)
        f = np.exp(-1j * (x * y / 2 + j * theta) - x ** 2 / 2)
        f *= h * hj / sqrt(2 ** j * factorial(j))
        sf = np.exp(-(q * q + p * p) / 4) * ((q - 1j * p) / sqrt(2)) ** j / sqrt(factorial(j))
        for level in (0, 1, -2, 3):
            lhs = np.mean(f * np.exp(level * (g + 1j * b)))
            rhs = h * np.exp(level * g.mean()) * sf
            err = max(err, abs(lhs - rhs))
    assert err < 1e-12


def chord_integral():
    # For the calibration g=x^2, B=xy. This unbounded symbol only
    # tests the phase formula. It is not an admissible detector.
    # The k=0 coherent state has S h0(z) = exp(-|z|^2/4).
    nodes, weights = np.polynomial.hermite.hermgauss(90)
    for level in (-0.2, 0, 0.25, 0.5, 0.75, 1, 1.2):
        alpha = 0.5 - level
        line_x = sqrt(2) * nodes
        # Integrate (2) in y at y=2u with Hermite weight e^(-u^2).
        yint = np.exp(2j * alpha * np.outer(line_x, nodes)) @ weights
        line = sqrt(2) * np.dot(weights, abs(yint) ** 2) / (pi ** 1.5)
        # In (7) integrate the midpoint transverse component with
        # variance 1, and the signed chord with variance 4.
        chord_phase = np.exp(4j * alpha * np.outer(nodes, nodes))
        chord = sqrt(2) * (weights @ chord_phase @ weights) / pi
        expected = sqrt(2 / (1 + 4 * alpha ** 2))
        assert abs(chord - expected) < 1e-12
        assert abs(line - expected) < 1e-12


if __name__ == "__main__":
    print(f"{derivatives()} exact angular derivative checks passed")
    for size in (128, 512):
        angular_projection(size)
    print("72 angular mean checks passed at absolute tolerance 1e-12")
    chord_integral()
    print("7 line and chord norm checks passed at absolute tolerance 1e-12")
