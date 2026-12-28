"""Exact finite checks of algebraic identities with Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise SystemExit("Enable assertions")

rng = Random(14285)
tests = 0
words = []
for start in (0, 1):
    words.append((start,)*8)
    for j in range(3):
        words.append(tuple(start ^ ((i >> j) & 1) for i in range(8)))
for rank in range(1, 6):
    cubes = [tuple(sum(a << i for i, a in enumerate(c)) for c in zip(*cube))
             for cube in product(words, repeat=rank)]
    for case in range(6):
        a = [1]*(2**rank) if not case else [rng.randrange(9) for _ in range(2**rank)]
        upper = sum(x**4 for x in a) * sum(x*x for x in a)**2
        total = 0
        for cube in cubes:
            term = 1
            for v in cube:
                term *= a[v]
            total += term
        assert total <= upper
        if not case:
            assert total == upper
        tests += 1
print("binary cube tests", tests)

total = F()
print("child size    exact second moment    lower bound    cumulative cost")
for d in range(1, 10):
    m = 2**d
    mult = Counter()
    for h in range(1, m):
        r = m-h
        for j in range(1-r, r):
            mult[2*h*(m+j)] += r-abs(j)
    assert min(mult) > 0
    exact = F(2 * sum(x*x for x in mult.values()), m**4)
    lower = F((m-1)**2, 3*m*m) + F(m-1, 3*m**3)
    assert lower == F(2*sum(2*r**3+r for r in range(1, m)), 3*m**4)
    assert exact >= lower >= F(1, 12)
    total += exact/4
    assert total >= F(d, 48)
    print("%10d %22.7f %14.7f %18.7f" %
          (m, float(exact), float(lower), float(total)))


tests = 0
for rank in range(1, 7):
    n = 2**rank
    for case in range(3):
        w = [1]*n if not case else [rng.randrange(1, 100) for _ in range(n)]
        if case == 2:
            w[1] = 100000
        p = [F(x, sum(w)) for x in w]
        for M in (1, 2, 3, 8, 15):
            pairs = {}
            for i, j in product(range(n), repeat=2):
                if i == j:
                    continue
                h = (i-j, i*i-j*j)
                assert h not in pairs
                width = 1 << (i ^ j).bit_length()
                start = i // width * width
                r = sum(p[start:start+width])
                pairs[h] = p[i] * p[j] * (1-r)**(2*M)
            energy = sum(pairs.values())
            tree = F()
            for j in range(rank):
                m = 2**j
                for i in range(0, n, 2*m):
                    l = sum(p[i:i+m])
                    r = sum(p[i+m:i+2*m])
                    tree += 2*l*r*(1-l-r)**(2*M)
            assert tree == energy <= F(1, 2*M+1)
            tests += 1
print("stopped pair tests", tests)


# Additional direct enumeration of all four raw indices at small sizes
print("checking harmonic collision map")
for m in (2, 4, 8, 16):
    direct = Counter()
    for i, j, k, l in product(range(m), range(m), range(m, 2*m), range(m, 2*m)):
        if i-j == k-l and i != j:
            direct[k*k-l*l-i*i+j*j] += 1
    compact = Counter()
    for h in range(1, m):
        for t in range(1+h, 2*m-h):
            n = m-h-abs(t-m)
            compact[2*h*t] += n
            compact[-2*h*t] += n
    assert direct == compact
print("four-index expansions verified", 4)

