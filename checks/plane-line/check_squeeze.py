"""Finite algebra and quadrature checks for notes/transfer/levels/squeeze.md."""

from fractions import Fraction as F
from itertools import product
import math

import numpy as np

C = 2 * math.sqrt(2 * math.pi)


def rational_checks():
    """Use real rational scores to test the two integrations by parts."""
    num = 0
    for a, b, ell in product(range(-3, 4), repeat=3):
        for p in [F(1, 2), F(3, 4), F(1), F(3, 2), F(2), F(5)]:
            one = p * (a*a + b*b) - (p-1)*a*ell
            q = 2*p*a*a - (3*p-1)*a*ell + p*ell*ell
            assert one + p*((a-ell)**2 - b*b) == q
            assert 8*p*q == (4*p*a - (3*p-1)*ell)**2 + (-p*p+6*p-1)*ell**2
            assert q >= 0
            num += 1
    print(num, "quadratic identities")
    for n in range(1, 256):
        r = F(n, 256)
        h2 = (1-r*r)/(4*r*r)
        assert F(1, 8) + h2/2 == 1/(8*r*r)
        assert 1 - 1/(4*r*r*h2) == -r*r/(1-r*r)
        assert 1/(4*r*r*h2*h2) == 4*r*r/(1-r*r)**2
    print("255 exact Gaussian variance identities")


# Test f(y) = exp(-y^2 / (4*a^2)) sum_j amp[j] exp(i*freq[j]*y).
# Each ordered pair produces a complex Gaussian in the squared window.
A2 = 1.19**2
FREQ = np.array([-2.3, -0.3, 1.6])
AMP = np.array([0.76+0.13j, 0.63-0.61j, -0.47+0.17j])


def pairs():
    for j, l in product(range(len(AMP)), repeat=2):
        yield AMP[j]*AMP[l].conjugate(), FREQ[j]-FREQ[l], (FREQ[j]+FREQ[l])/2


def realpart(v):
    assert np.max(abs(v.imag)) < 3e-13
    return v.real


def density(x, r):
    d = A2 + r*r
    y = A2*x/d
    amp = np.sqrt(A2/d)*np.exp(-x*x/(2*d))
    m, mx = 0j, 0j
    for c, delta, _ in pairs():
        term = c*amp*np.exp(1j*delta*y - 0.5*A2*r*r/d*delta**2)
        m += term
        mx += term*(-x + 1j*A2*delta)/d
    return realpart(m), realpart(mx)


def packet(x, k, r, blur, derivatives=True):
    d = A2 + r*r
    e = d + blur*blur
    var = A2*r*r/d
    amp = (C*var/r)*np.sqrt(d/e)*np.exp(-x*x/(2*e))
    z, zx, zxx, zk, zkk = 0j, 0j, 0j, 0j, 0j
    for c, delta, mid in pairs():
        term = c*amp*np.exp(1j*delta*A2*x/e - (delta*A2*blur)**2/(2*d*e))
        term = term*np.exp(-var*(2*(k-mid)**2 + delta**2/2))
        z += term
        if derivatives:
            sx = (-x + 1j*delta*A2)/e
            sk = -4*var*(k-mid)
            zx += term*sx
            zxx += term*(sx*sx - 1/e)
            zk += term*sk
            zkk += term*(sk*sk - 4*var)
    if derivatives:
        return tuple(map(realpart, (z, zx, zxx, zk, zkk)))
    return realpart(z)


def conditional_moments(x, k, r):
    """Convolve the unit window in both coordinates. Integrate l^0, l^1, l^2."""
    d = A2 + 1
    e = d + r*r
    var = A2/d
    h2 = (1-r*r)/(4*r*r)
    den = 1 + 4*var*h2
    amp = C*var*np.sqrt(d/(e*den))*np.exp(-x*x/(2*e))
    mass, first, second = 0j, 0j, 0j
    for c, delta, mid in pairs():
        term = c*amp*np.exp(1j*delta*A2*x/e - (delta*A2*r)**2/(2*d*e))
        term = term*np.exp(-var*(2*(k-mid)**2/den + delta**2/2))
        mean = mid + (k-mid)/den
        mass += term
        first += term*mean
        second += term*(mean**2 + h2/den)
    return tuple(map(realpart, (mass, first, second)))


def quad(n=224):
    # Trapezoidal grid. Hold it fixed during a derivative at each resolution.
    x = np.linspace(-16, 16, 3*n+1)[:, None]
    tests = 0
    for blur, r, lam in product([0, 1], [0.14, 0.31, 0.48, 0.89, 1.35], [0.6, 7]):
        k = np.linspace(-4-6/r, 4+6/r, n+1)[None, :]
        weight = ((x[1, 0]-x[0, 0])*(k[0, 1]-k[0, 0])/(2*np.pi))
        weights = np.ones((x.size, k.size))*weight
        weights[[0, -1], :] *= 0.5
        weights[:, [0, -1]] *= 0.5
        z, zx, zxx, zk, zkk = packet(x, k, r, blur)
        m, mx = density(x, r)
        assert m.min() > 0 and z.min() > 0
        a, ell = r*zx/z, r*mx/m
        v = z/(lam*C*r*m)
        curvature = 1 + r*r*(zxx/z - (zx/z)**2) + (zkk/z - (zk/z)**2)/(4*r*r)
        if not blur:
            # Test the curvature identity with both log denominators cleared.
            assert np.max(abs(z*z*curvature)) < 2e-12
            w = v
            p = 2
        else:
            assert np.min(z*curvature) > -2e-12
            w = np.sqrt(v)/(2*(1+np.sqrt(v))**2)
            p = 1+(1-np.sqrt(v))/(2*(1+np.sqrt(v)))
            if r < 1:
                mass, first, second = conditional_moments(x, k, r)
                assert np.max(abs(mass-z)) < 2e-13
                var = second/mass - (first/mass)**2
                left = r*r*(zxx/z - (zx/z)**2) - r*r/(1-r*r) + 4*r*r*var/(1-r*r)**2
                assert np.max(abs(z*(curvature-left))) < 2e-12
                assert np.min(var) > 0
        q = 2*p*a*a - (3*p-1)*a*ell + p*ell*ell
        rhs = np.sum(weights*z*w*(q+curvature))

        def integral(offset):
            scale = r*np.exp(-offset)
            zz = packet(x, k, scale, blur, False)
            mm = density(x, scale)[0]
            vv = zz/(lam*C*scale*mm)
            phi = np.sqrt(vv)/(1+np.sqrt(vv)) if blur else vv
            return np.sum(weights*zz*phi), zz

        h = 0.0003
        di, dz = 0.0, 0.0
        for j, coeff in [(-2, 1), (-1, -8), (1, 8), (2, -1)]:
            val, arr = integral(j*h)
            di += coeff*val/(12*h)
            dz += coeff*arr/(12*h)
        assert np.max(abs(dz - (-r*r*zxx + zkk/(4*r*r)))) < 2e-9
        assert abs(di-rhs) < 1e-8, (n, blur, r, lam, di, rhs)
        assert rhs > 0
        tests += 1
    print(tests, "packet scale derivatives and integrated identities on", 3*n+1, "by", n+1)


if __name__ == "__main__":
    rational_checks()
    quad()
    quad(320)
