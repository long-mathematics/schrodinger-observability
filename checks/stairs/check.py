"""Finite numerical checks for the changing-scale argument."""
from fractions import Fraction as Q
import numpy as np


def recursion():
    cases = 0
    for b in (2, 3, 5, 8, 16, 29, 64):
        for j in range(257):
            u = Q(b*j, 256)
            assert 1-(1-u/b)**b <= u/(1+u/4)
            cases += 1
    print(cases, "exact checks of the branching recursion with c=1/4")


def tree():
    rng = np.random.default_rng(4312)
    cases = 0
    for n in (3, 11, 27):
        P = 2**(2+n.bit_length())
        z = rng.normal(size=n)+1j*rng.normal(size=n)
        D = np.exp(4*rng.normal(size=n))
        for shift in range(P):
            intervals = [tuple(range(n))]
            for size in (P >> i for i in range(P.bit_length())):
                labels = (np.arange(n)-shift)//size
                intervals.extend(tuple(np.flatnonzero(labels == h)) for h in set(labels))
            for q in (.005, .03, .5):
                pairs = np.zeros((n,n))
                budget = np.zeros(n)
                total = 0.
                # Use a piecewise linear cutoff for this algebra check.
                for i,I in enumerate(intervals):
                    v = list(I)
                    mass = D[v].sum()/q
                    h = np.clip(2-mass, 0., 1.)
                    psi = 1/(1+mass)
                    if i == 0:
                        dh, dp = h, psi
                    else:
                        parent = next(J for J in reversed(intervals[:i]) if I[0] in J)
                        p = D[list(parent)].sum()/q
                        dh, dp = h-np.clip(2-p, 0., 1.), psi-1/(1+p)
                    if i >= len(intervals)-n:
                        dh += 1-h
                        dp += 1-psi
                    assert -1e-12 <= dh <= 10*dp+1e-12
                    budget[v] += dp
                    pairs[np.ix_(v,v)] = h
                    total += dh*abs(z[v].sum())**2
                np.fill_diagonal(pairs, 1.)
                assert np.max(abs(budget-1)) < 1e-12
                assert abs(total-np.vdot(z, pairs@z)) < 1e-10
                cases += 1
    print(cases, "shifted tree identities and telescoping budgets")


def support():
    rng = np.random.default_rng(436)
    for _ in range(10000):
        m = 2**rng.integers(3, 10)
        gap = rng.choice([-1, 1])*rng.integers(max(11, m), 2*m)
        k = rng.integers(-1000, 1000)
        l = k-gap
        xi, eta = rng.uniform(-1, 1, 2)+[k, l]
        M = 2**rng.integers(0, 15)
        b = 2**rng.integers(0, int(np.log2(m))-2)
        s = 2*m*2**rng.integers(0, 4)
        a, c = rng.uniform(-1, 1, 2)
        h = rng.uniform(-2*b, 2*b)
        zeta = xi-eta+a-c+h
        sigma = (eta**2-xi**2-2*k*a+2*l*c-2*k*h+
                 rng.uniform(-2*M, 2*M)+rng.uniform(-2*b*s, 2*b*s))
        assert abs(zeta-gap) <= 4+2*b
        assert m/3 <= abs(zeta) <= 3*m
        assert abs(sigma+2*k*zeta-zeta**2) <= 64*(b*s+M)
    print("10000 randomized sheared frequency support checks")


if __name__ == "__main__":
    assert __debug__
    recursion()
    tree()
    support()
