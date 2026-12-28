"""Finite checks for Ray recurrence and a telescoping interference bound.
Python 3.10+, standard library only. Run without -O.
These are diagnostics for finite identities, not proofs of the PDE lemmas.
"""
from fractions import Fraction as F
from itertools import product
from math import expm1, fsum, log, pi, sin
from random import Random

rng = Random(20261227)
if not __debug__:
    raise SystemExit("Use ordinary Python with assertions enabled")


def tree(masses, charges):
    """Read the masses from the leaves. Include the empty formal children."""
    if len(masses) == 1:
        x = masses[0]
        b = next(charges)
        return x, b, x*b, []
    cut = rng.randrange(1, len(masses))
    x, a, left, terms = tree(masses[:cut], charges)
    y, b, right, other = tree(masses[cut:], charges)
    z = x+y
    c = a+b+next(charges)
    below = left+right+x*(c-a)+y*(c-b)
    assert below == z*c
    # Exact local drop for a piecewise-linear Dini primitive is tested below.
    return z, c, below, terms+other+[(x, y)]


def charges_test():
    count = 0
    for _ in range(300):
        n = rng.randint(2, 85)
        masses = [rng.randrange(0, 10**rng.randint(1, 8)) for i in range(n)]
        total = sum(masses)
        if not total:
            continue
        _, _, _, terms = tree(masses, (rng.randrange(10**6) for _ in range(2*n)))
        # omega(r)=2r-r^2, primitive of omega(r)/r is 2r-r^2/2.
        def potential(z):
            r = F(z, total)
            return z*(2*r-r*r/2)
        loss = F()
        entropy = []
        for x, y in terms:
            z = x+y
            if not z:
                continue
            r = F(z, total)
            b = F(x*y, z)
            local = potential(z)-potential(x)-potential(y)
            assert local >= 2*b*(2*r-r*r)
            loss += local
            entropy.append(float(b))
            count += 1
        assert loss == potential(total)-sum(map(potential, masses))
        rhs = fsum(x*log(total/x) for x in masses if x)
        assert 4*log(2)*fsum(entropy) <= rhs+1e-13*total
        for alpha in (.001, .05, .25, .5, .93, 1.):
            lhs = -4*expm1(-alpha*log(2))*fsum(
                (x*y/(x+y))*((x+y)/total)**alpha for x, y in terms if x+y)
            rhs = fsum(-x*expm1(alpha*log(x/total)) for x in masses if x)
            assert lhs <= rhs+2e-13*total
    print(count, "nonempty splits, exact Dini and path identities, power inequalities in floats")


def dyadic_test():
    # Enumerate shifts exactly. Separation at the preceding size determines
    # the first common ancestor, including the joined root of size 2P.
    events = 0
    for P in (4, 8, 16, 32, 64):
        for gap in range(1, P//2):
            counts = {}
            for shift in range(P):
                s = 1
                while s <= P and ((-shift)//s != (gap-shift)//s):
                    s *= 2
                counts[s] = counts.get(s, 0)+1
            m = 1 << (gap.bit_length()-1)
            for s, count in counts.items():
                prob = F(count, P)
                exact = min(1, F(2*gap, s)) - (0 if s == 2*P else min(1, F(gap, s)))
                assert prob == exact and prob <= F(4*m, s)
                events += 1
    print(events, "exact nonzero ancestor probabilities")


def balanced_test():
    for h in range(1, 121):
        for a in (.001, .125, .5, 1.):
            bill = fsum(2**(-a*j)/4 for j in range(h))
            ratio = 4*(1-2**(-a))*bill
            assert abs(ratio-(1-2**(-a*h))) < 5e-14
        assert F(h, 4) == sum(F(2**j, 4*2**j) for j in range(h))
    print("120 balanced depths, equality and unweighted growth")


def clock_test():
    for m in (2, 4, 8, 16, 32, 64):
        # Exact lengths, without constructing the enormous array.
        q = F(m-1, m)
        assert (1-q**(m*m-1))/(1-q)/m + q**(m*m-1) == 1
        assert 1-q**m > F(3, 5)
    for m, levels in ((2, 12), (4, 7), (8, 5)):
        weights = [0]*(levels+1)
        for word in product(range(m), repeat=levels):
            stop = next((i for i, x in enumerate(word) if x == 0), levels)
            weights[stop] += 1
        q = F(m-1, m)
        assert all(F(weights[i], m**levels) == q**i/m for i in range(levels))
        assert F(weights[-1], m**levels) == q**levels
    print("Stopping-time lengths and selection mass checked")


def refocusing_test():
    # Exact spatial Fourier coefficients of the half-period detector.
    # Output is the trace in the periodic model at a focus, before taking
    # the broad-envelope and vanishing-time-window limits on the line.
    print("Tones    detector fraction at focus     whole-cycle mean")
    for n in (4, 16, 64, 256, 1024, 4096):
        focus = .5-2*fsum((1-d/n)*sin(pi*d/2)/(pi*d) for d in range(1, n))
        assert -1e-12 <= focus <= 1/n+1e-12
        assert len({j*j for j in range(1, n+1)}) == n
        print(f"{n:5d}    {focus:24.12g}     0.5")


if __name__ == "__main__":
    charges_test()
    dyadic_test()
    balanced_test()
    clock_test()
    refocusing_test()

