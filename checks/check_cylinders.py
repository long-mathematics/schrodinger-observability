"""Finite consistency tests for Observation of planar Schrödinger waves with one spatial period.

Run with Python 3.10+ and NumPy, without -O. No sampling check proves a uniform estimate.
"""
from collections import Counter
from math import log, pi
import numpy as np
from numpy.testing import assert_allclose

rng = np.random.default_rng(265359)


def complex_samples(size):
    return rng.standard_normal(size) + 1j*rng.standard_normal(size)


def log_laplacian():
    """Compare the Hessian computation with a five-point difference on harmonic test data."""
    def z(y, r):
        return np.exp(1j*y-r)

    def harmonic(y, r):
        w = z(y, r)
        return .36*w-.21j*w**2, 1.4+(.35j*w+.15*w**3).real

    y = rng.uniform(0, 2*pi, 120)
    r = rng.uniform(.01, 2.5, y.shape)
    w = z(y, r)
    u, H = harmonic(y, r)
    C = np.stack([u.real, u.imag], axis=1)
    dw = 1j*(.36*w-.42j*w**2)
    dh = 1j*(.35j*w+.45*w**3)
    # The two columns of the real Jacobian are U' and iU'.
    dUdotdH = np.stack([(dw*dh.conj()).real, (dw*dh.conj()).imag], axis=1)
    for d in [.02, .1, .3, .85]:
        def potential(y, r):
            a, b = harmonic(y, r)
            return (d*b)**2*np.log1p(abs(a/(d*b))**2)
        s = abs(u/(d*H))**2
        cross = 4*C*(s/H/(1+s)**2)[:, None]
        hh = 2*d*d*(np.log1p(s)-s/(1+s)-2*(s/(1+s))**2)
        assert np.all(hh >= -4*d*d)
        assert np.all(np.linalg.norm(cross, axis=1) <= 2*d)
        predicted = (4*abs(dw)**2/(1+s)**2 +
                     2*np.sum(cross*dUdotdH, axis=1) + hh*abs(dh)**2)
        a = .0005
        def laplacian(a):
            return (potential(y+a, r)+potential(y-a, r)+potential(y, r+a)
                    +potential(y, r-a)-4*potential(y, r))/a**2
        numerical = (4*laplacian(a)-laplacian(2*a))/3
        assert_allclose(predicted, numerical, rtol=1e-6, atol=2e-8)
        assert np.all(predicted >= (s <= 1)*abs(dw)**2 -
                      8*d*(abs(dw)**2+abs(dh)**2)-1e-13)
    print("Logarithmic potential: 480 Laplacian and Hessian checks passed")


def bands():
    """Check dyadic leakage and the vertical square bound for analytic polynomials."""
    k = np.unique(np.r_[np.arange(1, 128), 2**np.arange(7, 30)-1,
                         2**np.arange(7, 30)])
    j = np.arange(-15, 86)
    s = k[:, None]*np.exp2(-j)
    b = np.exp(-s)*(-np.expm1(-s))
    assert_allclose(b.sum(axis=1), 1, atol=1e-14)
    ell = np.floor(np.log2(k)).astype(int)
    assert np.all(b <= 2*np.exp2(-abs(j-ell[:, None]))+1e-15)
    assert np.all((b*b).sum(axis=1) >= (np.exp(-2)*(1-np.exp(-1)))**2)
    assert np.all((b*b).sum(axis=1) <= 1+1e-14)
    k, b = k[:40], b[:40]
    z = complex_samples(k.size)
    z /= np.linalg.norm(z)
    g = np.exp(1j*np.arange(256)[:, None]*(2*pi/256)*k)*z
    left = np.sum(abs(g@b)**2, axis=1)
    # Exact integral of r k k' exp(-r(k+k')) over r >= 0.
    A = k[:, None]*k/(k[:, None]+k)**2
    energy = ((g@A)*g.conj()).sum(axis=1).real
    assert np.all(left <= log(2)*energy+2e-13)
    assert_allclose(energy.mean(), .25, atol=1e-13)
    print("Dyadic multipliers, vertical Cauchy–Schwarz and energy integral passed")


def geometry():
    """Probe shell gaps from the grazing region through the negative-frequency chart."""
    total = 0
    least = np.inf
    for R, beta, W in [(32.125, 0., 1.), (65.99, 0., 2.), (117.5, .25, 2.),
                       (128.37, .375, 2.), (239., 0., .5)]:
        M = np.floor(np.sqrt(R**2+W)-beta)+beta
        assert -.02 < R-M < 1
        for L in 2**np.arange(9):
            B = np.sqrt(R*L)
            m = M-np.arange(L, 2*L)
            m = m[m >= -R/2]
            h = np.sqrt((R-m)*(R+m))
            assert np.all((h >= B/2) & (h <= 3*B))
            for q in range(1, len(m)-1):
                D = h[q:]-h[:-q]
                normalized = -np.diff(D)*B/q
                assert np.all(normalized > 1/50)
                total += normalized.size
                least = min(least, normalized.min())
    print("Curvature:", total, "adjacent gaps, smallest scaled gap", float(least))


def variance():
    """Compute the same variance by samples and by ordered Fourier differences."""
    for R, beta, L in [(32.125, 0., 16), (50.125, .25, 8), (48.99, 0., 32)]:
        B = np.sqrt(R*L)
        m = np.floor(np.sqrt(R**2+2)-beta)+beta-np.arange(L, 2*L)
        h = np.sqrt(R**2-m*m)
        # Frequencies j/B round the continuous branch with O(1) energy error.
        j = np.rint(B*h).astype(int)
        assert np.max(abs((j/B)**2+m*m-R*R)) < 4
        j -= j.min()
        n = np.rint(m-m.min()).astype(int)
        idx = np.arange(len(j))
        delta = (j[:, None]-j, n[:, None]-n)
        off = np.where(idx[:, None] != idx)
        counts = Counter(zip(delta[0][off], delta[1][off]))
        Bdiff = max(counts.values())
        c = complex_samples(len(j))
        c /= np.linalg.norm(c)
        for a in [(idx[None, :] % 4 == np.arange(4)[:, None]).astype(float),
                  np.exp(-abs(idx[None, :]-np.arange(0, L, 3)[:, None])/3)]:
            a = a/a.sum(axis=0)
            coef = a*c
            # Grid dimensions strictly exceed twice the frequency spans.
            shape = (2*j.max()+1, 2*n.max()+1)
            Y = np.zeros(shape)
            for row in coef:
                q = np.zeros(shape, complex)
                q[j, n] = row
                Y += abs(np.fft.fft2(q))**2
            coeff = coef.T@coef.conj()
            nonzero = np.zeros(shape, complex)
            np.add.at(nonzero, (delta[0][off], delta[1][off]), coeff[off])
            assert_allclose(Y.mean(), np.trace(coeff).real, atol=1e-13)
            assert_allclose(Y.var(), np.sum(abs(nonzero)**2), atol=1e-13)
            K = (a*abs(c)**2)@a.T
            assert Y.var() <= Bdiff*np.sum(K*K)+1e-13
            assert np.sum(K*K) <= K.max()+1e-13
        print("Variance at R =", R, "with", L, "modes, difference multiplicity", Bdiff)


def local_packets():
    """Check endpoint and transport errors for one mode and its opposite branch."""
    for h in [5.25, 24., 63.5, 125.25]:
        for length in [.31, 1., 3.5]:
            z = complex_samples(2)
            z /= np.linalg.norm(z)
            a, b = z
            x0 = rng.uniform(-5., 5.)
            x = x0+length*(np.arange(2**15)+.5)/2**15
            density = abs(a*np.exp(1j*h*x)+b*np.exp(-1j*h*x))**2
            # The interference integral costs at most 1/h on any interval.
            exact = length*(1+2*(a*b.conjugate()*np.exp(1j*h*(2*x0+length))).real
                            *np.sinc(h*length/pi))
            assert_allclose(length*density.mean(), exact, atol=2e-6)
            assert abs(exact-length) <= 1/h
            for t in [.002, .05, .15]:
                # 1 + 2 Re(a conj(b) exp(2ihx)) is bounded below by
                # 1 - |cos(2hx+phase)|. Allow one unfinished period.
                frac = 2*np.arccos(1-t)/pi
                assert (density < t).mean() <= frac+pi/(h*length)+1e-4
        # Compare a shifted envelope with exact evolution in Fourier variables.
        xi = np.linspace(-2/h, 2/h, 99)
        for velocity in (-2*h, 2*h):
            for t in [-2., -.23, .47, 3.]:
                full = np.exp(-1j*t*(xi+velocity/2)**2)
                transport = np.exp(-1j*t*(h*h+velocity*xi))
                assert np.max(abs(full-transport)) <= 4*abs(t)/h**2+1e-10
    print("Local endpoint losses, near-zero fractions and packet transport passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    log_laplacian()
    bands()
    geometry()
    variance()
    local_packets()
