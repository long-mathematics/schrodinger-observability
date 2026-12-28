"""Tests for stripes.md. Requires NumPy and enabled assertions."""
from fractions import Fraction as F
from math import gcd
from random import Random
import numpy as np


def phase(t, r, x):
    return r*x + t*r*r


def check_weyl(rng):
    # Exact exponent comparison with nonintegral positive and negative inputs.
    for _ in range(5000):
        t, s, r, v, x = [F(rng.randint(-1000, 1000), rng.randint(1, 100))
                         for _ in range(5)]
        a = phase(t, r, x) + phase(s, v, x + 2*r*t)
        b = phase(s, v, x) + phase(t, r, x + 2*v*s)
        assert a - b == 2*r*v*(t-s)
    print("5000 exact commutator phases")


def check_covariance():
    # A separate finite-dimensional test on a cyclic Heisenberg representation.
    rng = np.random.default_rng(224757)
    count = 0
    for n in (3, 7, 8, 17, 64, 101):
        k = np.arange(n)
        for _ in range(128):
            x, y, z, w = rng.integers(0, n, size=4)
            f = rng.normal(size=n) + 1j*rng.normal(size=n)
            f /= np.linalg.norm(f)
            af = np.exp(2j*np.pi*k*x/n)*np.roll(f, -y)
            bf = np.exp(2j*np.pi*k*z/n)*np.roll(f, -w)
            ab = np.exp(2j*np.pi*k*x/n)*np.roll(bf, -y)
            ba = np.exp(2j*np.pi*k*z/n)*np.roll(af, -w)
            omega = np.exp(2j*np.pi*(y*z-x*w)/n)
            assert np.linalg.norm(ab - omega*ba) < 3e-13
            a2 = abs(np.vdot(f, af))**2
            b2 = abs(np.vdot(f, bf))**2
            assert abs(1-omega)**2 * a2*b2 <= 4*(1-a2)*(1-b2) + 1e-12
            count += 1
    print(f"{count} cyclic covariance tests")


def check_variation(rng):
    blocks = 0
    cases = 1024
    for _ in range(cases):
        values = [F(rng.randint(1, 5), 2**rng.randint(0, 18))
                  for _ in range(rng.randint(1, 120))]
        v = sum(abs(a-b) for a, b in zip(values, values[1:]))
        starts = [values[0]]
        for b in values:
            if not starts[-1]/2 <= b <= 2*starts[-1]:
                starts.append(b)
        blocks += len(starts)
        assert 2*sum(starts) <= 4*v + 2*max(values)
    print(f"{cases} step functions and {blocks} blocks, variation bound verified")


def check_tent():
    for r in (64, 79, 128, 257, 512):
        centers = sorted(F(a, 2*q) for q in range(r, 2*r)
                         for a in range(1, r) if gcd(a, q) == 1)
        assert len(centers)*8 >= r*r
        assert min(b-a for a, b in zip(centers, centers[1:])) >= F(1, 8*r*r)
        for b in (2, 4, 16, 53):
            # h = 1/b**2. Work with the integer tent and the
            # worst-case angular error using pi < 22/7.
            h = F(1, b*b)
            n = 10*r*b
            square = 2*sum(k*k for k in range(1, n)) + n*n
            assert 3*square == n*(2*n*n+1)
            assert F(2*n, square) <= F(3, n*n)
            q = 2*r-1
            cross = sum((n-abs(k))*(n-abs(k+q)) for k in range(-n, n-q+1))
            assert F(cross, square) >= 1 - F(3, 50)*h
            angle = 2*F(22, 7)*n*2*q*h/(1000*r*r)
            assert (1-h/20)*(1-angle*angle/2)*F(cross, square) >= 1-h
            length = len(centers)*2*h/(1000*r*r)
            assert length >= h/4000
        print(f"R={r}, {len(centers)} disjoint intervals at each of 4 thresholds")


def check_line():
    # Evaluate both the translated frequency bumps and the factorization in (5).
    # Use a constant Fourier transform on [-1/8,1/8], for which the integrals
    # of the quadratic phase differences are exact sinc factors.
    count = 0
    for r, b in ((64, 2), (83, 3), (128, 4)):
        n, width = 10*r*b, 100*r*b
        k = np.arange(-n, n+1)
        a = 1 - abs(k)/n
        a /= np.linalg.norm(a)
        for q in (r, r+3, 2*r-1):
            for m in (1, r//3, r-1):
                for sign in (-1, 0, 1):
                    h = 1/b**2
                    t = m/(2*q) + sign*h/(1000*r*r)
                    j = k[:-q]
                    phase = np.exp(-2j*np.pi*t*((j+q)**2-j**2))
                    direct = abs(np.sum(a[:-q]*a[q:]*phase*np.sinc(t*q/(2*width))))
                    reduced = abs(np.sinc(t*q/(2*width))*np.sum(
                        a[:-q]*a[q:]*np.exp(-2j*np.pi*j*(2*t*q-m))))
                    assert abs(direct-reduced) < 2e-10
                    assert direct >= 1-h
                    count += 1
    print(f"{count} line-wave sinc and phase comparisons")


if __name__ == "__main__":
    assert __debug__
    rng = Random(280725)
    check_weyl(rng)
    check_covariance()
    check_variation(rng)
    check_tent()
    check_line()
