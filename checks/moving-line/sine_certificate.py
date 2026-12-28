"""Rational upper bounds for periodic waves with a moving detector.

Requires Python 3.10+, NumPy, and assertions. All calculations used for the
upper bound are integer operations or Fractions. See sine.md for the proof.
"""
from fractions import Fraction as F
from math import comb, isqrt

import numpy as np

TRIG = 1 << 32
GRID = 1 << 12
MAXIMUM = (1 << 63) - 1
CASES = (
    (8, 2048, 2048, {1: 931, 2: 364}),
    (4, 2048, 2048, {1: 923, 2: 385}),
    (2, 4096, 16384,
     {1: 436, 2: 22, 4: -488, 5: 550, 7: -403, 8: 278, 11: 160,
      13: 42, 14: 18, 16: -14, 17: 9}),
)


def cosines(length):
    """One full period, each entry within 1 of TRIG times the cosine."""
    assert length >= 4 and length & (length - 1) == 0
    scale = 1 << 96
    c = [(scale, scale), (-scale, -scale)]
    while len(c) < length:
        n = len(c)
        new = []
        for j in range(2 * n):
            if j % 2 == 0:
                new.append(c[j // 2])
                continue
            low, high = c[j % n]
            a = isqrt((scale + low) * (scale // 2))
            b = isqrt((scale + high) * (scale // 2)) + 1
            # cos(pi*j/n) is negative between pi/2 and 3*pi/2.
            new.append((-b, -a) if n < 2 * j < 3 * n else (a, b))
        c = new
    result = []
    for lo, hi in c:
        x = (lo * TRIG + scale // 2) // scale
        assert -TRIG <= x <= TRIG
        assert (x - 1) * scale <= lo * TRIG <= hi * TRIG <= (x + 1) * scale
        result.append(x)
    assert result[0] == TRIG and result[length // 2] == -TRIG
    assert result[length // 4] == result[3 * length // 4] == 0
    return np.array(result, dtype=np.int64)


def upper_sqrt(value):
    """Upward rounding to a multiple of 10^-16."""
    assert value >= 0
    den = 10 ** 16
    return F(1 + isqrt(value.numerator * den ** 2 // value.denominator), den)


def ceiling(x):
    return -(-x.numerator // x.denominator)


def certificate(inverse, X, T, terms):
    """Only the half spatial period and first quarter time period are needed."""
    assert 1 < inverse and X % (2 * inverse) == 0
    assert X & (X - 1) == T & (T - 1) == 0 and T % 4 == 0
    assert all(m > 0 and m % 3 for m in terms)
    coeff = {sign * m: sign * a for m, a in terms.items() for sign in (-1, 1)}
    energy = sum(a * a for a in coeff.values())
    total = sum(abs(a) for a in coeff.values())
    freq = {m: (m * m - 1) // 3 for m in coeff}
    assert X > 4 * max(terms) and T > 2 * max(freq.values())
    length = 2 * max(X, T)
    table = cosines(length)
    P, H = X // 2, T // 4
    # Bounds for every signed integer operation in the vectorized part.
    assert length * (max(terms) + max(freq.values()) + 2) < MAXIMUM
    assert total * TRIG + TRIG // GRID < MAXIMUM
    assert 2 * P * (total * GRID + 1) ** 2 < MAXIMUM
    x = (2 * np.arange(P, dtype=np.int64) + 1) * (length // (2 * X))
    scale = TRIG // GRID
    selected = 0
    for start in range(0, H, 64):
        t = (2 * np.arange(start, min(start + 64, H), dtype=np.int64)[:, None] + 1)
        t *= length // (2 * T)
        real = np.zeros((len(t), P), dtype=np.int64)
        imag = np.zeros_like(real)
        for m, a in coeff.items():
            index = (m * x - freq[m] * t) & (length - 1)
            real += a * table[index]
            imag += a * table[(index - length // 4) & (length - 1)]
        real = (real + scale // 2) // scale
        imag = (imag + scale // 2) // scale
        score = real * real + imag * imag
        take = P // inverse
        rows = np.partition(score, take - 1, axis=1)[:, :take].sum(axis=1)
        selected += sum(map(int, rows))
    raw = F(selected, energy * GRID ** 2 * P * H)
    delta = upper_sqrt(F(2, energy)) * (F(total, TRIG) + F(1, 2 * GRID))
    arithmetic = 2 * delta + delta ** 2
    mean_square = F(0)
    for m, a in coeff.items():
        for n, b in coeff.items():
            v = F((m - n) ** 2, X * X) + F((freq[m] - freq[n]) ** 2, T * T)
            mean_square += F(a * a * b * b, energy ** 2) * (F(22, 7) ** 2 * v / 6) ** 2
    coverage = F(1, inverse)
    cells = upper_sqrt(coverage * (1 - coverage) * mean_square)
    bound = raw + arithmetic + cells
    print("1/" + str(inverse), X, T, selected,
          *(ceiling(x * 10 ** 10) for x in (raw, arithmetic, cells, bound)), flush=True)
    return bound


def leading_coefficient():
    """The explicit upper bound for the limiting cubic coefficient."""
    r, a, b = F(3, 4), F(3, 7), F(2, 7)

    def moment(n):
        assert n % 2 == 0
        return F(comb(n, n // 2), 2 ** n)

    second = a * a * moment(2) + 2 * a * b * moment(4) + b * b * moment(6)
    cubic = sum(comb(3, j) * a ** (3 - j) * b ** j * moment(4 + 2 * j)
                for j in range(4))
    cross = 3 * (a * moment(2) + b * moment(4)) + cubic
    return ((1 + r * r) * (1 + 3 * second) - 2 * r * cross) / (1 + r * r / 4)


if __name__ == "__main__":
    assert leading_coefficient() == F(20347, 25039)
    targets = (F(2592, 10 ** 6), F(20284, 10 ** 6), F(125139, 10 ** 6))
    for data, target in zip(CASES, targets, strict=True):
        assert certificate(*data) < target
