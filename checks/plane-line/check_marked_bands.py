"""Finite exact checks for notes/transfer/levels/marked-bands.md.

Uses only the standard library. Run with assertions enabled.
"""
from fractions import Fraction as F
from random import Random


def cut(s):
    return max(F(0), min(F(1), 2 - s))


def lca_size(k, l):
    return 1 << (k ^ l).bit_length()


def contains(key, j):
    start, size = key
    return start <= j < start + size


def ancestor(k, size):
    return k - k % size, size


def node_tests(rng, n):
    """Check the matrix identities on a full binary tree, allowing empty sites."""
    sizes = [1 << i for i in range(n.bit_length())]
    nodes = [(i, s) for s in sizes for i in range(0, n, s)]
    d = [F(rng.choice([0, 1, 2, 17, 91, 301]), 29) for _ in range(n)]
    marks = {a: F(rng.choice([0, 0, 1, 2, 32, 303]), 39) for a in nodes}
    for i in range(n):
        marks[i, 1] = F(0)
    density = {a: sum(d[a[0]:sum(a)]) for a in nodes}
    mass = {}
    for i, s in nodes:
        halves = [(i, s//2), (i+s//2, s//2)] if s > 1 else []
        mass[i, s] = marks[i, s]*density[i, s] + sum(mass[c] for c in halves)
    threshold = F(rng.randint(1, 93), rng.choice([1, 8, 256]))
    cap = F(rng.choice([1, 3, 12, 100]))
    h = {a: cut(mass[a]/threshold) for a in nodes}
    g = {a: h[a]*cut(density[a]/(cap*threshold)) for a in nodes}

    # Direct expansion of the mixed form, including all marks starting
    # inside a node and no contribution from an as yet unseen larger mark.
    matrix = [[F(0) for _ in d] for _ in d]
    edge_charge = [F(0) for _ in d]
    path_charge = [F(0) for _ in d]
    cumulative = [F(0) for _ in d]
    total_change = [F(0) for _ in d]
    for a in nodes:
        i, s = a
        p = ancestor(i, 2*s)
        dg, dh = g[a] - g.get(p, 0), h[a] - h.get(p, 0)
        assert 0 <= dg <= 1 and 0 <= dh <= 1
        if s < n:
            sibling = (i ^ s, s)
            charge = mass[sibling] + marks[p]*density[p]
            assert charge == mass[p] - mass[a]
            assert dh*threshold <= charge
            for l in range(i, i+s):
                edge_charge[l] += charge
        for k in range(i, i+s):
            cumulative[k] += marks[a]
            total_change[k] += abs(dg-dh)
            for l in range(i, i+s):
                matrix[k][l] += dg*cumulative[k]

    changes = False
    for k in range(n):
        assert total_change[k] <= 2
        for l in range(n):
            common = lca_size(k, l)
            v = ancestor(k, common)
            diagonal = sum(marks[ancestor(k, s)]*g[ancestor(k, s)]
                           for s in sizes if s >= common)
            outside = g[v]*sum(marks[ancestor(k, s)] for s in sizes if s < common)
            assert matrix[k][l] == diagonal + outside
            changes |= outside != 0

    # Enumerate the own-child and sibling charges from each marked site.
    for i, s in nodes:
        if not marks[i, s]:
            continue
        for k in range(i, i+s):
            charge = marks[i, s]*d[k]
            for l in range(i, i+s):
                path_charge[l] += charge
            for r in sizes:
                if s <= r < n:
                    opposite = (ancestor(k, r)[0] ^ r, r)
                    for l in range(opposite[0], sum(opposite)):
                        path_charge[l] += charge
    assert edge_charge == path_charge
    # Integrated diagonal replacement with exceptionally large cumulative mass.
    T = rng.choice([1, 2, 8])
    assert sum(marks[a]*density[a] for a in nodes if mass[a] > T*density[a])*T <= (
        sum(marks[a]*mass[a] for a in nodes))
    assert sum(marks[a]*mass[a] for a in nodes) <= (
        sum(d[k]*cumulative[k]**2 for k in range(n)))
    return changes, any(h[a] != g[a] for a in nodes)


def allocation_test(rng, n):
    """Verify duality with variable denominators and the maximal function bound."""
    d = [F(rng.randrange(20)) for _ in range(n)]
    values = [F(rng.randrange(11), 7) for _ in d]
    sets = [range(i, j+1) for i in range(n) for j in range(i, n)]
    mass = [sum(d[k] for k in r) for r in sets]
    response = [F(rng.randrange(300), 11) if p else F(0) for p in mass]
    b = [F(0) for r in sets]
    targets = [F(0) for k in d]
    maximal = [F(0) for k in d]
    for k in range(n):
        pairs = [(response[i]/mass[i], i) for i, r in enumerate(sets)
                 if k in r and mass[i]]
        if pairs:
            targets[k], j = max(pairs)
            b[j] += d[k]/mass[j]
        for _, i in pairs:
            maximal[k] = max(maximal[k],
                             sum(values[l]*d[l] for l in sets[i])/mass[i])
    assert sum(d[k]*targets[k] for k in range(n)) == sum(
        a*x for a, x in zip(response, b))
    load = [sum(w for r, w in zip(sets, b) if k in r) for k in range(n)]
    assert sum(a*x*w for a, x, w in zip(d, values, load)) <= (
        sum(a*x for a, x in zip(d, maximal)))
    return max(load)


def shift_tests():
    count = 0
    for s in (16, 32, 64, 128, 256):
        for a in range(-4*s, 4*s+1):
            # Centers in quarter-integer steps, either sign.
            lo, hi = -((-a+s//4+4)//4), (a+s//4+4)//4
            ok = 0
            for shift in range(s):
                start = (lo-shift)//s*s + shift
                if hi < start+s:
                    assert max(abs(4*start-a), abs(4*(start+s-1)-a)) <= 8*s
                    ok += 1
            assert ok == s-(hi-lo) and ok*2 >= s
            count += 1
    return count


def main():
    assert __debug__
    rng = Random(729107)
    tests = outside = changed = 0
    for n in (2, 4, 8, 16, 32):
        for _ in range(96):
            a, b = node_tests(rng, n)
            tests += 1
            outside += a
            changed += b
    print(f"{tests} trees, {outside} with exterior terms, {changed} with active second cutoff")
    loads = [allocation_test(rng, 9) for _ in range(384)]
    assert max(loads) > 1
    print(f"{len(loads)} allocation tests, largest overlap {max(loads)}")
    print(f"{shift_tests()} simultaneous shift and enlargement checks")


if __name__ == "__main__":
    main()
