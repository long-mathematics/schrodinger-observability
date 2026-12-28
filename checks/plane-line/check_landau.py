"""Exact Hermite window checks. Uses only Python's standard library."""

from fractions import Fraction
from math import comb, factorial


def central(j):
    return Fraction(comb(2*j, j), 4**j)


def convolve(a, b):
    out = [Fraction(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def radial_moments(m, n):
    # For s=|z|^2/2, the squared displacement coefficient is
    # exp(-s) m! n! s^|m-n| times the square of this polynomial.
    a = [Fraction((-1)**(n-t), factorial(n-t)*factorial(m-t)*factorial(t))
         for t in range(min(m, n), -1, -1)]
    h = abs(n-m)
    norm = factorial(n)*factorial(m)
    sq = convolve(a, a)
    second = norm*sum(c*factorial(h+i) for i, c in enumerate(sq))
    fourth = norm**2*sum(c*Fraction(factorial(2*h+i), 2**(2*h+i+1))
                         for i, c in enumerate(convolve(sq, sq)))
    return second, fourth


def run():
    count = 0
    for n in range(97):
        total = Fraction()
        for j in range(n+1):
            v = central(j)*central(n-j)
            raw = Fraction(comb(n, j)**2*factorial(2*j)*factorial(2*(n-j)),
                           factorial(n)**2 * 4**n)
            assert v == raw and v <= central(n)
            total += v
            count += 1
        assert total == 1
        assert (n+1)*central(n)**2 <= 1
    print(count, "two-copy coefficients and 97 norm sums")
    count = 0
    for n in range(17):
        for m in range(17):
            second, fourth = radial_moments(m, n)
            expected = sum(central(j)**2*central(n-j)*central(m-j)
                           for j in range(min(m, n)+1))/2
            assert second == 1
            assert fourth == expected <= central(n)/2
            if m == 0:
                assert fourth == central(n)/2
            count += 1
    print(count, "exact radial second and fourth moments, 17 sharp examples")


if __name__ == "__main__":
    run()
