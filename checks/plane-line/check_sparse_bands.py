"""Finite tests for Separating frequency bands on sparse observation intervals.
Requires Python 3.10+ and NumPy. Run without -O. Fixed seed, no network.
These checks do not establish the analytic implications.
"""
import itertools
import math
from fractions import Fraction as F
from random import Random
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
rng = Random(27122026)


def step_filters(x, p, q):
    d = np.ones_like(p)
    rows = []
    while p @ (d*d) > q:
        w = p * d*d
        candidates = []
        for i in range(len(x)):
            c = 0.
            for j in range(i, len(x)):
                c += w[j]
                if c >= q - 1e-15:
                    candidates.append((x[j]-x[i], i, j))
                    break
        if not candidates:
            assert w.sum() <= q + 1e-13
            break
        radius, i, j = min(candidates)
        if i == j:
            g = np.zeros_like(p)
            g[i] = 1
        else:
            s = np.abs((x-(x[i]+x[j])/2)/radius)
            t = np.clip(2*(1-s), 0, 1)
            g = np.sin((math.pi/2)*t*t*(3-2*t))
            assert w[s <= 1].sum() <= 4*q + 5e-13
        rows.append(g*d)
        assert p @ (rows[-1]**2) >= q-1e-13
        d = d*np.sqrt(np.maximum(0., 1.-g*g))
    assert len(rows) <= 1+1/q
    b = np.array(rows)
    c = b.T @ b
    assert np.allclose(c.diagonal()+d*d, 1., atol=2e-14, rtol=0.)
    assert p @ (1-c.diagonal()) <= q+5e-13
    off = c.copy()
    np.fill_diagonal(off, 0)
    assert p @ (off**2) @ p <= 8*q+1e-12
    return c


def filter_budget():
    nsteps = 0
    for n in (1, 2, 7, 33, 75):
        for _ in range(16):
            centers = np.cumsum([rng.randrange(1, 25) for _ in range(n)])
            for case in ("flat", "spikes", "mixed"):
                p = np.ones(n)
                if case == "spikes":
                    p[::4] = 10**6
                if case == "mixed":
                    p = np.array([10**rng.uniform(-6., 2.) for _ in range(n)])
                p /= p.sum()
                for q in (.013, .032, .079):
                    step_filters(centers, p, q)
                    nsteps += 1
    print(nsteps, "filter budgets checked, including singleton and diffuse cases")


def shifts():
    count = 0
    # Enumerate each change of a continuous uniform shift for rational data.
    for g in [4, 7, 13]:
        for n in [3, 12, 42, 100]:
            a = list(itertools.accumulate([0]+[rng.randint(g, 3*g) for _ in range(n-1)]))
            L = max(g*g, a[-1])
            P = F(L, g)
            cuts = sorted({F(0), P, *(F(k) % P for k in a)})
            grids = []
            for left, right in zip(cuts, cuts[1:]):
                t = (left+right)/2
                grids.append(([(k-t)//P for k in a], (right-left)/P))
            for i, j in itertools.combinations(range(n), 2):
                m = a[j]-a[i]
                prob = sum(w for grid, w in grids if grid[j] != grid[i])
                assert prob == min(1, m/P)
                assert (1+P/m)*prob <= 2
                count += 1
    print(count, "pair probabilities and overlap cancellations checked in exact arithmetic")


def overlap():
    # Evaluate all box corners created by the intersections of the closed
    # rectangles of radii 3 and 6L. A maximum occurs at such a point.
    total = 0
    worst = F(0)
    for g in (4, 5, 9, 16):
        for n in (8, 29, 60):
            for dense in (True, False):
                a = [0]
                for _ in range(n-1):
                    a.append(a[-1]+(g if dense else rng.randrange(g, 4*g)))
                L = max(g*g, a[-1])
                P = F(L, g)
                boxes = [(x-y, y*y-x*x) for x in a for y in a if x != y]
                for z in {m+r for m, _ in boxes for r in [-3, 3]}:
                    points = sorted(sig for m, sig in boxes if abs(m-z) <= 3)
                    assert z != 0
                    k = 0
                    for i, sig in enumerate(points):
                        while k < len(points) and points[k]-sig <= 12*L:
                            k += 1
                        overlap_ratio = (k-i)/(1+P/abs(z))
                        worst = max(worst, overlap_ratio)
                        assert overlap_ratio <= 48
                        total += 1
    print(total, "box sweep tests, largest overlap/(1+P/|zeta|)", float(worst))


def iterations():
    count = 0
    for g in [4, 5, 9, 101]:
        for C in [1, 4, 15, 1000]:
            for p in range(1, 41):
                h = F(C*g**p)
                reductions = 1
                while h > g*g:
                    h /= g
                    reductions += 1
                assert reductions <= 1+p+math.ceil(math.log(1+C, 4))
                count += 1
    print(count, "iteration depth bounds verified")


def deletions():
    def cost(S, masses, g, B):
        best = 0
        for r in range(len(S)+1):
            for choice in itertools.combinations(S, r):
                if all(choice[i+B]-choice[i] >= g for i in range(r-B)):
                    best = max(best, sum(masses[j] for j in choice))
        return sum(masses[j] for j in S)-best

    count = 0
    for n in range(2, 12):
        for _ in range(35):
            m = [rng.randint(0, 100) for _ in range(n)]
            groups = [rng.randrange(3) for _ in range(n)]
            g = rng.randrange(2, n+2)
            for B in (1, 2, 3):
                total = cost(list(range(n)), m, g, B)
                subtotals = [cost([i for i in range(n) if groups[i] == j], m, g, B)
                             for j in range(3)]
                assert sum(subtotals) <= total
                count += 1
    print(count, "crowding inequalities by exact subset enumeration")


def talbot():
    # Exact Fourier integral in the periodic limit, evaluated in doubles.
    # Average |sum exp(i*j*x-i*j^2*t)|^2/N over a fixed half-period
    # detector and over a time interval [0,c] in scaled time.
    def observed(n, c):
        ii, jj = np.triu_indices(n, 1)
        i, j = ii + 1, jj + 1
        m = j-i
        coeff = -np.sin(np.pi*m/2)/(np.pi*m)
        return .5+(2/n)*np.sum(coeff*np.sinc((j*j-i*i)*c/np.pi))

    print("tones    c=N^-3           c=1              c=2pi")
    for n in (4, 8, 16, 32, 64, 128, 256, 512, 1024):
        a, b, d = [observed(n, c) for c in (n**-3, 1., 2*math.pi)]
        print(f"{n:5d}    {a:.10f}     {b:.10f}     {d:.10f}")
        assert 0 <= a <= 2/n and 0 <= b <= 1 and abs(d-.5) < 1e-12


def gaussian_sums():
    mx = 0
    for t in np.geomspace(.125, 4, 100):
        a = (t/np.exp2(np.arange(-40, 41, dtype=float)))**2
        delta = np.exp(-a)-np.exp(-4*a)
        assert abs(delta.sum()-1) < 1e-13
        assert delta@delta <= 1+1e-13
        mx = max(mx, delta@delta)
    print("100 shell telescopes, largest squared sum", mx)


def anchors():
    count = 0
    pairs = 0
    for P in (9, 16, 33):
        for B in (1, 2, 4):
            for trial in range(18):
                # Dense background, heavy sparse groups, ties and tiny residuals.
                n = 12*P+1
                m = [rng.choice((0, 0, 1, 4, 50, 100)) for _ in range(n)]
                for center in (P, 4*P+1, 7*P-2, 11*P):
                    for j in range(center, min(n, center+rng.randrange(1, B+2))):
                        m[j] += 10**7
                if trial == 0:
                    m = [1]*n
                if trial == 1:
                    m = [10 if i % (P+1) == 0 else 0 for i in range(n)]
                inds = [j for j in range(n) if m[j]]
                eligible = []
                tops = {}
                for j in inds:
                    window = [k for k in inds if abs(k-j) <= P]
                    top = sorted(window, key=lambda k:(-m[k], k))[:B]
                    if 100*sum(m[k] for k in window if k not in top) <= m[j]:
                        assert j in top
                        eligible.append(j)
                        tops[j] = top
                assert all(eligible[i+B]-eligible[i] > P for i in range(len(eligible)-B))
                chosen = []
                for j in sorted(eligible, key=lambda j:(-m[j], j)):
                    if all(abs(j-k)>3*P for k in chosen):
                        chosen.append(j)
                assert sum(m[j] for j in eligible) <= 7*B*sum(m[j] for j in chosen)
                K = sorted(k for j in chosen for k in tops[j])
                assert all(K[i+B]-K[i]>P for i in range(len(K)-B))
                bad = dict.fromkeys(chosen, 0)
                for s in range(P):
                    # Half-integral representatives of the continuous shift pieces.
                    def block(i):
                        return (2*i-2*s-1)//(2*P)
                    assert len({block(j) for j in chosen}) == len(chosen)
                    for j in chosen:
                        inside = [i for i in inds if block(i) == block(j)]
                        miss = sum(m[i] for i in inside if i not in tops[j])
                        assert 100*miss <= m[j]
                        dist = min((2*j-2*s-1) % (2*P), (2*s+1-2*j) % (2*P))
                        bad[j] += dist <= 4
                        if dist > 4:
                            assert all(block(i) == block(j) for i in range(j-2, j+3))
                        pairs += 1
                assert all(v == 4 for v in bad.values())
                count += 1
    print(count, "anchor lists and", pairs, "anchor/shift tests verified")


def one_sparse_factor():
    count = 0
    worst = F(0)
    # Only the second factor is sparse, first factor is a completely full grid.
    for P in (8, 13, 23, 32):
        L = P*P
        for B in (1, 2, 4):
            K = [k for k in range(L+1) if k % P < B]
            for z in range(4, L+4, max(1, L//60)):
                for sign in (+1, -1):
                    zz = sign*z
                    points = sorted(k*k-j*j for k in K for j in range(k+zz-3, k+zz+4)
                                    if 0 <= j <= L and abs(j-k) > 6)
                    hi = 0
                    for lo, x in enumerate(points):
                        while hi < len(points) and points[hi]-x <= 12*L:
                            hi += 1
                        ratio = (hi-lo)/(B*(1+F(P,z)))
                        assert ratio <= 160
                        worst = max(worst, ratio)
                        count += 1
    print(count, "one-sided overlap tests, maximum ratio to B*(1+P/|zeta|)", float(worst))



if __name__ == "__main__":
    filter_budget()
    shifts()
    overlap()
    iterations()
    deletions()
    anchors()
    one_sparse_factor()
    gaussian_sums()
    talbot()

