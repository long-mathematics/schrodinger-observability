"""Exact small finite tests for cancellation.tex. No network or dependencies."""
from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction as F


def subsets(items, rank):
    return [frozenset(x) for r in range(rank+1) for x in combinations(items, r)]


def matmul(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def path_test():
    vertices = subsets(range(4), 2)
    n = len(vertices)
    g = [[(17*i+19*j+5*i*j) % 11 - 4 for j in range(n)] for i in range(n)]
    # Deliberately nonsymmetric to expose forbidden reversals in the identity.
    count = 0
    for m in range(5):
        exact = [[0]*n for _ in range(n)]
        for path in product(range(n), repeat=m+1):
            common = vertices[path[0]]
            w = 1
            for i,j in zip(path, path[1:]):
                common = common & vertices[j]
                w *= g[i][j]
            if not common:
                exact[path[0]][path[-1]] += w
            count += 1
        mobius = [[0]*n for _ in range(n)]
        for X in vertices:
            ids = [i for i,A in enumerate(vertices) if X <= A]
            p = [[int(i==j) for j in ids] for i in ids]
            sub = [[g[i][j] for j in ids] for i in ids]
            for _ in range(m):
                p = matmul(p, sub)
            for i,ii in enumerate(ids):
                for j,jj in enumerate(ids):
                    mobius[ii][jj] += (-1)**len(X)*p[i][j]
        assert exact == mobius
    return count


def cycle_test():
    v = subsets(range(3), 2)
    paths = defaultdict(list)
    for p in product(range(len(v)),repeat=4):
        if not frozenset.intersection(*(v[i] for i in p)):
            paths[p[0],p[-1]].append(p)
    count = 0
    for ps in paths.values():
        for a,b in product(ps,repeat=2):
            cycle = a+b[-2::-1]
            changes = Counter()
            for i,j in zip(cycle,cycle[1:]):
                changes.update(v[i]^v[j])
            assert all(changes[t]>=2 and changes[t]%2==0
                       for i in cycle for t in v[i])
            count += 1
    return count


def positive_test():
    A = subsets(range(9), 3)
    q = F(19,10)
    delta = 1-sum(q**(-j) for j in range(1,4))
    assert delta > 0
    x = {a:sum((q**j for j in a),F(0)) for a in A}
    raw = Counter()
    reduced = defaultdict(set)
    for a,b in product(A,repeat=2):
        if a==b:
            continue
        d=x[a]-x[b]
        assert abs(d) >= delta*q**max(a^b)
        raw[d]+=1
        reduced[d].add((a-b,b-a))
    assert raw[F(1)]>=37 and len(reduced[F(1)])==1
    return len(A)*(len(A)-1),raw[F(1)],len(reduced[F(1)])


def naf(m):
    digits = []
    while m:
        i = 0 if m%2==0 else 2-m%4
        digits.append(i)
        m=(m-i)//2
    return digits


def signed_test():
    count=0
    for length in range(1,5):
        for js in combinations(range(12),length):
            for signs in product([-1,1],repeat=length):
                m=sum(s*2**j for s,j in zip(signs,js))
                v=naf(m)
                assert sum(abs(x) for x in v)<=length
                assert all(x*y==0 for x,y in zip(v,v[1:]))
                assert sum(x*2**j for j,x in enumerate(v))==m
                count+=1
    for base in (2,3):
        words=[]
        for v in product([-1,0,1],repeat=7):
            if sum(map(abs,v))>3:
                continue
            if base==2 and any(x*y for x,y in zip(v,v[1:])):
                continue
            words.append((v,sum(x*base**i for i,x in enumerate(v))))
        for (v,x),(u,y) in combinations(words,2):
            k=max(i for i in range(len(v)) if v[i]!=u[i])
            if base==3:
                assert abs(x-y)*3**5>=base**k
            else:
                assert abs(x-y)*32>=base**k
            count+=1
    return count


def strip_test():
    # Exact rational checks for the two projected interval widths.
    count=0
    for C,W in product([1,2,5],[1,4,9]):
        for M in [1,17,200]:
            for b in [max(M,2*(W+C))+k for k in (0,1,55)]:
                lower = F(b-W,C)-1
                assert lower >= F(b,2*C)
                assert (2*M+4*b*W)/(2*lower) <= C*(2+4*W)
                count+=1
    return count


if __name__=="__main__":
    assert __debug__
    print("Direct paths, degrees zero to four:",path_test())
    print("Closed pairs of paths:",cycle_test())
    print("Positive pairs, ordinary and reduced multiplicity at one:",positive_test())
    print("Signed expansion and pair checks:",signed_test())
    print("Projected width checks:",strip_test())
    print("Finite checks only. The limiting arguments require proof.")
