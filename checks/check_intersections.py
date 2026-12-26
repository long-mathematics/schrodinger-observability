"""Finite regression checks for intersections.tex. No limiting inference."""
from itertools import product
import numpy as np
from numpy.testing import assert_allclose

rng = np.random.default_rng(141415)


def shifted_tree():
    # Check every shift, including a join across the top-level boundary.
    P = 64
    k = np.arange(-11, 12)
    mass = rng.random(len(k))**4
    mass[::4] = 0
    z = rng.normal(size=len(k)) + 1j*rng.normal(size=len(k))
    sizes = [1, 2, 4, 8, 16, 32, P]
    counts = np.zeros((len(sizes), len(k), len(k)), dtype=int)
    for shift in range(P):
        common = np.zeros((len(k), len(k)), dtype=int)
        nodes = []
        for j, d in enumerate(sizes):
            idx = (k-shift)//d
            same = idx[:, None] == idx[None, :]
            counts[j] += ~same
            common[(common == 0) & same] = d
            nodes.append([np.flatnonzero(idx == i) for i in np.unique(idx)])
        if len(nodes[-1]) > 1:
            nodes.append([np.arange(len(k))])
        common[common == 0] = 2*P
        for t in (0.08, 0.7, 3, 10):
            F = lambda s: min(1, max(0, 2-s/t))
            lhs, rhs = 0., 0j
            parent = np.zeros(len(k))
            for j in reversed(range(len(nodes))):
                for I in nodes[j]:
                    h = F(mass[I].sum())
                    assert h >= parent[I[0]]-1.e-14
                    lhs += (h-parent[I[0]])*abs(z[I].sum())**2
                    parent[I] = h
                    pair = z[I, None] * z[I].conj()[None, :]
                    rhs += h*pair[common[np.ix_(I, I)] == 2**j].sum()
            correction = (1-parent) @ abs(z)**2
            assert_allclose(lhs+correction, rhs+correction, atol=1e-11)
    gap = abs(k[:, None]-k[None, :])
    for d, count in zip(sizes, counts):
        assert_allclose(count/P, np.minimum(1, gap/d))
    print('All shifts passed tree positivity, expansion and separation tests')


def weighted():
    # Mixed increments and both sides of the density partition.
    for _ in range(100):
        d = 10**rng.uniform(-8, 4, 127)
        a = d + 10**rng.uniform(-6, 5, 127)
        r = d/a
        q = 10**rng.uniform(-4, 0)
        for arr in (r, r[::-1]):
            for i in range(len(arr)-1):
                tail = arr[i+1:]
                assert tail @ (1+(arr[i]+tail.cumsum())/q)**(-6) <= q/5+1e-13
        lam = 2.**np.arange(-60, 60)
        nu = np.minimum(d[:, None]/lam, lam/d[:, None])
        assert np.max((nu**2).sum(axis=1)) <= 3
        assert np.max((nu**2 @ lam)/d) <= 4
    print('Adaptive mixed sums and two-sided density weights passed')


def four_corner():
    for n in range(1, 7):
        words = sum((np.array(b)*4**j for j, b in
                     enumerate(zip(*product((0, 3), repeat=n)))), start=0)
        R = 256*4**n
        slope = np.sort(words/4**n/8)
        assert np.diff(R*slope/np.sqrt(1+slope**2)).min() > 90
        gap = (words[:, None]-words[None, :])//3
        for ell in range(1, 5):
            residues = {sum(x*4**i for i, x in enumerate(b)) % 4**ell
                        for b in product((-1, 0, 1), repeat=ell)}
            assert len(residues) == 3**ell
            assert set((gap % 4**ell).ravel()) <= residues
        # A pair contributes a tent of height one interval length.
        for t in (.51, .73, 1.):
            pos = ((words[:, None]+t*words)/(1+t)).ravel()
            ends = np.r_[pos, pos+1]
            order = ends.argsort()
            z = np.cumsum(np.r_[np.ones(len(pos)), -np.ones(len(pos))][order])[:-1]
            dx = np.diff(ends[order])/4**n
            assert_allclose(dx @ z, 1)
            assert (dx @ z**2)**2 <= dx @ z**3 + 1.e-9
    print('Cantor residues, frequency gaps and projection normalizations passed')


if __name__ == '__main__':
    assert __debug__
    shifted_tree()
    weighted()
    four_corner()
