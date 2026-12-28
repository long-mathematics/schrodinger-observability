"""Matrix, pivot and phase checks for theta-reduction.md and theta-rank.md."""
from fractions import Fraction as Q
from itertools import product
from random import Random

import numpy as np

from check_theta_line import Z


rng = Random(8675309)


def tr(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in tr(b)] for row in a]


def window(a, idx):
    return [[a[i][j] for j in idx] for i in idx]


def invdet(a):
    """Exact inversion and determinant of a rational positive Gram matrix."""
    n = len(a)
    b = [list(row)+[Q(i == j) for j in range(n)] for i, row in enumerate(a)]
    det = Q(1)
    for i in range(n):
        x = b[i][i]
        assert x > 0
        det *= x
        b[i] = [y/x for y in b[i]]
        for j in range(n):
            if j != i:
                b[j] = [y-b[j][i]*z for y, z in zip(b[j], b[i])]
    return [row[n:] for row in b], det


def gaussian(g):
    n = g+1
    a = [[rng.randrange(-2, 3) for _ in range(n)] for _ in range(n)]
    h = mm(a, tr(a))
    x = [[rng.randrange(-3, 4) for _ in range(n)] for _ in range(n)]
    return [[Z(Q(x[i][j]+x[j][i], 4), Q(h[i][j]+(i == j), 3))
             for i in range(n)] for j in range(n)]


def shear(z, t):
    return [[x-z[i][0]*z[0][j]*t/(1+z[0][0]*t)
             for j, x in enumerate(row)] for i, row in enumerate(z)]


def flip(z, k):
    return [[(-Z(1) / z[k][k] if i == j == k else
              x/z[k][k] if i == k or j == k else
              x-z[i][k]*z[k][j]/z[k][k])
             for j, x in enumerate(row)] for i, row in enumerate(z)]


def gram(z):
    r = [[x.y for x in row] for row in z]
    e = invdet(r)[0][0][0]
    g = len(z)-1
    y = window(r, range(1, g+1))
    x = [[u.x for u in row[1:]] for row in z[1:]]
    yi, _ = invdet(y)
    xy = mm(x, yi)
    xyx = mm(xy, x)
    h = [[a+b for a, b in zip(p, q)] for p, q in zip(y, xyx)]
    return e, [a+b for a, b in zip(h+tr(xy), xy+yi)]


def matrices():
    cnt = 0
    for g in range(1, 6):
        for trial in range(5):
            z = gaussian(g)
            k = 1+trial % g
            r = 1+trial % g
            j0 = range(g, g+r)
            seq = []
            ratio = []
            qvalues = []
            for t in (-2, -1, 0, 1, 2):
                m = shear(z, t)
                u = flip(m, k)
                assert u == shear(flip(z, k), t)
                e, h = gram(m)
                eu, hu = gram(u)
                assert e == eu
                p = list(range(2*g))
                p[k-1], p[k+g-1] = p[k+g-1], p[k-1]
                sign = [(-1 if j == k-1 else 1) for j in range(2*g)]
                assert hu == [[h[i][j]*sign[a]*sign[b] for b, j in enumerate(p)]
                              for a, i in enumerate(p)]
                psi2 = invdet(window(h, j0))[1]
                q = gram(window(m, [0]+list(range(1+r, g+1))))[0] if r < g else 1/m[0][0].y
                ratio.append(e*psi2/q)
                qvalues.append(q)
                seq.append([e*a for row in h for a in row] + [q, e])
                cnt += 1
            assert len(set(ratio)) == 1
            for a, b, c, d, e in tr(seq):
                assert a-3*b+3*c-d == b-3*c+3*d-e == 0
            for a, b, c in (qvalues[1:4], [v[-1] for v in seq[1:4]]):
                assert b*(a+c-2*b)/2 - ((c-a)/4)**2 >= 1
    print(cnt, "exact shears, partial inversions, Gram matrices and volume ratios")


def quotient():
    cnt = 0
    for n in range(2, 9):
        for trial in range(3):
            a = [[rng.randint(-5, 5) for _ in range(n)] for _ in range(n)]
            b = mm(a, tr(a))
            b = [[Q(y+(i == j)) for j, y in enumerate(row)] for i, row in enumerate(b)]
            m2 = Q(2+trial, 3)
            for r in range(1, n):
                p = window(b, range(r))
                dual, p2 = invdet(p)
                co = [row[r:] for row in b[:r]]
                sub = mm(tr(co), mm(dual, co))
                proj = [[b[i+r][j+r]-sub[i][j] for j in range(n-r)] for i in range(n-r)]
                for k in range(1, r+1):
                    lhs = invdet(window(dual, range(r-k, r)))[1]*(p2/m2)**k
                    rhs = invdet(window(b, range(r-k)))[1]*p2**(k-1)/m2**k
                    assert lhs == rhs
                    cnt += 1
                for k in range(1, n-r+1):
                    lhs = invdet(window(proj, range(k)))[1]*(p2/m2)**k
                    rhs = invdet(window(b, range(r+k)))[1]*p2**(k-1)/m2**k
                    assert lhs == rhs
                    cnt += 1
    print(cnt, "exact subgroup volume checks in dual and quotient metrics")


def ratios():
    cnt = 0
    for g in (2, 3, 4, 5):
        vs = [[int(i == j) for j in range(g)] for i in range(g)]
        for i in range(g):
            for j in range(i):
                for s in (-1, 1):
                    vs.append([int(i == k)+s*int(j == k) for k in range(g)])
        weights = [Q(rng.randrange(1, 10), 3)*10**rng.randint(0, 13) for v in vs]
        # Add a potentially large linear term, keeping zero a minimum on Z^g.
        coeff = [w*Q(rng.randrange(-4, 5), 4) for w in weights]
        def image(n):
            return [sum(x*y for x, y in zip(v, n)) for v in vs]

        def form(n):
            return sum(w*y*y+b*y for y, w, b in zip(image(n), weights, coeff))

        for _ in range(150):
            n = [rng.randint(-18, 18) for _ in range(g)]
            ds = [[int(x >= j)-int(x <= -j) for x in n]
                  for j in range(1, max(map(abs, n))+1)]
            ims = list(map(image, ds))
            delta = [y*y-sum(d[i]**2 for d in ims) for i, y in enumerate(image(n))]
            assert min(delta) >= 0 and all(form(d) >= 0 for d in ds)
            assert sum(delta[:g]) == sum(x*x-abs(x) for x in n)
            assert form(n) == sum(form(d) for d in ds)+sum(x*y for x, y in zip(weights, delta))
            cnt += 1
    print(cnt, "exact conformal move identities with anisotropic weights")


def phases():
    # Compare direct (m,l)-summands, keeping all scalar and central phases.
    rng_np = np.random.default_rng(625)
    pi = np.pi
    cnt = 0
    for r, s in ((1, 1), (2, 1), (1, 2), (2, 2)):
        for _ in range(5):
            n = 1+r+s
            a = rng_np.normal(size=(n, n))
            b = rng_np.normal(size=(n, n))
            z = (a+a.T)/3 + 1j*(np.eye(n)+b@b.T/5)
            d = rng_np.normal(size=n)/4+1j*rng_np.normal(size=n)/4
            x = rng_np.uniform(-1, 1)
            tail = z[-s:, -s:]
            lm = np.linalg.solve(tail.imag, z[-s:, 1:1+r].imag)
            nm = z[-s:, 1:1+r].real-tail.real@lm
            z0 = z[-s:, 0]*x+d[-s:]
            u0 = np.linalg.solve(tail.imag, z0.imag)
            b0 = z0.real-tail.real@u0
            v1, v2 = z[1:1+r, 0].imag, z[-s:, 0].imag
            sc = z[1:1+r, 1:1+r].imag-lm.T@tail.imag@lm
            aa = pi*(z[0, 0].imag-v2@np.linalg.solve(tail.imag, v2))
            mu = -2*pi*(v1-lm.T@v2)
            beta = -np.linalg.solve(sc, d[1:1+r].imag-lm.T@d[-s:].imag)
            assert 0 <= mu@np.linalg.solve(sc, mu) < 4*pi*aa
            for idx in product(range(-1, 2), repeat=r+s):
                m, l = np.array(idx[:r]), np.array(idx[r:])
                y = np.array([x, *idx])
                direct = y@z@y+2*y@d
                y[-s:] = 0
                u, b = u0+lm@m, b0+nm@m
                w = (nm@m)@u0
                outside = y@z@y+2*y@d-u@tail@u-2*w
                rebuilt = outside+(l+u)@tail@(l+u)+2*l@b+2*w
                assert abs(direct-rebuilt) < 1e-12
                zero = z[0, 0]*x**2+2*d[0]*x-u0@tail@u0
                target = -pi*((m-beta)@sc@(m-beta)-beta@sc@beta)+x*m@mu
                assert abs(-pi*(outside-zero).imag-target) < 1e-12
                cnt += 1
    print(cnt, "tail phase reconstructions and Schur exponents")


def encoding():
    for g in range(1, 6):
        idx = list(product(range(-2, 3), repeat=g))
        q = [sum(k*(k-1) for k in n)+(sum(n)-1)**2 for n in idx]
        assert all(z >= 0 for z in q)
        assert {n for n, z in zip(idx, q) if z == 0} == {
            tuple(int(i == j) for j in range(g)) for i in range(g)
        }
    print("5 finite boxes for the coordinate vector penalty")


if __name__ == "__main__":
    matrices()
    quotient()
    ratios()
    phases()
    encoding()
