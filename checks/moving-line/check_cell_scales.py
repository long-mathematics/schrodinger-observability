"""Diagnostics for cell-scales.md and cell-coefficients.md, using NumPy."""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor, pi
from random import Random

import numpy as np


def packet_average():
    # Check the packet identity on the circle by exact sums of modes.
    # Compare the spatial packet densities with autocorrelation filtering.
    rng = np.random.default_rng(62671)
    total = 0
    for h in [2, 3, 7, 13, 20]:
        k = np.arange(-31, 32)
        centers = np.arange(k[0]-4*h, k[-1]+4*h+1)
        x = np.linspace(0, 2*pi, 256, endpoint=False)
        psi = np.zeros(len(x))
        z = np.arange(-4*h+1, 4*h)
        psi[z] = np.exp(-1/(1-(z/(4*h))**2))
        psi /= np.linalg.norm(psi)
        bump = psi[(k[:, None]-centers[None, :]) % len(x)]
        assert np.max(abs(np.sum(bump**2, axis=1)-1)) < 1e-13
        filt = np.fft.ifft(abs(np.fft.fft(psi))**2).real
        assert filt[:2*h+1].min() > 0.15
        for s in [-0.5, -0.25, 0, 0.21, 0.5]:
            a = rng.normal(size=len(k)) + 1j*rng.normal(size=len(k))
            a /= np.linalg.norm(a)
            waves = a[:, None]*np.exp(1j*np.outer(k, x)-1j*k[:, None]**2*s/h)
            left = (abs(bump.T @ waves)**2).sum(0)
            right = np.fft.ifft(filt*np.fft.fft(abs(waves.sum(0))**2))
            assert np.max(abs(left-right)) < 1e-11
            total += len(x)
    print(total, "packet mixture samples and autocorrelation lower bounds")


def scales():
    rng = Random(4179)
    count = 0
    for _ in range(3000):
        # Negative logs of the two radii.
        a = F(rng.randint(10, 10000), 4)
        p = rng.randint(1, 130)
        b = a*rng.choice([F(rng.randint(1, p)), F(1, rng.randint(1, p))])
        z, end = sorted([a, b])
        steps = 0
        while z < end:
            y = min(2*z, end)
            # H=exp(y), r=exp(-z), so H*r^2<=1 and H*r>=1.
            assert y-2*z <= 0 <= y-z
            z = y
            steps += 1
        assert 2**steps <= 2*p
        count += 1
    print(count, "power chains, slab lengths and convolution scales")


def geometry():
    rng = Random(83146)
    count = 0
    for _ in range(10000):
        c = F(rng.randrange(-100000, 100001), rng.randint(1, 50))
        h = rng.randint(2, 256)
        s = F(rng.randint(-1000, 1000), 2000*h)
        a = rng.randint(-100, 100)
        b = floor(a-2*c*s)
        assert b-floor(-2*c*s) == a
        assert b <= a-2*c*s < b+1
        for q in [-8, -4, 0, 4, 8]:
            assert abs(2*h*q*s) <= 8
            for y in [-45, -20, 20, 45]:
                assert abs(y-2*h*q*s) >= F(3, 5)*abs(y)
        # A gap outside the enlarged input cannot return to the test interval.
        assert min(abs(y-x) for y, x in product([b-50, b+51],
                                                [b-3, b+3])) > 45
        count += 1
    print(count, "exact moving cell bijections and off-support phase tests")


def cutoff_removal():
    # Test the small-blur cutoff replacement on high frequencies in
    # neighboring cells with independent coefficients.
    rng = np.random.default_rng(45981)
    total = 0
    a = np.arange(-4, 5)
    x = np.linspace(-1, 1, 281)
    z = np.linspace(-10, 10, 4001)
    mass = np.exp(-z*z/2)
    mass /= mass.sum()
    for s in [0.01, 0.04, 0.12]:
        for h in [1.5, 3, 5, 8]:
            freq = rng.uniform(h, 2*h, size=len(a))/s
            angle = rng.uniform(-pi, pi, size=len(a))
            def value(y):
                n = np.floor(y+0.5).astype(int)+4
                return np.cos(pi*(y-a[n]))**2*np.cos(y*freq[n]+angle[n])
            # Compare the actual blur with the frozen cutoff formula.
            y = x[:, None]+s*z[None, :]
            truth = (value(y)*mass).sum(1)
            n = np.floor(x+0.5).astype(int)+4
            frozen = value(x)*np.exp(-0.5*(freq[n]*s)**2)
            assert np.max(abs(frozen)) <= np.exp(-0.5*h*h)+1e-13
            # Sum of absolute changes bounded by pi times the displacement
            # by integrating the slopes of the tapered cell profiles.
            assert np.max(abs(truth-frozen)) <= pi*s*np.sqrt(2/pi)+1e-8
            total += len(x)
    print(total, "cellwise Gaussian cutoff and suppression checks")


def frequency_count():
    # Verify bounded multiplicity after changing frequency units.
    total = 0
    for j in range(1, 101):
        # H=2^(j/2), scaled range [S/(2 sqrt H),4 S/sqrt H].
        counts = {}
        for k in range(ceil(j/4), floor(j/2)+1):
            for l in range(floor(k-1-j/4), floor(k+2-j/4)+1):
                assert l >= -1
                counts[l] = counts.get(l, 0)+1
        assert max(counts.values(), default=0) <= 4
        total += sum(counts.values())
    print(total, "octave incidences with multiplicity at most four")


if __name__ == "__main__":
    packet_average()
    scales()
    geometry()
    cutoff_removal()
    frequency_count()
