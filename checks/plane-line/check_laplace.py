"""Finite tests for notes/transfer/levels/laplace.md. Run with assertions."""
from fractions import Fraction as Q
from itertools import product
import math

import numpy as np


def algebra():
    count = 0
    for p, q, k in product(range(-4, 5), repeat=3):
        for r, br in product((Q(1, 3), Q(7, 5)), (Q(1, 2), Q(5, 2), Q(6))):
            b = br/r
            d = p-q
            z = Q(p+q, 2)-k
            m = 1/(1+(r*d)**2)
            # Coefficients of the position/time Fourier term in B and C.
            B = m*b*z/(z*z+b*b)
            C = m*b*b/(z*z+b*b)
            X = r*d                # symbol divided by i
            T = -X*z/b
            assert T*C == -X*B
            assert T*B == X*(C-m)
            assert -(X*X+T*T)*C == m-1
            count += 1
    print(count, "rational mode and elliptic identities")
    count = 0
    for B, C, M, XB, XC, XM in product(range(-2, 3), repeat=6):
        TC = -XB
        TB = XC-XM
        assert TB*XC-XB*TC == XB*XB+XC*XC-XM*XC
        for primitive in (-7, 3):
            flux = -B*B + primitive*TB + C*(M-C) + primitive*(XM-XC)
            assert flux == M*C-(B*B+C*C)
        count += 1
    print(count, "Jacobian and flux trials")
    count = 0
    # Critical kernel as an exact matrix of common interval weights.
    for v, w in product(range(-12, 13), repeat=2):
        j = max(abs(v), abs(w))
        assert abs(v+w)+abs(v-w) == 2*j
        if v < w:
            assert ((v+w > 0)-(v+w < 0)) == ((abs(w) > abs(v))-(abs(w) < abs(v)))
        for base in (Q(1, 2), Q(3, 4)):
            value = sum((1-base)*base**s for s in range(j, 13))+base**13
            assert value == base**j
            count += 1
    print(count, "critical window coefficients")
    assert Q(64, 36)/Q(8, 3)**2 == Q(1, 4)
    assert sum(Q(1, math.factorial(j)) for j in range(5)) > Q(8, 3)


def modes():
    """Independent periodic spatial integrals, with exact h-averaging for P."""
    rng = np.random.default_rng(42058)
    grid = 2*np.pi*np.arange(512)/512
    cases = 0
    windows = 0
    for freq in ([0], [-3, 2], [-7, -4, -1, 0, 6], [0, 1, 3, 4, 8]):
        p, q = (v.ravel() for v in np.meshgrid(freq, freq, indexing='ij'))
        s, d = p+q, p-q
        for r in (.27, 1., 2.7):
            vals = rng.standard_normal((2, len(freq)))
            u = vals[0] + 1j*vals[1]
            u /= np.linalg.norm(u)
            qform = (u[:, None]*u.conj()[None, :]).ravel()
            field = qform[:, None]*np.exp(1j*np.outer(d, grid))
            rho = field.sum(axis=0).real
            mid = field/(1+(r*d[:, None])**2)
            m = mid.sum(axis=0).real
            assert np.min(m) > 0
            for br in (.5, 2.5, 3., 9.):
                b = br/r
                for k in (-2.5, 0., .5, 5.25):
                    factor = b/(s/2-k-1j*b)
                    X = r*d
                    T = -X*(s/2-k)/b
                    def at(coeff):
                        return np.sum(mid*(factor*coeff)[:, None], axis=0)
                    F, XF, TF, TXF = at(1), at(1j*X), at(1j*T), at(-X*T)
                    B, C = F.real, F.imag
                    assert C.min() > -1e-12
                    assert np.max(abs(F)**2+abs(XF)**2-4*br*m*C) < 1e-11
                    # Time derivative of the boundary integrand in (7).
                    v = C+.7
                    deriv = (TF.real*XF.imag+B*TXF.imag)/v
                    deriv -= B*XF.imag*TF.imag/v**2
                    assert abs(np.mean((rho-m)*np.log(v)-abs(XF)**2/v+deriv)) < 1e-9
                    windows += 1
                if br < 2.5:
                    continue
                a = 4*br
                gram = a/(a+1j*r*(s[:, None]-s[None, :]))
                P = np.einsum('ij,ix,jx->x', gram, mid, mid.conj())
                assert np.max(np.abs(P.imag)) < 2e-12
                det = m*m-P.real
                for h in (.01, .1, .4, 1., 2., 3.):
                    def H(t):
                        return np.sum(mid*np.cos(r*d*t)[:, None], axis=0).real
                    def U(t):
                        return np.sum(mid*np.exp(-1j*r*s*t)[:, None], axis=0)
                    loss = (H(h)-m)**2/m
                    assert np.max(loss-2*h*h*np.exp(1.5*h)*(H(h/2)-abs(U(h/2)))) < 1e-9
                for v in (np.ones_like(m), m, np.minimum(1, m/.8), m**2):
                    assert np.mean(v*det/m) > -1e-10
                    cases += 1
    print(windows, "periodic packet tests including the logarithmic identity")
    print(cases, "normalized determinant signs and spatial loss tests")


if __name__ == "__main__":
    algebra()
    modes()
