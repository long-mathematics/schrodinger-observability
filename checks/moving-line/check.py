"""Independent numerical identities and consistency checks. Run with assertions."""
from math import gcd
from pathlib import Path
import numpy as np

def talbot():
    rng = np.random.default_rng(7193)
    B = 48
    m = np.arange(-6*B, 6*B+1)
    j = np.arange(-24, 25)
    cases = 0
    for b in range(1, 26):
        l = gcd(b, 2)
        k = np.arange(b)
        for a in range(b):
            if gcd(a, b) != 1:
                continue
            co = np.fft.fft(np.exp(-2j*np.pi*((a*k*k) % b)/b))/b
            active = np.flatnonzero(abs(co) > 1e-9)
            assert len(active) == b//l
            assert np.all((active-active[0]) % l == 0)
            assert np.max(abs(abs(co[active])-np.sqrt(l/b))) < 1e-12
            for sign in (-1, 0, 1):
                c = 1 + 2j*sign*B/b
                X = rng.uniform(-.5, .5, (5, 1))
                direct = np.exp(-np.pi*c*(m/B)**2 +
                                2j*np.pi*(X*m-((a*m*m) % b)/b)).sum(1)
                dist = X[:, :, None] + k[None, :, None]/b-j
                packet = B/np.sqrt(c)*(np.exp(-np.pi*B*B*dist**2/c).sum(2) @ co)
                assert np.max(abs(direct-packet)) < 1e-8
                cases += 1
    print(cases, "Talbot comparisons, including even denominators and both chirp signs")

def lens():
    # For data exp(-w^2) at time s compare the evolved Gaussian density
    # under rescaling against the evaluated Fourier integral in the paper.
    count = 0
    for s in (-1000., -1., .5, 1., 1000.):
        d = 1+abs(s)
        for t in np.linspace(0, 1, 17):
            tau = t-s
            if abs(tau) < .25:
                continue
            r = -d*d/tau
            y = np.linspace(-10, 10, 101)
            x = y*tau/d
            p = 1+4j*tau
            lhs = np.sqrt(abs(tau)/d)*abs(np.exp(-x*x/p)/np.sqrt(p))
            q = 1+1j*r/(4*d*d)
            rhs = abs(np.exp(-y*y/(16*d*d*q))/np.sqrt(4*d*q))
            assert np.max(abs(lhs-rhs)) < 1e-12
            count += 1
    print(count, "Gaussian lens density comparisons")

def table():
    rows = [line.split() for line in Path(__file__).with_name("attack.txt").read_text().splitlines()]
    assert len(rows) == 18 and max(float(row[8]) for row in rows) < 1e-8
    expected = {12: (.177296, .049654), 24: (.178327, .051732), 48: (.176752, .050126)}
    for N in expected:
        for f, want in zip((.5, .25), expected[N]):
            group = [row for row in rows if int(row[0]) == N and float(row[4]) == f]
            assert {row[3] for row in group} == {"focus", "digits", "blocks"}
            assert round(min(float(row[7]) for row in group), 6) == want
    print("All six reported minima match the 18 trial logs")

if __name__ == "__main__":
    assert __debug__
    talbot()
    lens()
    table()
