"""Exact and numerical tests for theta-line.md and theta-tail.md."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, pi
import random

import numpy as np


class Z:
    """Gaussian rational arithmetic."""
    def __init__(self, x, y=0):
        self.x, self.y = Q(x), Q(y)

    @staticmethod
    def cast(z):
        return z if isinstance(z, Z) else Z(z)

    def __add__(self, w):
        w = Z.cast(w)
        return Z(self.x+w.x, self.y+w.y)

    __radd__ = __add__

    def __neg__(self):
        return Z(-self.x, -self.y)

    def __sub__(self, w):
        return self + (-w)

    def __rsub__(self, w):
        return (-self)+w

    def __mul__(self, w):
        w = Z.cast(w)
        return Z(self.x*w.x-self.y*w.y, self.x*w.y+self.y*w.x)

    __rmul__ = __mul__

    def bar(self):
        return Z(self.x, -self.y)

    def norm(self):
        return self.x*self.x + self.y*self.y

    def __truediv__(self, w):
        w = Z.cast(w)
        return self*w.bar()*(1/w.norm())

    def __eq__(self, w):
        w = Z.cast(w)
        return (self.x, self.y) == (w.x, w.y)


def det(data):
    A, C, tau = data
    return A.y*tau.y-C.y*C.y


def flow(data, t):
    A, C, tau = data
    z = 1+t*A
    out = (A/z, C/z, tau-t*C*C/z)
    assert det(out)*z.norm() == det(data)
    return out


def modular(data, row):
    A, C, tau = data
    a, b, c, d = row
    assert a*d-b*c == 1
    z = c*tau+d
    out = (A-c*C*C/z, C/z, (a*tau+b)/z)
    assert det(out)*z.norm() == det(data)
    return out


def quad_det(values):
    # Quadratic values at -1,0,1.
    m, z, p = values
    return z*((m+p)/2-z)-((p-m)/4)**2


def exact():
    rng = random.Random(5284)
    mats = [row for row in product(range(-4, 5), repeat=4)
            if row[0]*row[3]-row[1]*row[2] == 1]
    count = 0
    for _ in range(72):
        def rand():
            return Q(rng.randint(-6, 6), rng.randint(1, 5))
        A = Z(rand(), 1+abs(rand()))
        C = Z(rand(), rand())
        tau = Z(rand(), 1+abs(rand())+C.y*C.y/A.y)
        data = A, C, tau
        D = det(data)
        L2 = 1+C.norm()/D
        def inv_a(c, d):
            den = c*tau+d
            return (A.y*den.norm()-c*(C*C*den.bar()).y)/D
        assert quad_det([inv_a(1, j) for j in (-1, 0, 1)]) == L2
        for row in rng.sample(mats, 11):
            _, _, c, d = row
            md = modular(data, row)
            a = det(md)/md[0].y
            assert a*inv_a(c, d) == 1
            E, width = [], []
            for t in (-1, 0, 1, rand()):
                fm = flow(md, t)
                ft = flow(data, t)
                assert fm == modular(ft, row)
                A1, C1, T1 = fm
                D1 = det(fm)
                assert L2 == 1+C1.norm()/D1
                assert D1 == a*A1.y
                y = T1.y/D1
                q = 1/A1.y
                assert y == ft[2].y/det(ft)
                assert q <= y <= L2*q
                den = (c*tau+d)*(1+t*A)-t*c*C*C
                assert C1 == C/den
                assert y-q == a*(C*den.bar()).y**2/(D*D)
                assert T1.y == a*y/q == a + C1.y**2*q
                E.append(y)
                width.append(q)
                count += 1
            assert quad_det(E[:3]) == L2
            assert quad_det(width[:3]) == 1
    print(count, "rational changes of data and quadratic-form tests")


def phase_counts():
    cases = 0
    terms = 0
    counts = []
    for q in range(1, 65):
        count = 0
        for a in range(q):
            if gcd(a, q) != 1:
                continue
            count += 1
            gamma = (a*q % 2)/2
            b = pow(a, -1, q)
            n = np.arange(q)
            c = np.fft.ifft(np.exp(1j*pi*(a*n*n + 2*gamma*n)/q))
            assert np.max(abs(abs(c)**2-1/q)) < 3e-12
            phase = np.exp(-1j*pi*(2*(n+gamma)*b+a*b*b)/q)
            assert np.max(abs(np.roll(c, -1)-c*phase)) < 3e-11
            cases += 1
            terms += q
        counts.append(count)
    assert sum(counts) == 1260
    # Enumerate the rational centers and verify disjoint arcs by nearest neighbors.
    for N, h in product([11, 25, 38, 63], [1.01, 1.5, 2.75, 5.1]):
        B = N/h
        intervals = []
        for q in range(1, int(B)+1):
            r = np.sqrt(B**2-q*q)/(q*N**2)
            intervals.extend((a/q-r, a/q+r) for a in range(q) if gcd(a, q) == 1)
        intervals.sort()
        ends = np.array(intervals)
        assert ends[-1, 1] < ends[0, 0]+1
        assert (ends[:-1, 1] < ends[1:, 0]).all()
        arc = 2/N**2 * sum(counts[q-1]*np.sqrt(B**2-q*q)/q
                            for q in range(1, int(B)+1))
        assert abs(np.diff(ends, axis=1).sum()-arc) < 1e-13
    print(cases, "rational phase systems,", terms, "coefficients, 16 arc counts")


def theta(z, tau, size=28):
    m = np.arange(-size, size+1)
    return np.exp(1j*pi*(tau*m*m+2*z*m)).sum()


def numerical():
    num = 0
    for Y, d, alpha, b in product([.5, .9, 2., 5.], [0., .16, .4, .5],
                                  [-.24, 0, .6], [-.3, 0., .21, .5]):
        w = np.exp(1j*pi*(alpha+1j*Y))
        z = np.exp(2*pi*Y*d+2j*pi*b)
        fac = 1+sum(w**(m*m)*z**(-m)*sum((-w*z)**j for j in range(2*m+1))
                    for m in range(1, 8))
        assert abs(fac-1) <= .8
        lhs = theta(b-1j*Y*d, alpha+1j*Y)
        assert abs(lhs-(1+w*z)*fac) < 2e-12
        num += 1
    print(num, "factored theta values")
    for N, x in product([1, 2, 3, 4], [.031, .28, .443]):
        t = 2*np.arange(8192)/8192
        n = np.arange(1, 30)
        terms = np.exp(-pi*(1/N**2+1j*t[:, None])*n**2)
        Y = 1+2*(terms*np.cos(2*pi*x*n)).sum(axis=1)
        assert abs(np.mean(np.log(abs(Y)))) < 2e-8
    print("12 harmonic mean quadratures")
    A, B = .23+1.1j, .3-.12j
    C, D, tau = .14-.27j, -.11+.31j, .48+.77j
    m = np.arange(-26, 27)
    for t, x in product([-.7, .31, 1.2], [-.72, .22, 1.]):
        Z = 1+t*A
        # Integrate the original wave against the free spatial kernel.
        y = np.linspace(-12, 12, 4097)
        phase = (A*y*y+2*B*y)[:, None]+tau*m*m+2*(C*y+D)[:, None]*m
        u = np.exp(1j*pi*phase).sum(axis=1)
        val = np.sum(u*np.exp(1j*pi*(x-y)**2/t))*(y[1]-y[0])/np.sqrt(1j*t)
        exact_val = (np.exp(1j*pi*(A*x*x+2*B*x-t*B*B)/Z)/np.sqrt(Z)
                     *theta((C*x-t*C*B)/Z+D, tau-t*C*C/Z))
        assert abs(val-exact_val) < 1e-11
        z = C*x+D
        assert abs(theta(z, tau)-np.exp(-1j*pi*z*z/tau)
                   *theta(z/tau, -1/tau)/np.sqrt(-1j*tau)) < 1e-11
    print("9 propagation and inversion quadratures")


if __name__ == "__main__":
    exact()
    phase_counts()
    numerical()
