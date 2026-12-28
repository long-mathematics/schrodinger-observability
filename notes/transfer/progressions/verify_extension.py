"""Finite exact checks of the cube slicing, difference and lift identities."""
from collections import Counter
from itertools import product
from random import Random

def correlation(c):
    out = Counter()
    for (a, v), (b, w) in product(c.items(), repeat=2):
        out[a-b] += v*w
    return out

def energy(c):
    return sum(v**2 for v in correlation(c).values())

def check_cube(c):
    # Give each vertex arbitrary nonnegative weight c, so no fractional arithmetic.
    diffs = {x-y for x in c for y in c}
    sliced = sum(energy({a: c[a]*c[a-d] for a in c if a-d in c}) for d in diffs)
    total = 0
    for x,a,b,d in product(c,repeat=4):
        total += (c[x]*c[a]*c[b]*c[d]*c.get(a+b-x,0)*c.get(a+d-x,0)*
                  c.get(b+d-x,0)*c.get(a+b+d-2*x,0))
    assert total == sliced

def check_lift(A,B,rng):
    N = (1+max(A)+max(B))**2
    z = {(a,b): rng.randint(-8,8) for a,b in product(A,B)}
    c = {a+N*b:v for (a,b),v in z.items()}
    assert len(c) == len(z)
    corr = Counter()
    for ((a,b),v),((aa,bb),w) in product(z.items(),repeat=2):
        corr[a-aa,b-bb] += v*w
    assert len(corr) == len(correlation(c))
    assert sum(v*v for v in corr.values()) == energy(c)
    K = max([1]+[v for S in (A,B)
                  for d,v in correlation(dict.fromkeys(S,1)).items() if d])
    m = sum(v*v for v in c.values())
    assert energy(c) <= (1+K)**2*m*m
    q = m*m-sum(v**4 for v in c.values())
    assert energy(c)-m*m <= (2+1+K)**2*q

if __name__ == '__main__':
    rng = Random(245711)
    for n in range(120):
        A,B = [sorted({0,*rng.sample(range(1,15),rng.randrange(7))}) for _ in range(2)]
        check_cube({a:rng.randint(1,5) for a in A})
        check_lift(A,B,rng)
    print("120 exact cube and projected fourth-moment tests passed")

