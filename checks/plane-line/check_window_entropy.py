"""Finite checks for window-entropy.md and window-sharpness.md."""
from fractions import Fraction as Q
from math import comb, pi

import numpy as np


def widths():
    nc = 0
    for den in range(2, 13):
        for j in range(2, den+1):
            for k in range(1, j):
                s, r = Q(k, den), Q(j, den)
                alpha = (1-r*r)/(1+r*r)*(1+s*s)/(1-s*s)
                b = s*(1+r*r)/(r*(1+s*s))
                lam = (1-alpha)/(1+alpha)
                assert 0 < b <= 1 and 0 < lam <= r*r
                assert lam == (r*r-s*s)/(1-r*r*s*s)
                for n in range(13):
                    def coeff2(v):
                        return 2*v/(1+v*v)*comb(2*n, n)*Q(1, 4**n)*(
                            (1-v*v)/(1+v*v))**(2*n)
                    assert coeff2(s)*alpha**(2*n) == b*coeff2(r)
                    nc += 1
                for p in range(-10, 11):
                    t2 = (p*lam/10)**2
                    assert r*r <= (r*r+t2/(r*r))/(1+t2) <= 2*r*r
                    folded = (1-alpha**2)/((1+alpha)**2-4*alpha/(1+t2))
                    assert folded == (1+t2)/(lam+t2/lam)
    print(nc, "exact Hermite coefficient comparisons, with Poisson folding checks")


def hermite(x, d):
    v = [pi**(-.25)*np.exp(-x*x/2)]
    for n in range(d):
        z = np.sqrt(2/(n+1))*x*v[-1]
        if n:
            z -= np.sqrt(n/(n+1))*v[-2]
        v.append(z)
    return np.stack(v)


def entropy(p, q, dx):
    # The small positive floor avoids roundoff errors in Gaussian tails.
    a, b = np.maximum(p, 1e-26), np.maximum(q, 1e-26)
    return dx*(a*np.log(a/b)-a+b).sum(axis=1).mean()


def examples():
    rng = np.random.default_rng(55421)
    n, nt = 1024, 128
    dx = 24/n
    x = (np.arange(n)-n//2)*dx
    t = 2*pi*np.arange(nt)[:, None]/nt
    h = hermite(x, 12)
    circ = lambda a: np.fft.fft(np.fft.ifftshift(a, axes=-1), axis=-1)
    def integrate(b):
        return dx*np.fft.fftshift(np.fft.ifft(b, axis=-1).real, axes=-1)

    gauss = lambda s: np.exp(-(x/s)**2)/(s*pi**.5)
    area = gauss(1)
    counts = 0
    for trial in range(10):
        a = rng.normal(size=len(h))+1j*rng.normal(size=len(h))
        if trial == 0:
            a[1:] = 0.
        a /= np.linalg.norm(a)
        rho = abs((np.exp(-1j*t*np.arange(len(a)))*a)@h)**2
        assert np.max(abs(dx*rho.sum(axis=1)-1)) < 1e-12
        rf = circ(rho)
        def window(b):
            return integrate(rf*circ(b).conj())

        m = window(area)
        for s in (.35, .5, .75):
            ms = window(gauss(s))
            assert entropy(m, ms, dx) <= np.log((1+s*s)/(2*s))+1e-8
            r = .85
            alpha = np.sqrt((1-r*r)/(1+r*r)*(1+s*s)/(1-s*s))
            # Last value alpha is moderate. Use a separate fine angular grid.
            delta = 2*pi*np.arange(1024)/1024
            weights = (1-alpha*alpha)/(1+alpha*alpha-2*alpha*np.cos(delta))
            omega = np.hypot(r*np.cos(delta), np.sin(delta)/r)
            ker = (weights[:, None]*gauss(omega[:, None])).mean(axis=0)
            assert entropy(window(ker), ms, dx) <= np.log(r*(1+s*s)/(s*(1+r*r)))+1e-8
            counts += 2
        for b in (area*(x > .5), 1.*(abs(x+.45) < .25), hermite(x, 2)[2]**2):
            b /= dx*b.sum()
            assert entropy(m, window(b), dx) <= -2*np.log(dx*np.sqrt(area*b).sum())+1e-8
            counts += 1
        num = window(area*x)
        lhs = dx*((num**2/np.maximum(m, 1e-14)).sum(axis=1)).mean()
        assert lhs <= .25+1e-9
        if trial == 0:
            assert abs(lhs-.25) < 1e-9
        for freq in (1, 3, 5):
            w = np.exp(2*np.sin(freq*x+t)+np.cos(2*x+3*t))
            q = integrate(circ(w).conj()*rf)
            assert q.min() > .04
            inv = dx*np.sum(area*np.exp(-np.log(q).mean(axis=0)))
            outer = dx*(m*np.log(w)).sum(axis=1).mean()
            assert inv*np.exp(outer) <= 1+1e-8
    print(counts, "window entropy trials, 30 outer factor and 10 conditional mean checks")


def periods():
    count = 0
    x = np.arange(1009)/1009
    for n in (3, 6, 11):
        for q in range(1, n+1):
            for off in (0, .3, .7):
                h = n/np.hypot(q, off)
                if h < 1/np.sqrt(2):
                    continue
                dist = abs((x*q+.5) % 1-.5)
                for a in (.1, .4, 1.):
                    b = a/n
                    t = 1+2*pi*h*h*q*q*b*b
                    coeff = 2*pi*h*h/t
                    assert coeff >= 2*pi*h*h/(1+2*pi*a*a)-1e-12
                    raw = sum(np.exp(-2*pi*h*h*(dist-j)**2) for j in range(-10, 11))
                    circ = np.fft.fftfreq(len(x))*len(x)
                    g = np.exp(-(pi*b*circ)**2)
                    smooth = np.fft.ifft(np.fft.fft(raw)*g).real
                    broadened = sum(np.exp(-coeff*(dist-j)**2)
                                    for j in range(-10, 11))/np.sqrt(t)
                    assert np.max(abs(smooth-broadened)) < 1e-11
                    assert np.max(broadened*np.exp(coeff*dist**2)) < 4
                    count += 1
    print(count, "periodic Gaussian broadening checks")


if __name__ == "__main__":
    widths()
    examples()
    periods()
