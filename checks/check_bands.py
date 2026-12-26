"""Exact tree algebra and schedule checks, plus a numerical sector support test."""
from fractions import Fraction as Q
from math import sqrt
from random import Random


def tree():
    """Compare the positive and pair expansions, then average the leaf kernel."""
    indices = [-15, -13, -2, 0, 1, 5, 6, 10, 13]
    z = {k: k % 7 - 3 for k in indices}
    p = {k: Q(1 + k % 9, 20) for k in indices}
    top = 64
    cases = 0
    for M in (2, 4, 8, 16, 32):
        total = 0
        for shift in range(top):
            def cell(k, size):
                return (k - shift) // size

            def run(I, size, parent):
                # Piecewise linear cutoff for the algebra only.
                h = max(0, min(1, 2 - sum(p[k] for k in I)))
                assert parent <= h
                if size == M:
                    return (1 - parent) * sum(z[k] for k in I)**2
                children = {}
                for k in I:
                    children.setdefault(cell(k, size//2), []).append(k)
                return ((h - parent) * sum(z[k] for k in I)**2 +
                        sum(run(J, size//2, h) for J in children.values()))

            leaf = pairs = 0
            for k in indices:
                for l in indices:
                    if cell(k, M) == cell(l, M):
                        leaf += z[k] * z[l]
                        continue
                    s = 2*M
                    while s <= top and cell(k, s) != cell(l, s):
                        s *= 2
                    I = [a for a in indices if s > top or cell(a, s) == cell(k, s)]
                    h = max(0, min(1, 2 - sum(p[a] for a in I)))
                    assert s >= 2*M
                    pairs += z[k]*z[l]*h
            assert run(indices, 2*top, 0) == leaf + pairs
            total += leaf
            cases += 1
        assert Q(total, top) == sum(z[k]*z[l]*max(0, 1-Q(abs(k-l), M))
                                    for k in indices for l in indices)
    print(cases, "exact truncated trees and five averaged leaf identities")


def shear():
    rng = Random(61029)
    for _ in range(20000):
        R = 2**rng.randint(10, 22)
        M = 2**rng.randint(1, R.bit_length()-1)
        k = rng.randint(-R//4, R//4)
        l = rng.randint(-R//4, R//4)
        while abs(k-l) <= 10:
            l = rng.randint(-R//4, R//4)
        m = 2**(abs(k-l).bit_length()-1)
        b = 2**rng.randint(0, m.bit_length()-4)
        s = 2*max(m, M)*2**rng.randint(0, 3)

        def h(y):
            return sqrt(R*R-y*y)

        def endpoint(i):
            y = i+rng.uniform(-1, 1)
            shift = rng.uniform(-1, 1)
            x = sqrt(h(y)**2+rng.uniform(-1, 1))
            return x-i/h(i)*shift+rng.uniform(-M, M)/R, y+shift

        x1, y1 = endpoint(k)
        x2, y2 = endpoint(l)
        v = rng.uniform(-2*b, 2*b)
        w = rng.uniform(-2*b*s, 2*b*s)/R
        X, Y = x1-x2-k/h(k)*v+w, y1-y2+v
        assert abs(Y-(k-l)) <= 4+2*b
        assert m/3 <= abs(Y) <= 3*m
        assert abs(k-Y) <= R/2
        assert abs(X-(h(k)-h(k-Y))) <= 50*b*s/R
        assert abs(k/h(k) - (k-Y)/h(k-Y)) >= abs(Y)/R - 1e-14
    print("20000 planar shear trials with two independent selector shifts")


def cycling():
    # Exponents only. None of the asymptotic trees is constructed.
    for m in (2, 4, 8, 16, 32, 64):
        logP, logn = 8**m, 32**m
        assert logn > logP
        assert 3*m.bit_length()+m+5*m < logP//2
        assert logn > 2*(m.bit_length()+logP)
    cases = 0
    for M in (16, 32, 64, 128):
        for width in range(1, M+1):
            split = sum((5-j)//M != (5+width-1-j)//M for j in range(M))
            assert split == width-1
            cases += 1
    print("six parameter checks and", cases, "exact comb boundary counts")


if __name__ == "__main__":
    assert __debug__
    tree()
    shear()
    cycling()
