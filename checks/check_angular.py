"""Finite checks for Angular momentum windows for observation on the plane.

Run with Python 3.10+, NumPy and SciPy, without -O. These are algebraic
and numerical consistency tests, not proofs of any uniform lower bound.
"""
from math import pi
import numpy as np
from numpy.testing import assert_allclose as close
from scipy.special import gammaln, roots_legendre

rng = np.random.default_rng(822911)


def quad(n, lo, hi):
    x, w = roots_legendre(n)
    return (lo+hi)/2+(hi-lo)*x/2, (hi-lo)*w/2


def cross(a, b):
    return a[..., 0]*b[..., 1]-a[..., 1]*b[..., 0]


def gaussian_frame():
    """Integrate symbols over z, including the fourth moment and a mixed product."""
    for tau in (1., 3.5, 64.):
        q, w = quad(90, -8/np.sqrt(2*tau), 8/np.sqrt(2*tau))
        z = np.stack(np.meshgrid(q, q), axis=-1)
        dz = np.outer(w, w)
        def symbol(x):
            return np.sqrt(2*tau/pi)*np.exp(-tau*np.sum((x-z)**2, axis=-1))
        weight = dz*symbol(0.)**2
        r2 = np.sum(z*z, axis=-1)
        close([np.sum(weight*r2**j) for j in range(3)],
              [1., 1/(2*tau), 1/(2*tau**2)], rtol=2e-12)
        x = np.array([.13, -.46])/np.sqrt(tau)
        close(np.sum(dz*symbol(x)*symbol(-x)), np.exp(-2*tau*(x@x)), rtol=2e-12)
    print("Gaussian frame, second and fourth moments and mixed products passed")


def angular_identity():
    """Compute H J by rotating a finite sum of waves before Gaussian filtering."""
    for _ in range(150):
        R = rng.uniform(3, 80)
        s = R*rng.uniform(.5, 2.)
        angle = rng.uniform(-pi, pi)
        e = np.array([np.cos(angle), np.sin(angle)])
        perp = np.array([-e[1], e[0]])
        z = s*e
        x = rng.normal(size=2)*rng.uniform(.1, 8.)
        a, b = cross(x, e), x@e
        M, tau = rng.uniform(-3*R, 3*R), rng.uniform(1., 5.)
        xi = z+rng.normal(size=(12, 2))/np.sqrt(tau)
        c = rng.normal(size=12)+1j*rng.normal(size=12)
        def filtered(theta):
            co, si = np.cos(theta), np.sin(theta)
            y = xi@np.array([[co, si], [-si, co]])
            return (np.sqrt(2*tau/pi)*c *
                    np.exp(1j*(y@x)-tau*np.sum((y-z)**2, axis=1)))
        amp = filtered(0.)
        G = amp.sum()
        # i times angular differentiation of exp(i x . Rot(theta) xi) gives J.
        h = .001/(s*(1+np.linalg.norm(x)+np.sqrt(tau)))
        HJ = 1j*np.sum(8*(filtered(h)-filtered(-h))
                       -filtered(2*h)+filtered(-2*h))/(12*h)
        comm = -2j*tau*(cross(z, xi)@amp)
        close(HJ-cross(x, xi)@amp, comm, rtol=3e-8, atol=3e-6)
        p = xi-z
        rhs = (HJ-M*G-comm-a/(2*s)*((np.sum(xi*xi, axis=1)-R*R)@amp)
               -b*((p@perp)@amp)+a/(2*s)*(np.sum(p*p, axis=1)@amp)
               -a*(s-R)**2/(2*s)*G)
        close(rhs, (R*a-M)*G, rtol=3e-8, atol=3e-6)
    print("150 rotation commutators and angular cancellation identities passed")


def tangency():
    """Integrate a tangent subregion exactly and sample all three overlap cases."""
    for R in (8., 64., 512., 4096.):
        # y=(R,0), M=R^2, t=0, K=1. The cap |v-R| <= 1 lies in E_1.
        width = np.arccos(1-1/R)
        q, w = quad(32, 0., width)
        # Radial integral of s ds from R-1 to R+1 is 2R.
        close(4*R*(w@np.sin(q)), 4., atol=2e-12)
        assert 4*R*width >= 5.6*np.sqrt(R)
    n = 32768
    phi = -pi+(np.arange(n)+.5)*2*pi/n
    counts = np.zeros(3, dtype=int)
    largest = 0.
    for R, K in ((16., 1.), (96., 3.), (512., 2.)):
        lengths, ds = quad(8, R-K, R+K)
        for r in (0., R, 10*R, 7*R**2, 3*R**3):
            u, v = r*np.cos(phi), r*np.sin(phi)
            jac = np.minimum(1., abs(u)/R)
            for target in (-r, .27*r, r, r+.25*K):
                v0 = np.clip(target, -r, r)
                theta0 = np.arcsin(v0/r) if r else 0.
                # arcsin(sin(phi)) folds the two monotone semicircles together.
                dist = abs(np.arcsin(np.sin(phi))-theta0)
                assert np.all(abs(v-v0)+1e-12*max(1., r) >= .5*abs(u)*dist)
                for t in (0., -.37, 5.):
                    parts = np.argmax(np.stack([np.full(n, 1+abs(t)), abs(u)/R,
                                                 np.full(n, r/R**2)]), axis=0)
                    area = 0.
                    for s, step in zip(lengths, ds):
                        b = u-2*t*s
                        W = R+abs(b)+np.hypot(b, v)/R
                        hit = R*abs(v-target) <= K*W
                        i, j, k = [hit & (parts == p) for p in range(3)]
                        counts += [i.sum(), j.sum(), k.sum()]
                        assert np.all(abs(v[i]-target) <= 7*K*(1+abs(t)))
                        assert np.all(dist[j] <= 14*K/R)
                        assert np.all(abs(u[k]) <= r/R)
                        area += s*step*(2*pi/n)*jac[hit].sum()
                    largest = max(largest, area/(K*K*(1+abs(t))))
    assert np.all(counts > 0) and largest < 200
    print("Tangency and three overlap cases passed, largest sampled area ratio",
          round(largest, 5))


def vortex():
    """Check the signed phase and integrate the cross term on disjoint rings."""
    alpha = .37
    # Direct complex evolution on moderate indices, independently of gamma laws.
    m, k, s = 13, 3, 1.25
    r, dr = quad(220, 0., 36.)
    angle = rng.uniform(-pi, pi, len(r))
    def wave(order, sign):
        z = 1+2j*s
        return (r**order*z**(-order-1)*np.exp(-r*r/(2*z)+1j*sign*order*angle)
                *np.exp(-.5*gammaln(order+1))/np.sqrt(pi))
    a, b = wave(m, 1), wave(m+k, -1)
    phase = (2*m+k)*angle+k*np.arctan(2*s)
    close(a*b.conj(), abs(a*b)*np.exp(1j*phase), atol=2e-15)
    close(2*pi*((dr*r)@abs(a*b)),
          np.exp(gammaln(m+k/2+1)-.5*(gammaln(m+1)+gammaln(m+k+1))), atol=2e-12)
    # Integrate the angular indicator over one period of the mask phase.
    arc, dw = quad(32, pi*(1-alpha), pi*(1+alpha))
    coeff = (dw@np.exp(1j*arc))/(2*pi)
    close(coeff, -np.sin(pi*alpha)/pi, atol=1e-14)
    times, dt = quad(32, 1., 2.)
    errors = []
    previous = 0.
    for k in (2, 10, 50):
        m = k**4
        lo, hi = np.sqrt(m)/2, 2*np.sqrt(17*m)
        assert lo > previous
        previous = hi
        shape = m+k/2+1
        norm = .5*(gammaln(m+1)+gammaln(m+k+1))
        total = 0j
        for s, step in zip(times, dt):
            # Integrate in q = r^2/(1+4s^2) on the ring, truncating distant tails.
            scale = 1+4*s*s
            q, dq = quad(240, max(lo**2/scale, shape-12*np.sqrt(shape)),
                         min(hi**2/scale, shape+12*np.sqrt(shape)))
            density = np.exp((shape-1)*np.log(q)-q-norm)
            offset = np.arccos(np.minimum(1., np.sqrt(m/(q*scale))))
            total += step*coeff*((dq*density)@np.exp(1j*k*(np.arctan(2*s)-offset)))
        errors.append(abs(total-coeff))
    assert errors[0] > errors[1] > errors[2] and errors[2] < 1e-4
    print("Vortex phase and overlap passed, ring cross-term errors",
          [float(f"{v:.4g}") for v in errors])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    gaussian_frame()
    angular_identity()
    tangency()
    vortex()
