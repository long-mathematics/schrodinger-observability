"""Consistency tests for Uniform observation of Fourier sums in convex position.

Python 3 and NumPy. The illustrative cap masses q are intentionally larger
than the theorem's tiny q(eta). These tests do not certify a lower bound.
"""
from math import pi
import numpy as np
from numpy.testing import assert_allclose as close


def cross(a, b):
    return a[..., 0]*b[..., 1] - a[..., 1]*b[..., 0]


def twice_area(points):
    return cross(points, np.roll(points, -1, axis=0)).sum()


def circle():
    # Distinct Gaussian primes above six split primes give 256 vertices.
    points = {1, -1, 1j, -1j}
    for prime in (2+1j, 3+2j, 4+1j, 5+2j, 6+1j, 5+4j):
        points = {z*w for z in points for w in (prime, prime.conjugate())}
    z = np.array(sorted(points, key=np.angle))
    assert len(z) == 256 and np.ptp(z.real**2+z.imag**2) == 0
    return np.column_stack((z.real, z.imag)).astype(np.int64)


def clipped_area(vertices, height, s):
    # Direct polygon clipping, with fractional edge endpoints.
    keep = []
    for i, v in enumerate(vertices):
        j = (i+1) % len(vertices)
        if height[i] <= s:
            keep.append(v)
        if min(height[i], height[j]) < s < max(height[i], height[j]):
            t = (s-height[i])/(height[j]-height[i])
            keep.append(v+t*(vertices[j]-v))
    return twice_area(np.array(keep))


def select(vertices, mu, q):
    # For each starting vertex the first block reaching q has least area.
    n = len(vertices)
    points = np.tile(vertices, (2, 1))
    area_prefix = np.r_[0, np.cumsum(cross(points[:-1], points[1:]))]
    mass_prefix = np.r_[0, np.cumsum(np.tile(mu, 2))]
    starts = np.arange(n)
    ends = np.searchsorted(mass_prefix, mass_prefix[starts]+q)-1
    areas = area_prefix[ends]-area_prefix[starts]+cross(points[ends], points[starts])
    i = int(areas.argmin())
    j = ends[i]
    assert 4 <= j-i+1 < n and areas[i] > 0
    # The vertices in this block lie to the right of its oriented chord.
    side = cross(points[j]-points[i], vertices-points[i])
    assert side.min() < 0 < side.max()
    height = 1.-side/side.min()
    assert height.min() == 0 and np.all(height[(np.arange(i, j+1) % n)] <= 1)
    assert (height <= 1).sum() == j-i+1
    order = height.argsort()
    s = np.maximum(height[order], 1.)
    assert np.all(mu[order].cumsum() <= q*(1+1.25*s**2)+1e-12)
    # Check area growth at several apertures including the full polygon.
    for aperture in (1., 1.01, 1.5, 2., 4., 9., height.max()):
        area = clipped_area(vertices, height, aperture)
        if aperture == 1:
            close(area, areas[i], rtol=1e-11, atol=1e-9)
        assert area <= aperture**2*areas[i]*(1+1e-11)
    g = np.exp(-height)
    assert mu@g**2 >= np.exp(-2)*q-1e-12 and mu@g <= 64*q
    return height, g


def check_polygon(name, vertices, q, rng, repeated):
    n = len(vertices)
    edges = np.roll(vertices, -1, axis=0)-vertices
    assert (cross(edges, np.roll(edges, -1, axis=0)) > 0).all()
    p = rng.uniform(.86, 1.14, n)
    p[::19] = 0
    p /= p.sum()
    assert p.max() <= q/4 and 0 < q < 1/16
    residual = np.ones(n)
    multipliers, heights = [], []
    while (p@residual**2) >= .5:
        mu = p*residual**2
        height, g = select(vertices, mu, q)
        heights.append(height)
        multipliers.append(residual*g)
        residual *= 1-g
        loss = mu.sum()-p@residual**2
        assert np.exp(-2)*q-1e-12 <= loss <= 128*q
    M = len(multipliers)
    assert 1/(256*q) <= M <= np.exp(2)/q
    a = np.array(multipliers)
    close(a.sum(axis=0), 1-residual, atol=1e-13)
    # Recover a nontrivial product by signed affine expansion.
    j = min(M-1, 8)
    expansion = np.zeros(n)
    for mask in range(1 << j):
        L = heights[j].copy()
        for i in range(j):
            if mask & (1 << i):
                L += heights[i]
        assert L.min() >= 0
        expansion += (-1)**mask.bit_count()*np.exp(-L)
    close(expansion, a[j], atol=1e-12)
    K = (a*p)@a.T
    assert K.max() <= 64*q and K.sum() <= 1+1e-12
    assert np.trace(K) >= np.exp(-2)/256
    # Group Fourier coefficients of Y by their actual signed differences.
    i, j = np.where(~np.eye(n, dtype=bool))
    _, ix, count = np.unique(vertices[i]-vertices[j], axis=0,
                             return_inverse=True, return_counts=True)
    ix = ix.ravel()
    assert count.max() == (2 if repeated else 1)
    gram = a.T@a
    bound = 2*(K*K).sum()
    close(bound, 2*np.sum(np.outer(p, p)*gram**2), atol=1e-13)
    assert bound <= 128*q
    for phase in (np.ones(n), np.exp(2j*pi*rng.random(n))):
        c = np.sqrt(p)*phase
        coeff = c[i]*c[j].conj()*gram[i, j]
        grouped = np.bincount(ix, coeff.real)+1j*np.bincount(ix, coeff.imag)
        variance = np.vdot(grouped, grouped).real
        assert variance <= 2*np.vdot(coeff, coeff).real+1e-12
        assert variance <= bound+1e-12
    print(name, "q", q, "caps", M, "repeated nonzero differences", (count == 2).sum())


def transfer():
    # The physical wave starts from exp(-pi*x^2). Compare its evolved
    # Bloch sums directly with sheared Fourier series, including the phase.
    x = (np.arange(23)+.31)/23
    indices = np.arange(-90, 91)
    beta = (np.arange(64)+.17)/64
    n = indices[None, :]
    b = beta[:, None]
    for length in (.8, 1.9, 3.1):
        period = length**2/(2*pi)
        xi = (n+b)/length
        coeff = np.exp(-pi*xi**2)/np.sqrt(length)
        close(np.sum(abs(coeff)**2)/len(beta), 1/np.sqrt(2), atol=1e-12, rtol=0)
        for t in (0., .13, .47, .99):
            z = 1+4j*pi*period*t
            y = length*(x[None, :]+indices[:, None])
            physical = np.exp(-pi*y**2/z)/np.sqrt(z)
            direct = np.sqrt(length)*np.exp(-2j*pi*b*n)@physical
            shear = (x[None, :]-2*b*t) % 1
            series = np.sum((coeff*np.exp(-2j*pi*n**2*t))[:, :, None]
                            *np.exp(2j*pi*indices[None, :, None]*shear[:, None, :]), axis=1)
            predicted = np.exp(2j*pi*(b*x[None, :]-b**2*t))*series
            close(direct, predicted, atol=2e-12, rtol=0)
    print("12 Gaussian Bloch transfer comparisons and three norm checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    rng = np.random.default_rng(8473)
    x = np.arange(-128, 128)
    graph = np.column_stack((x, x*x))
    disk = circle()
    check_polygon("parabola", graph, 1/48, rng, False)
    check_polygon("circle", disk, 1/36, rng, True)
    check_polygon("sheared ellipse", disk@np.array([[1, 0], [17, 1]]), 1/19, rng, True)
    transfer()
