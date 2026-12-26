"""Checks for diffuse.tex. These finite computations do not prove observability."""
from math import pi
import numpy as np
from numpy.testing import assert_allclose as close

rng = np.random.default_rng(527926)


def partition():
    # A finite version with nearly minimal disks on a line. This exercises
    # residual weights, overlapping cutoffs and the upper triangle Gram proof.
    x = np.sort(rng.normal(size=900))
    mu = rng.uniform(size=x.size)
    mu /= mu.sum()
    for q in (0.16, 0.06, 0.02, 0.01):
        rem = np.ones_like(mu)
        pieces, disks = [], []
        while (rem**2 @ mu) > q:
            cum = np.r_[0, np.cumsum(mu * rem**2)]
            hi = np.searchsorted(cum, cum[:-1] + q)
            lo = np.flatnonzero(hi <= len(x))
            hi = hi[lo] - 1
            cut = np.argmin(x[hi]-x[lo])
            l, r = x[lo[cut]], x[hi[cut]]
            d = np.abs((2*x-r-l)/(r-l))
            s = np.clip(2-d, 0, 1)
            disks.append(((d <= 2)*rem**2) @ mu)
            pieces.append(rem*s)
            rem = rem*np.sqrt(1-s*s)
        pieces.append(rem)
        disks.append(rem**2 @ mu)
        a = np.array(pieces)
        close((a*a).sum(axis=0), 1, atol=2e-14)
        assert len(a) <= 1+1/q
        gram = (a*mu) @ a.T
        k = a.T @ a
        close(mu @ (k*k) @ mu, (gram**2).sum(), atol=2e-14)
        assert np.max(disks) <= 4*q+2e-13
        for i, d in enumerate(disks):
            assert gram[i, i:] @ gram[i, i:] <= gram[i, i]*d+2e-13


def light():
    # Fourier-series projection in angle, then restoration of each cap.
    n, r = 16384, 32
    angle = 2*pi*np.arange(n)/n
    orders = np.rint(np.fft.fftfreq(n)*n).astype(int)
    a = np.angle(np.exp(1j*r*angle))
    for wave in (np.exp(.5j*r*a*a), np.exp(1j*r*r*np.cos(2*angle))):
        h = np.zeros_like(wave)
        kept, whole = 0., 0.
        for center in np.arange(10*r)*2*pi/(10*r):
            y = np.angle(np.exp(1j*(angle-center)))*(10*r)/(2*pi)
            ix = np.flatnonzero(np.abs(y) < 1)
            b = np.zeros(n)
            b[ix] = np.cos(.5*pi*y[ix])
            c = np.fft.fft(wave*b)/n
            mass = np.bincount((orders+n//2)//r, weights=abs(c)**2)
            selected = mass <= 4*mass.sum()/r
            kept += mass[selected].sum()
            whole += mass.sum()
            h += b*np.fft.ifft(n*c*selected[(orders+n//2)//r])
        close(whole, 1., atol=2e-12)
        close(np.vdot(h, wave)/n, kept, atol=2e-12)
        assert np.mean(abs(h)**2) <= kept+2e-12
        print("Finite light fraction at R=32, H=4", round(kept, 6))


def geometry():
    for r in (32, 1024, 65536):
        th = rng.uniform(-pi, pi, 3000)
        gap = np.exp(rng.uniform(-np.log(r), np.log(.75), len(th)))
        gap *= rng.choice([-1, 1], len(th))
        s = r+rng.uniform(-1, 1, len(th))
        # In the frame e(th), x has longitudinal component b and x cross e = a.
        a = r*np.cos(2*th)+rng.uniform(-1, 1, len(th))
        b = r*rng.uniform(-2, 2, len(th))
        star = (-2*r*np.sin(2*th)-b)/(2*s)
        t = (r*np.cos(2*(th+gap))-a*np.cos(gap)-b*np.sin(gap))/(2*s*np.sin(gap))
        assert np.all(abs(t-star) <= 6*(abs(gap)+1/(r*abs(gap))))
        close(a*np.cos(gap)+(b+2*t*s)*np.sin(gap),
              r*np.cos(2*(th+gap)), atol=5e-10)
        close(abs(np.sin(gap)), 2*abs(np.sin(gap/2))*np.cos(gap/2))
        # Endpoint reconstruction includes the near-antipodal regime.
        p = np.sqrt(r*r+rng.uniform(-3, 3, len(th))) * np.exp(1j*th)
        y = np.sqrt(r*r+rng.uniform(-3, 3, len(th))) * np.exp(1j*(th+pi-gap))
        z = p-y
        d = abs(z)
        endpoint = p*np.conj(z)/d
        assert np.max(abs(endpoint.real-d/2)*d) < 3.01
        assert np.max(abs(endpoint.imag**2-r*r+d*d/4)) < 7


def cantors():
    for n in range(2, 9):
        a = np.array([0])
        for _ in range(n):
            a = np.r_[4*a, 4*a+3]
        r = 4**n
        assert len(a)**2 == r
        for j in range(n+1):
            _, counts = np.unique(a//4**j, return_counts=True)
            assert np.all(counts**2 == 4**j)
        assert np.min(np.diff(np.sort(a))) == 3


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    partition()
    light()
    geometry()
    cantors()
    print("Gram partition, angular test, ray geometry and product counts passed.")
