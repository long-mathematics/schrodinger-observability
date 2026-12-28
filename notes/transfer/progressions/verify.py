"""Exact tests of the algebra in stopped.md. Run with assertions enabled."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

rng = Random(3495)

def dot(x, y):
    return sum(x[h] * y[h] for h in x.keys() & y.keys())

def linear(terms):
    out = Counter()
    for c, a in terms:
        for h, v in a.items():
            out[h] += c*v
    return out

def test(labels, n):
    # Shared spacings below different labels force actual collisions.
    ks = [1000000*i + j for i in labels for j in [0, 11, 35]]
    sites = tuple(range(len(ks)))
    groups = [tuple(range(i, i+3)) for i in range(0, len(ks), 3)]
    tree = {sites: groups}
    for x, y, z in groups:
        tree[x,y,z] = [(x,), (y,z)]
        tree[y,z] = [(y,), (z,)]
    w = [rng.randint(1, 10) for k in ks]
    amps = [rng.choice([-1, 1]) * a for a in w]
    total = sum(a*a for a in w)

    def p(U):
        return F(sum(w[i]**2 for i in U), total)

    cross = {}
    for U, blocks in tree.items():
        a = Counter()
        for A, B in product(blocks, repeat=2):
            if A != B:
                for i, j in product(A, B):
                    a[ks[i]-ks[j]] += amps[i]*amps[j]
        cross[U] = a

    def sub(V, C):
        return V[0] >= C[0] and V[-1] <= C[-1]

    def field(B, t):
        return linear(((p(V)/p(B))**t, a) for V,a in cross.items() if sub(V,B))

    def expected(C):
        return linear(((1-p(U))**n, a) for U,a in cross.items() if sub(U,C))

    for B in tree:
        poly = linear((comb(n, j)*(-p(B))**j, field(B, j)) for j in range(n+1))
        assert poly == expected(B)

    off = 0
    for C in tree:
        direct = expected(C)
        sq = dot(direct, direct)
        diag = sum((1-p(U))**(2*n) * dot(z,z)
                   for U,z in cross.items() if sub(U,C))
        mixed = sum(dot(expected(A),expected(B)) for U, blocks in tree.items()
                    if sub(U,C) for A,B in product(blocks, repeat=2) if A != B)
        assert sq == diag + mixed
        off += int(mixed != 0)

    if n <= 2:
        def walk(A, draws):
            if not set(A).intersection(draws):
                return [A]
            return [V for B in tree.get(A, []) for V in walk(B,draws)]
        direct = Counter()
        for draws in product(sites, repeat=n):
            prob = F(1)
            for j in draws:
                prob *= p((j,))
            for B in walk(sites, draws):
                for i,j in product(B, repeat=2):
                    if i != j:
                        direct[ks[i]-ks[j]] += prob*amps[i]*amps[j]
        assert direct == expected(sites)
    price = sum((1-p(U))**(2*n) * (p(U)**2 - sum(p(V)**2 for V in parts))
                for U, parts in tree.items())
    assert price <= F(1, 2*n+1)
    return off

count = collision = 0
for labels in [[0, 1, 3], [1, 2, 4, 8, 16], [0, 1, 2, 3, 4], [0, 1, 3, 9, 10, 12]]:
    for n in [1, 2, 4, 7]:
        for _ in range(5):
            collision += test(labels, n)
            count += 1
print(count, "exact stopping tests passed")
print(collision, "subtree comparisons with nonzero mixed term")
assert collision > 0

