"""Exact finite checks for notes/transfer/levels/selected-rays.md.

All arithmetic in the estimates is rational. Run with assertions enabled.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random


def cutoff(x):
    if x <= 1:
        return F(1)
    if x >= 2:
        return F(0)
    return 2 - x


def tree_check(densities, tags, a, b, threshold, limit):
    """Test one tree at one point, including its two artificial endpoints."""
    n = len(a)
    assert n & (n - 1) == 0
    selected = [x * y for x, y in zip(densities, tags)]
    total = sum(densities)
    diagonals = [F(0)] * n
    variation = [F(0)] * n
    y = y2 = direct = charge = covered = F(0)

    def visit(i, j, parent, parent2, inside):
        nonlocal y, y2, direct, charge, covered
        dg = sum(densities[i:j])
        sg = sum(selected[i:j])
        h = cutoff(sg / threshold)
        h2 = h * cutoff(dg / (limit * threshold))
        assert 0 <= parent <= h <= 1 and 0 <= parent2 <= h2 <= 1
        if not inside and h != h2:
            assert sg * limit <= 2 * dg
            covered += sg
            inside = True
        p = sum(a[i:j]) * sum(b[i:j])
        y += (h - parent) * p
        y2 += (h2 - parent2) * p
        change = abs((h - h2) - (parent - parent2))
        assert inside or not change
        charge += change * sg
        for k in range(i, j):
            diagonals[k] += h - parent
            variation[k] += change
        if j - i == 1:
            y += (1 - h) * p
            y2 += (1 - h2) * p
            direct += p
            diagonals[i] += 1 - h
            variation[i] += h - h2
            charge += (h - h2) * sg
            return
        m = (i + j) // 2
        direct += h * (sum(a[i:m]) * sum(b[m:j]) + sum(a[m:j]) * sum(b[i:m]))
        visit(i, m, h, h2, inside)
        visit(m, j, h, h2, inside)

    visit(0, n, F(0), F(0), False)
    assert diagonals == [1] * n
    assert max(variation) <= 2
    assert direct == y
    assert charge == sum(x * w for x, w in zip(selected, variation))
    assert charge <= 2 * covered
    assert limit * covered <= 2 * total
    # For the ordered interval sum, (1+s)^(-2) has integral one on [0,infinity).
    scale = threshold * limit
    for k in range(n):
        for path in (range(k, n), range(k, -1, -1)):
            s = value = F(0)
            for l in path:
                s += densities[l]
                value += densities[l] / (1 + s / scale) ** 2
            assert value <= scale
    return y != y2


def projection_check():
    """Laurent polynomials in (x,a) with frequencies in half-integer units.

    Test all spatial Fourier coefficients of the offset projection. The tag
    frequencies depend on k, and the packet data may overlap.
    """
    coeff = {j: (3 * j + 1) % 11 - 5 for j in range(-85, 86)}
    psi = {-1: F(1, 2), 0: F(1), 1: F(1, 2)}
    packets = {k: {2 * k + r: p * coeff.get(2 * k + r, 0) for r, p in psi.items()}
               for k in range(-43, 44)}
    mixed = defaultdict(F)
    wanted = defaultdict(F)
    omitted = 0
    for k, uk in packets.items():
        tag = {0: F(1, 2), 1: F((k % 5) - 2, 20), -1: F((k % 5) - 2, 20)}
        for r, v in tag.items():
            for j, c in uk.items():
                for i, e in uk.items():
                    wanted[r + j - i] += v * c * e
        for l, ul in packets.items():
            for i, e in ul.items():
                if abs(k - l) > 32:
                    omitted += 1
                    assert i - 2 * k not in psi
                    continue
                # x+a cancels the displacement on the tagged factor.
                # Integration against Phi selects psi(i-2k) on the other.
                if i - 2 * k in psi:
                    for r, v in tag.items():
                        for j, c in uk.items():
                            mixed[r + j - i] += v * c * e * psi[i - 2 * k]
    assert omitted and mixed == wanted
    return len(mixed), omitted


def main():
    rng = Random(28641)
    changed = cases = 0
    for bits in product((0, 1), repeat=8):
        for shift in range(4):
            d = [F(2 ** ((i + shift) % 5)) for i in range(8)]
            t = [F(b, 2 ** (i % 3)) for i, b in enumerate(bits)]
            a = [i - 3 for i in range(8)]
            changed += tree_check(d, t, a, a[::-1], F(3), 4)
            cases += 1
    for _ in range(512):
        n = 2 ** rng.randrange(1, 6)
        d = [F(rng.choice((0, 1, 1))) * F(2) ** rng.randrange(-20, 21) for _ in range(n)]
        t = [F(rng.randrange(17), 16) ** 4 for _ in range(n)]
        a = [rng.randrange(-7, 8) for _ in range(n)]
        b = [rng.randrange(-7, 8) for _ in range(n)]
        changed += tree_check(d, t, a, b, F(2) ** rng.randrange(-12, 13),
                              2 ** rng.randrange(1, 10))
        cases += 1
    assert 0 < changed < cases
    print(f"{cases} rational tree and interval tests passed")
    print(f"{changed} mixed forms changed under the total-density cutoff")
    count, omitted = projection_check()
    print(f"projection matched on {count} coefficients with {omitted} omissions checked")


if __name__ == "__main__":
    main()
