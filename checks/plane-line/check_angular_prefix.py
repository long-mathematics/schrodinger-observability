"""Checks for angular-prefix.md. No claim about the infinite-dimensional limit."""
from fractions import Fraction as Q
from math import comb, pi

import numpy as np


def exact():
    count = 0
    for i in range(11):
        s2 = Q(1, 2**i)
        radius2 = (1-s2)/(1+s2)
        for j in range(i+1):
            b = Q(1, 2**j)
            alpha = (1-b)/(1+b)
            for k in range(-10, 11):
                v = b*k/20   # tan(theta-theta0)
                cos2 = (1-v*v)/(1+v*v)
                gap = (1-alpha**2)*(1-radius2**2)/(1-2*alpha*radius2*cos2+(alpha*radius2)**2)
                assert s2/(4*b) <= gap <= 5*s2/b
                re = (1-radius2**2)/(1-2*radius2*cos2+radius2**2)
                assert re == (1+v*v)/(s2+v*v/s2)
                omega2 = (b+v*v/b)/(1+v*v)
                assert b/2 <= omega2 <= 2*b
                assert 1/omega2 == (1+v*v)/(1+(v/b)**2)/b
                count += 1
    print(count, "exact disk depths, angular kernels and Jacobians")


def gaussians():
    # Overlap of the dilated rotated window with a general Gaussian input.
    grid = np.linspace(-28, 28, 16385)
    dx = grid[1]-grid[0]
    c = pi**(-.25)
    rng = np.random.default_rng(6304)
    count = 0
    for s in (.15, .25, .5, .87):
        for b in (s*s, s, 1.):
            for _ in range(8):
                delta = b*rng.uniform(-.5, .5)
                q, p = rng.uniform(-2, 2, 2)
                a = rng.uniform(.35, 1.7)+1j*rng.uniform(-1, 1)
                f = lambda x: c*a.real**.25*np.exp(-a*x*x/2)
                # Rotate a squeezed window by -delta through the lens formula.
                den = 1-1j*np.tan(delta)/(s*s)
                def window(x):
                    return c/np.sqrt(s*den*np.cos(delta))*np.exp(
                        -.5*(x/np.cos(delta))**2/(s*s*den)+.5j*x*x*np.tan(delta))
                orig = dx*np.sum(f(grid)*np.exp(-1j*p*grid)*window(grid-q).conj())
                r2 = (1-s*s)/(1+s*s)
                u = r2*np.exp(-2j*delta)
                alpha = (1-b)/(1+b)
                zeta = (u-alpha)/(1-alpha*u)
                anew = ((1+zeta)/(1-zeta)).conjugate()
                base = b**.25*f(grid*np.sqrt(b))*np.exp(-1j*p*grid*np.sqrt(b))
                y = grid-q/np.sqrt(b)
                transformed = dx*np.sum(base*c*anew.real**.25*np.exp(-anew.conjugate()*y*y/2))
                assert abs(abs(orig)**2-abs(transformed)**2) < 2e-11
                if abs(zeta) < .82:
                    h, prev = c*np.exp(-y*y/2), 0.
                    total = 0j
                    for n in range(196):
                        if n % 2 == 0:
                            j = n//2
                            total += (-zeta)**j*np.sqrt(comb(n, j)/4**j)*dx*np.sum(base*h)
                        prev, h = h, np.sqrt(2/(n+1))*y*h-np.sqrt(n/(n+1))*prev
                    assert abs(abs(orig)**2-np.sqrt(1-abs(zeta)**2)*abs(total)**2) < 1e-8
                    count += 1
    print("96 rotated Gaussian overlaps and", count, "Hermite series tests")


def submean():
    count = 0
    for i in range(8):
        for j in range(i+1):
            b = 2.**(-j)
            s2 = 2.**(-i)
            dep = s2/b
            u = (1-s2)/(1+s2)*np.exp(-2j*np.linspace(-b/2, b/2, 4097))
            a = (1-b)/(1+b)
            zeta = (u-a)/(1-a*u)
            rad = 1-dep/16
            assert abs(zeta).max() < rad
            for v in 2*pi*np.arange(57)/57:
                kernel = (rad**2-abs(zeta)**2)/abs(rad*np.exp(1j*v)-zeta)**2
                assert kernel.mean() < 12
                count += 1
    print(count, "arc averages of the Poisson majorant")


def transition():
    n = 8192
    v = pi*((np.arange(n)+.5)/n-.5)
    count = 0
    for k in (16, 32, 64, 128, 256):
        s = 1/(4*k)
        # Under tan(delta)=s^2 tan(v), the mixing law is uniform in v.
        w2 = s*s/(np.cos(v)**2+s**4*np.sin(v)**2)
        for phi in np.linspace(-pi/4, pi/4, 33):
            value = np.mean(np.exp(-w2*k*k/np.cos(phi)**2))
            assert value >= .5*np.exp(-.25)
            count += 1
    print(count, "stripe deficit multiplier checks")


if __name__ == "__main__":
    exact()
    gaussians()
    submean()
    transition()
