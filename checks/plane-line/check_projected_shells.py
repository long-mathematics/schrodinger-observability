"""Tests for the projected-shell estimate. Use Python with assertions and NumPy."""
from fractions import Fraction as Q
from itertools import product
import math

import numpy as np


def geometry():
    counts = [0]*4
    for L in [17, 24, 39, 87]:
        lam = L**3
        for R in [1, lam//8, lam//4, lam//2, lam, 2*lam, 7*lam, 8*lam,
                  8*lam+1, 13*lam, L**4-1, L**4, 3*L**4, L**6]:
            for a, b, c in product(range(-3, 4), range(-3, 4), range(4, 17)):
                u = R + Q(L*a, 3)
                v = R + Q(L*b, 3)
                s = Q(c*lam, 8)
                if u <= 0 or v <= 0 or not abs(u-v) <= s <= u+v:
                    continue
                # p=(x,y), p'=(x-s,y), use squared transverse coordinates.
                x = (u*u - v*v + s*s)/(2*s)
                y2 = u*u - x*x
                assert y2 >= 0 and (x-s)**2 + y2 == v*v
                assert 8*R >= lam and u*2 >= R and v*2 >= R
                width = max(abs(x), abs(x-s))
                assert width <= lam + Q(4*R, L**2)
                if R >= L**4:
                    assert L*width <= 5*R
                    counts[0] += 1
                    continue
                if R <= 8*lam:
                    if y2*L*L < R*R:
                        counts[1] += 1
                        continue
                    counts[2] += 1
                else:
                    assert width*4 <= R and 9*y2 >= R*R
                    counts[3] += 1
                # Compare the squared Jacobian with the squared sine of the angle.
                J2 = s*s*y2/(u*v)**2
                dot = x*(x-s)+y2
                assert J2 + dot**2/(u*v)**2 == 1
                assert (64*L)**2*J2 >= 1
    assert min(counts) > 0
    print(*counts, "strip, nearly antipodal, transverse and intermediate pairs")


def oscillator():
    # Hermite polynomials for the kernel in (x,y) before the partial transform.
    H = [[1], [0, 2]]
    for n in range(1, 24):
        a = [0]+[2*t for t in H[-1]]
        for j, t in enumerate(H[-2]):
            a[j] -= 2*n*t
        H.append(a)
    for n, row in enumerate(H):
        a = row + [0, 0]
        for j, t in enumerate(row):
            assert -(j+2)*(j+1)*a[j+2]+(2*j+1)*t == (2*n+1)*t
    print(len(H), "Hermite eigenpolynomial identities")


def hermite_values(x, maximum):
    rows = [np.exp(-.5*x*x)*np.pi**(-.25)]
    rows.append(np.sqrt(2)*x*rows[0])
    for j in range(1, maximum):
        rows.append((np.sqrt(2)*x*rows[-1]-np.sqrt(j)*rows[-2])/np.sqrt(j+1))
    return np.stack(rows)


def projections():
    # Compare physical kernel quadrature with angular rotation and line integration.
    # The input deliberately uses nonproportional f_n and complex coefficients.
    c = np.array([[1., -.23j, .17], [.37j, .31, .53j], [.5, .27j, -.13]])
    c /= np.linalg.norm(c)
    y = np.linspace(-13, 13, 241)
    x = np.linspace(-13, 13, 241)
    dx, dy = x[1]-x[0], y[1]-y[0]
    orders = np.arange(len(c))
    fx = hermite_values(x, 2)
    count = 0
    for t, s in product((0., .3, 1., math.pi/2, 2.9), (-1.1, .1, 1.7)):
        q = s*np.cos(t)-y*np.sin(t)
        p = s*np.sin(t)+y*np.cos(t)
        second = hermite_values(x[None, :]-q[:, None], 2)
        phase = np.exp(-1j*p[:, None]*(x[None, :]-.5*q[:, None]))
        value = np.einsum('jk,jx,kyx,yx->y', c, fx, second, phase)*dx
        left = np.sum(abs(value)**2)*dy/(2*np.pi)
        rotated = c*np.exp(1j*t*(orders[None, :]-orders[:, None]))
        line = np.einsum('jk,jx,kx->x', rotated, fx, hermite_values(x-s, 2))
        right = np.sum(abs(line)**2)*dx
        assert abs(left-right) < 1.e-11
        count += 1
    print(count, "two-variable projections by independent quadratures")


if __name__ == '__main__':
    geometry()
    oscillator()
    projections()
