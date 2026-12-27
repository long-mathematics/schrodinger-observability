"""Independent finite checks of the nested observation proof. Assertions required."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random
from pathlib import Path

import numpy as np
import search

rng = Random(271226)


def ratios():
    # Unrelated boundary values include leakage outside the band.
    n = 0
    for M in [2, 4, 8, 16, 32]:
        for _ in range(50):
            a = [rng.randrange(1, 10**4) for k in range(4*M)]
            for P in [2**i for i in range(M.bit_length())]:
                x, y, total = Q(0), Q(0), 0
                for cut in range(0, len(a), M):
                    b = [rng.randrange(1, 10**7), *a[cut:cut+M], rng.randrange(1, 10**7)]
                    b[1] = rng.randrange(1, 10**7)
                    b[M] = rng.randrange(1, 10**7)
                    total += sum(b)
                    for k in range(cut+1, cut+M-1):
                        A = sum(a[max(0, k-P):k+P+1])
                        B = sum(b[max(0, k-cut+1-P):k-cut+P+2])
                        x += a[k]*Q(A, B)
                        y += a[k]*Q(B, A)
                assert x <= 3*sum(a) and y <= 3*total
                n += 1
    print(n, "exact two-way ratio checks with boundary leakage")


def tree():
    # Split consecutive indices unequally, include unary chains implicitly.
    def splits(ids, pairs):
        if len(ids) < 2:
            return
        cut = rng.randrange(1, len(ids))
        left, right = ids[:cut], ids[cut:]
        for k in left:
            for l in right:
                assert (k, l) not in pairs
                pairs.add((k, l))
        splits(left, pairs)
        splits(right, pairs)
    for _ in range(220):
        n = rng.randrange(2, 60)
        z = [complex(rng.randrange(-7, 8), rng.randrange(-7, 8)) for _ in range(n)]
        pairs = set()
        splits(list(range(n)), pairs)
        assert pairs == set(combinations(range(n), 2))
        cross = 2*sum((z[k]*z[l].conjugate()).real for k, l in pairs)
        assert (sum(z)*sum(z).conjugate()).real == cross+sum((b*b.conjugate()).real for b in z)
        s = Q(2)**rng.randrange(-20, 20)
        q = Q(2)**(-rng.randrange(0, 20))
        first = min(Q(2)**j for j in range(-20, 41) if s <= q*Q(2)**j)
        assert 2/first <= 2*q/s
        v = [Q(2)**rng.randrange(-20, 20) for i in range(n)]
        k = rng.randrange(n)
        for side in [v[:k][::-1], v[k+1:]]:
            a, total = v[k], Q(0)
            for b in side:
                a += b
                total += b/(1+a/s)**2
            assert total <= s
    print("220 tree identities, activation sums and two-sided increments passed")


def shears():
    for _ in range(20000):
        m = 2**rng.randrange(5, 24)
        b = 2**rng.randrange(0, m.bit_length()-3)
        k = rng.randrange(-10**8, 10**8)
        l = k + rng.choice([-1, 1])*rng.randrange(m, 2*m)
        x = Q(rng.randrange(-100, 101), 100)
        y = Q(rng.randrange(-100, 101), 100)
        h = Q(rng.randrange(-200, 201), 100)*b
        w = Q(rng.randrange(-200, 201), 100)*b*m
        zeta = k+x-l-y+h
        sigma = -(k+x)**2+(l+y)**2-2*k*h+w
        assert m/2 <= abs(zeta) <= 3*m
        assert abs(zeta-k+l) <= 2+2*b
        assert abs(sigma+2*k*zeta-zeta**2) <= 20*b*m
    print("20000 exact sheared support checks passed")


def projection():
    # Check random branching comparison, and the exponents at the ends
    # of the possible density ranges (without building the very large trees).
    cnt = 0
    for B in range(2, 28):
        for j in range(0, 8*B+1):
            u = Q(j, 8)
            assert 1-(1-u/B)**B <= u/(1+u/4)
            cnt += 1
    clocks = 0
    for r in range(14, 31):
        m = 2**r
        for d in range(1, r+1):
            a = [m*(m*m)**(d-1-i) for i in range(d)]
            for i, v in enumerate(a):
                assert 2*m*sum(a[i+1:]) + 82*r + 80 < v
                assert v*(m+1) >= m*m
                clocks += 1
    print(cnt, "exact projection comparisons and", clocks, "clock separation tests")


def quadrature():
    # Direct integration of the wave at Gauss nodes, bypassing the
    # difference-frequency FFT and the sinc formula in the search.
    k, shape, _ = search.family(2, 'stagger')
    c = (shape*np.exp(1j*np.arange(len(shape)))[:, None]).ravel()
    freq = k*search.tau/search.N
    nt, nx = 32, 64
    nodes, weights = np.polynomial.legendre.leggauss(10)
    values = np.zeros((nt, nx))
    for t, wt in zip(nodes, weights):
        time = (np.arange(nt)+(1+t)/2)*search.T/nt
        a = np.exp(-1j*np.outer(time, freq**2))*c
        for x, wx in zip(nodes, weights):
            pos = (np.arange(nx)+(1+x)/2)*search.N/nx
            values += wt*wx*abs(a@np.exp(1j*np.outer(freq, pos)))**2/4
    for den in [2, 4]:
        arr = values.reshape(nt, search.N, -1)
        ref = np.sort(arr, axis=-1)[:, :, :nx//(search.N*den)].sum()/(nt*nx)
        assert abs(ref-search.integrate(k, c, nt, nx, den)) < 1e-11
    lines = Path(__file__).with_name('trials.txt').read_text().splitlines()[1:]
    assert len(lines) == 16
    for row in lines:
        depth, coverage, style, nt, nx, mid, a, b, c = row.split()
        assert int(nx) % (search.N*int(coverage[-1])) == 0
        assert 0 < float(c) <= float(b) <= float(a) <= float(Q(coverage))
    print("Direct spatial and temporal quadrature agrees; all 16 held-mask logs pass")


if __name__ == '__main__':
    ratios()
    tree()
    shears()
    projection()
    quadrature()
