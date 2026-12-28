"""Tests for the local analytic-curve argument and coherent theta sums."""
from fractions import Fraction as Q
from itertools import product
import math

import numpy as np


def mul(p, q):
    a, b, c = p
    u, v, w = q
    return (a+u, b+v, c+w+b*u)


def inverse(p):
    a, b, c = p
    return (-a, -b, a*b-c)


def heis(tau, p, j):
    a, b, c = map(float, p)
    n = np.arange(-22., 23.)
    return np.sum((n+a)**j*np.exp(1j*math.pi*(tau*(n+a)**2+2*(b*n+c))))


def action():
    tau = -.37+1.02j
    count = 0
    for j, u, b in product(range(5), range(-2, 3), range(-2, 3)):
        p = (Q(1+u, 5), Q(b, 7), Q(1, 3))
        val = heis(tau, p, j)
        n = np.arange(-22., 23.)
        a, v, c = map(float, p)
        z = v+tau*a
        raw = np.sum(n**j*np.exp(1j*math.pi*(tau*n*n+2*z*n+2*c)))
        adj = sum(math.comb(j, d)*(-a)**(j-d)*heis(tau, p, d) for d in range(j+1))
        assert abs(adj*np.exp(-1j*math.pi*tau*a*a)-raw) < 1e-11
        for shift in product([-2, 0, 1], repeat=3):
            q = mul(p, shift)
            assert mul(q, inverse(shift)) == p
            assert abs(val-heis(tau, q, j)) < 1e-11
            count += 1
    print(count, "right lattice actions and completed squares")


def differences():
    count = 0
    for a, b, c, d in product(range(-2, 3), repeat=4):
        for jump in [-3, 1, 4]:
            p = [(a*x+b, c*x+d, (b-c)*x*x-a*x+d)
                 for x in range(1, 1+4*jump, jump)]
            def diff(block):
                return [mul(q, inverse(p)) for p, q in zip(block, block[1:])]
            f = diff(p)
            assert f[0][:2] == f[2][:2]
            assert diff(f)[1][:2] == (0, 0)
            assert diff(diff(f)) == [(0, 0, 0)]
            count += 1
    print(count, "filtered polynomial differences")


def pivots():
    count = 0
    for Y, beta, slope, t in product([1, 4, 9, 16, 25],
                                    [Q(j, 6) for j in range(-3, 4)],
                                    [-3, -1, 0, 2, 3], range(-4, 5)):
        # Units for log weight are pi. Reindex by the maximum.
        v = slope*math.isqrt(Y)
        def logw(m):
            return -Y*(m-beta)**2+v*t*m
        m = round(beta+Q(v*t, 2*Y))
        pos, neg = logw(m+1)-logw(m), logw(m-1)-logw(m)
        assert max(pos, neg) <= 0 and pos+neg == -2*Y
        for h in range(-12, 13):
            assert logw(m+h)-logw(m) == pos*(h*(h+1)//2)+neg*(h*(h-1)//2)
            count += 1
    print(count, "exact pivot and tail identities")


def cancellation():
    # A near-confluent difference with unrelated large common modulation.
    # Its limiting component has polynomial weight x*n.
    x = np.linspace(-2., 2., 513)
    n = np.arange(-8., 9.)[:, None]
    error = []
    for j in [5, 10, 15, 20]:
        c = 2.**(-j)
        y = 2j*np.pi*n*x
        w = np.exp(-np.pi*(.7*n*n+.2*x*x)+y*(2.**(j/3)))
        derivative = (w*y).sum(axis=0)
        diff = (w*np.expm1(y*c)).sum(axis=0)/c
        error.append(np.linalg.norm(diff-derivative)/np.linalg.norm(derivative))
    assert error[-1] < 1.e-5
    assert all(a > 16*b for a, b in zip(error, error[1:]))
    print(len(error), "near-cancellation and derivative tests")


if __name__ == '__main__':
    action()
    differences()
    pivots()
    cancellation()
