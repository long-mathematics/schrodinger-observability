"""Finite checks for phase.tex. Run with Python 3, standard library."""
from itertools import combinations_with_replacement, product
from math import factorial, prod, pi, exp, atan
from collections import Counter
from cmath import rect


def coordinates(indices, frequencies):
    return (sum(frequencies[j] for j in indices),
            sum(frequencies[j] ** 2 for j in indices))


def repeated_gap(n, order):
    # Test a finite analogue of (3), with C_K=100 and T=1.
    A, base = 1000, 4 * order + 5
    ms = [A * base ** j for j in range(n)]
    H = 10 * order * ms[-1]
    f = ms + [v + H for v in ms]
    assert all(f[j + n] - f[j] == H for j in range(n))
    tested = 0
    for p in range(1, order + 1):
        by_sum = {}
        for indices in combinations_with_replacement(range(len(f)), p):
            s, e = coordinates(indices, f)
            assert s % A == 0
            by_sum.setdefault(s, []).append(e)
            tested += 1
        for energies in by_sum.values():
            energies.sort()
            assert all(y-x > 100 * (1 + max(f))
                       for x, y in zip(energies, energies[1:]))
    return tested


def diagonal_moment(z, p):
    val = 0.0
    for indices in combinations_with_replacement(range(len(z)), p):
        mult = factorial(p) // prod(factorial(m) for m in Counter(indices).values())
        val += mult ** 2 * prod(abs(z[i]) ** 2 for i in indices)
    return val


def verify_phase_average():
    z = [0.3 + 0.4j, -0.1j, 0.25, 0.43 - 0.05j]
    for p in range(1, 6):
        # At order p, p+1 roots give exact phase integration.
        roots = [rect(1, 2*pi*j/(p+1)) for j in range(p+1)]
        actual = sum(abs(sum(a*b for a,b in zip(z, phases)))**(2*p)
                     for phases in product(roots, repeat=len(z))) / (p+1)**len(z)
        expected = diagonal_moment(z,p)
        assert abs(actual - expected) < 1e-10
        assert expected <= factorial(p)*sum(abs(a)**2 for a in z)**p + 1e-12


def verify_cap():
    # Direct check of the Laplacian normalization and Poisson mass.
    for tau in (1, 4, 30):
        for d in (1, 2, 5):
            h = 1e-4
            r = 0.37
            for j in range(d):
                def g(t):
                    return exp(-2*tau*(r*r + t*t - 2*r*t*(j == 0)))
                numeric = (g(h)-2*g(0)+g(-h))/h**2
                exact = (16*tau*tau*r*r*(j==0)-4*tau)*g(0)
                assert abs(numeric-exact) < 3e-5
        T, n = 3.0, 4000
        mass = sum(tau/(pi*(tau*tau+((i+0.5)/n-0.5)**2*T*T))
                   for i in range(n))*T/n
        assert abs(mass - 2*atan(T/(2*tau))/pi) < 1e-7


if __name__ == '__main__':
    assert __debug__
    assert coordinates((0,3,3),range(5)) == coordinates((1,1,4),range(5))
    print("Exact third-order collision on consecutive frequencies verified.")
    print("Repeated-gap multisets tested:", repeated_gap(7, 6))
    verify_phase_average()
    print("Phase averages and factorial bounds verified through order five.")
    verify_cap()
    print("Cap derivatives and Poisson mass checked numerically.")
    print("These checks do not prove the analytic estimates or the conjecture.")
