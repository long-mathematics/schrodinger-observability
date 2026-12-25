"""Consistency checks for subquadratic deletions. Run with Python 3 and NumPy.

The finite tests below do not prove restriction or observation estimates.
"""
from fractions import Fraction as Q

import numpy as np
from numpy.testing import assert_allclose as close


def exponents():
    # The upper endpoint for strict summability of the bilinear tail
    # follows from (n+2)/q - n > alpha * (1-1/q).
    count = 0
    for n in range(1, 101):
        lower = Q(n+3, n+1)
        upper = Q(n+2, n)
        assert (n+2)/lower-n == 1-1/lower
        for alpha in [Q(0), Q(1, 2), Q(9, 10), Q(999999, 1000000)]:
            cutoff = (n+2+alpha)/(n+alpha)
            assert lower < cutoff <= upper
            q = (lower+cutoff)/2
            a = (n+2)/q-n
            assert alpha-1 < 0 and alpha*(1-1/q)-a < 0
            # Sphere dilation, angular localization, shell thickness,
            # and volume of the restricted physical box.
            assert n-(n+1)/q+a-1+(1-1/q) == 0
            count += 1
    # In two dimensions, q=2 comes from the sum map directly.
    q = Q(2)
    a = 3/q-1
    assert a == 1-1/q == Q(1, 2)
    for p in [Q(1), Q(2), Q(201, 100), Q(3)]:
        assert (p > 1 and p*(1-1/q) > 1) == (p > 2)
    print(count, "rational power tests and planar logarithmic threshold passed")


def heat_identity():
    # Differentiate every ordered pair in |H|^2 on the left. Build
    # the gradient from the original complex sum on the right.
    rng = np.random.default_rng(937)
    count = 0
    for d in (2, 3, 5, 9):
        for tau in (.05, .5, 3., 20.):
            for _ in range(12):
                k, x = rng.normal(size=(2, d))
                freq = k + rng.normal(size=(13, d))/np.sqrt(tau*d)
                coeff = rng.normal(size=13)+1j*rng.normal(size=13)
                dist2 = ((freq-k)**2).sum(axis=1)
                z = coeff*np.exp(1j*(freq@x)-tau*dist2)
                pairs = np.outer(z, z.conj())
                sums = freq[:, None]+freq[None, :]-2*k
                diffs = freq[:, None]-freq[None, :]
                lap_k = (pairs*(4*tau**2*(sums**2).sum(axis=2)-4*tau*d)).sum()
                lap_x = -(pairs*(diffs**2).sum(axis=2)).sum()
                grad = 1j*(z@freq-k*z.sum())
                rhs = (-4*d*tau*abs(z.sum())**2
                       + 16*tau**2*np.linalg.norm(grad)**2-4*tau**2*lap_x)
                close(lap_k, rhs, atol=1.e-10, rtol=1.e-12)
                count += 1
    print(count, "complex Gaussian differential identities passed")


def multiplicity():
    # Integer translations permute each spatial grid, so the exact
    # change of variables for the boundary term has a discrete model.
    rng = np.random.default_rng(129)
    side = 43
    k = np.arange(-7, 8)
    w = rng.random((len(k), side))
    u = rng.random(side)
    detector = rng.integers(0, 2, side)
    signal = u*(1+9*detector)
    for t in (-11, -2, 0, 1, 5):
        shifted = np.array([np.roll(row, 2*t*i) for row, i in zip(w, k)])
        V = 1+shifted.sum(axis=0)
        direct = sum(row@np.roll(signal/V, -2*t*i) for row, i in zip(w, k))
        reduced = signal@(1-1/V)
        close(direct, reduced, atol=1.e-12, rtol=0)
        assert direct <= signal.sum()
    print("Five boundary multiplicity checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    exponents()
    heat_identity()
    multiplicity()
