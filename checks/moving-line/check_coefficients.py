"""Finite diagnostics for coefficients.md and moving-measures.md.
Python 3.10+, NumPy. These do not certify the limit arguments.
"""

from itertools import product
from math import exp, log, pi, sqrt
from random import Random

import numpy as np


def gram_tests():
    rng = np.random.default_rng(240756)
    total = steps = 0
    for p in [5, 9, 13, 19]:
        z = np.arange(p)
        for pattern in range(5):
            f = rng.normal(size=p) + 1j*rng.normal(size=p)
            if pattern == 0:
                f = np.exp(2j*pi*z*z/p)
            elif pattern == 1:
                f = (z % 3 == 0).astype(complex)
            f /= np.linalg.norm(f)
            vs, ws, pts = [], [], []
            alpha = 0.18
            for a, b in product(z, repeat=2):
                v = np.exp(2j*pi*a*z/p)*np.roll(f, -b)
                w = np.roll(np.exp(-2j*pi*a*z/p)*f, b)
                e = np.vdot(f, v)
                if abs(e) >= alpha:
                    vs.append(v*np.conj(e)/abs(e))
                    ws.append(w*e/abs(e))
                    pts.append((a, b))
            v, w = np.array(vs), np.array(ws)
            a, b = np.array(pts).T
            det = (np.outer(a, b)-np.outer(b, a))/p
            left, right = v @ v.conj().T, w.conj() @ w.T
            assert np.max(abs(left-np.exp(-2j*pi*det)*right)) < 1e-12
            total += len(v)**2
            beta = 0.03125
            s = alpha**2/100
            while True:
                def potential(j):
                    return sum(np.linalg.norm(mat[j].mean(0))**2
                               for mat in [v, w])
                deviations = []
                tests = []
                for mat in [v, w]:
                    m = mat.mean(0)
                    deviations.append(abs(mat @ mat.conj().T-np.vdot(m, m)))
                    products = np.vstack((mat, m)) @ mat.conj().T
                    tests.extend([products.real, products.imag])
                failures = np.maximum(*deviations) > s
                if failures.mean() <= beta:
                    assert np.all(abs(det-np.round(det))[~failures] <= 1/100)
                    break
                tests = np.vstack(tests)
                u = tests[np.argmax(tests.var(1))]
                c = beta*s*s/16
                assert u.var() >= c
                j = u >= u.mean()
                assert min(j.mean(), (~j).mean()) >= c/8
                if potential(~j) > potential(j):
                    j = ~j
                assert potential(j) >= potential(slice(None))+c**2/16-1e-13
                v, w = v[j], w[j]
                det = det[j][:, j]
                steps += 1
    print(total, "finite Weyl Gram identities and", steps, "selection steps")


def geometry_tests():
    # Use beta=2^-1024 and gamma=1/1000, working with their roots.
    delta = 1/64
    d = ((delta/4)**2*(1-delta/2)/4)**2
    q = 8*2.0**-128+4*exp(-1/(2*(40/1000)**2))
    assert q*(1+log(2/q)) < d*delta/2
    assert 200*2.0**-256 < 0.01
    rng = Random(33042)
    num = 0
    for _ in range(3000):
        p = 2**(-rng.uniform(0, 10))
        r = 2**rng.randint(1, 15)
        t = rng.random()*(1-p/2)
        u = rng.uniform(t+p/2, 1)
        y, z = r*rng.uniform(1, 2), r*rng.uniform(1, 2)
        det = 2*y*z*(u-t)
        assert det > 0.999999*p*r*r
        a, b = rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5)
        dx = (-z*a+y*b)/det
        dy = (-2*z*u*a+2*y*t*b)/det
        assert abs(2*y*t*dx-y*dy-a) < 1e-9
        assert abs(2*z*u*dx-z*dy-b) < 1e-9
        assert dx*dx+dy*dy <= (5/(r*p))**2
        num += 1
    print(num, "determinant prediction checks and a rounding entropy budget")


def windows():
    # Compare marginal of the Fourier formula for F with the convolution
    # in physical space.  b and f are unit Gaussians of arbitrary precision.
    num = 0
    k = np.linspace(-28, 28, 8001)
    x = np.linspace(-36, 36, 9001)
    for s, a, q, t, z, tau in product([0.5, 1.5, 4], [0.7, 3], [-1, 1.5],
                                       [-0.49, -0.07, 0.27, 0.5],
                                       [-1.2, 0.3, 1.1], [0, 0.2, 4]):
        # f=(s/pi)^.25 exp(-s*x^2/2 + iqx), b=(a/pi)^.25 exp(-a*x^2/2).
        time = t if tau == 0 else -1j*tau
        c = 1/s+1/a+2j*time
        fhat = (s*a/pi**2)**0.25*np.sqrt(2*pi/(s*a*c))
        v = fhat*np.exp(-(k-q)**2/(2*s)
                         + (-(k-q)/s+1j*(z-2*t*k))**2/(2*c))
        left = (abs(v)**2).sum()*56/8000/(2*pi)
        d = 1+4*s*s*t*t
        rho = sqrt(s/(pi*d))*np.exp(-s*(x-2*t*q)**2/d)
        h = 1 if tau == 0 else 1+2*a*(tau-1j*t)
        window = (a/pi)**0.25/np.sqrt(h)*np.exp(-a*(x-z)**2/(2*h))
        right = (rho*abs(window)**2).sum()*72/9000
        assert abs(left-right) < 1e-11
        num += 1
    print(num, "moving-window marginals at real and interior times")


def octave_tests():
    # Frequency arithmetic in the polynomial test and cutoffs.
    rng = Random(9356250)
    count = 0
    for _ in range(6000):
        r = 2**rng.randint(0, 20)
        k = rng.randint(0, 30)
        j = rng.randint(0, 40)
        x = rng.randrange(2**j, 2**(j+1))*rng.choice([-1, 1])
        y = rng.randint(-k*r, k*r)
        if abs(x) > (2*k+2)*r:
            assert abs(abs(x+y).bit_length()-1-j) <= 1
            count += 1
    print(count, "far-frequency neighbor tests")
    count = 0
    x = np.arange(128)*2*pi/128
    for _ in range(90):
        times, n = 9, 22
        # Complex coefficients on positive frequencies, with reflection.
        c = np.array([[rng.random()*np.exp(2j*pi*rng.random())
                       for j in range(n)] for t in range(times)])
        c *= np.array([0.5**(j/4) for j in range(n)])
        a = 2*abs(c).mean(0)
        order = np.argsort(-a)
        k, m = sorted(rng.sample(range(1, n), 2))
        assert a[order[m]] <= a.sum()/(m+1)
        mid = order[k:m]
        e = 2*abs(c[:, mid]).sum(1)
        vals = 2*(c[:, mid] @ np.exp(1j*np.outer(2**mid, x))).real
        diff = vals+e[:, None]
        assert diff.min() > -1e-12
        assert diff.max(1).mean() <= 2*a[mid].sum()+1e-12
        count += 1
    print(count, "signed octave removals and integrated error checks")


def reverse_tests():
    rng = Random(9573245)
    checks = 0
    for _ in range(1000):
        points = sorted(set(rng.sample(range(-1000, 1001), rng.randint(2, 60))))
        while len(points) > 1:
            width = points[-1]-points[0]
            j = width.bit_length()-1
            parts = [[] for _ in range(8)]
            for x in points:
                parts[min(7, (8*(x-points[0]))//width)].append(x)
            for u in parts:
                if len(u) > 1:
                    assert (u[-1]-u[0]).bit_length()-1 < j
                    checks += 1
            points = max(parts, key=len)
    print(checks, "clique subdivisions dropping a distance octave")
    z = np.arange(97)/96
    for n in [1, 2, 3]:
        for _ in range(30):
            v = [rng.uniform(-1e6, 1e6) for i in range(n)]
            phases = np.exp(1j*np.outer(z, v))
            labels = np.floor(np.mod(np.outer(z, v), 2*pi)*7/(2*pi))
            same = np.all(labels[None, :, :] == labels[:, None, :], axis=2)
            assert same.mean() >= 7**(-n)
            assert np.max(abs(phases[None, :, :]-phases[:, None, :])[same]) < 1
    print(90, "finite phase-return probability tests")


if __name__ == "__main__":
    gram_tests()
    geometry_tests()
    windows()
    octave_tests()
    reverse_tests()
