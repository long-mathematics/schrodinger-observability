"""Finite diagnostics for all-stripes.md. Python 3.10+, NumPy."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt
from random import Random
import numpy as np


DELTA = F(1, 64)
TV_FLOOR = (DELTA/4)**2*(1-DELTA/2)/4
GAIN = TV_FLOOR**2  # Pinsker in natural units, then factor 1/2.


def width(a):
    keys = sorted(a)
    lo = hi = None
    accum = 0
    for k in keys:
        accum += a[k]
        if accum*4 >= DELTA*a.total() and lo is None:
            lo = k
        if accum*4 >= (4-DELTA)*a.total() and hi is None:
            hi = k
    return hi-lo


def law_sum(a, b, sign=1):
    c = Counter()
    for k, mass in a.items():
        for l, weight in b.items():
            c[k+sign*l] += mass*weight
    return c


def entropy(a):
    total = a.total()
    return sum((v/total)*log(total/v) for v in a.values() if v)


def test_discrete():
    rng = Random(64232)
    laws = [Counter({0: 1}), Counter({-6: 63, 9: 1}),
            Counter({0: 254, 1: 1, -1: 1}), Counter({0: 1, 90: 255})]
    for _ in range(59):
        vals = rng.sample(range(-71, 89), rng.randint(2, 9))
        laws.append(Counter({k: rng.randint(1, 40) for k in vals}))
    checked = 0
    for left, right in product(laws, repeat=2):
        a, b = sorted([left, right], key=width)
        if all(max(z.values()) > (1-DELTA)*z.total() for z in (a, b)):
            continue
        assert width(b) > 0
        c = law_sum(a, b)
        d = law_sum(a, b, -1)
        # Exact mean total variation conditional on the wider summand.
        tv = 0
        for j, v in b.items():
            tv += v*sum(abs(a[k-j]*b.total()-m) for k, m in c.items())
        assert F(tv, 2*b.total()*c.total()) >= TV_FLOOR
        assert (entropy(c)+entropy(d)-entropy(a)-entropy(b))/2 >= GAIN
        checked += 1
    print(checked, "integer law pairs with the entropy gain and exact TV check")


def test_rounding():
    # A bound for the entropy cost with gamma=1/1000.
    gamma = 0.001
    prob = 4*exp(-0.5/(8*5*gamma)**2)
    assert prob*(1+log(2/prob)) < float(GAIN*DELTA/2)
    checked = 0
    for i, j, x, y, sg in product(range(-3, 4), range(-3, 4),
                                  range(-27, 28, 3), range(-27, 28, 3),
                                  [-1, 1]):
        a = F(i)+F(x, 200)
        b = F(j)+F(y, 200)
        assert round(a)+sg*round(b) == round(a+sg*b)
        checked += 1
    print(checked, "exact sum/difference recovery tests and a Gaussian tail bound")


def smooth_entropy(a, sigma, step):
    # Differential entropy of a finite discrete Gaussian mixture in dimension 1.
    start = min(a)-11*sigma
    end = max(a)+11*sigma
    x = np.arange(start, end, step)
    v = sum(w*np.exp(-0.5*((x-k)/sigma)**2) for k, w in a.items())
    v /= sqrt(2*np.pi)*sigma*a.total()
    assert abs(step*v.sum()-1) < 2e-10
    v = v[v > 0]
    return float(-step*np.sum(v*np.log(v)))


def test_gaussian():
    checked = 0
    for a in [Counter({0: 1}), Counter({2: 1, 3: 1}),
              Counter({0: 4, 1: 1, 4: 3}), Counter(range(-4, 5)),
              Counter({-17: 7, -4: 3, 0: 7, 5: 1, 9: 3})]:
        c = law_sum(a, a)
        d = law_sum(a, a, -1)
        prev = 0.0
        for width in [32, 8, 2, 1, 0.5, 0.25, 0.1, 0.05]:
            results = []
            for refinement in [24, 37]:
                step = width/refinement
                h0 = smooth_entropy(a, width, step)
                h1 = smooth_entropy(c, sqrt(2)*width, step)-log(2)/2
                h2 = smooth_entropy(d, sqrt(2)*width, step)-log(2)/2
                results.append((h1+h2)/2-h0)
            assert abs(results[0]-results[1]) < 1e-8
            assert results[0] >= prev-1e-8
            prev = results[0]
            checked += 1
        assert abs(prev-((entropy(c)+entropy(d))/2-entropy(a))) < 1e-7
    print(checked, "Gaussian-smoothed entropy comparisons on two grids")


def test_count():
    # Verify the counting operation on logarithmic grids with gaps.
    rng = Random(22865)
    count = 0
    for log_bound in range(1, 65):
        step = 11*log_bound
        for _ in range(32):
            vals = sorted(set(rng.sample(range(100000), rng.randint(1, 320))))
            kept = []
            for t in vals:
                if not kept or t >= kept[-1]+step:
                    kept.append(t)
            assert len(vals) <= step*len(kept)
            assert all(v-u >= step for u, v in zip(kept, kept[1:]))
            count += 1
    print(count, "dyadic selection and counting tests")


if __name__ == "__main__":
    test_discrete()
    test_rounding()
    test_gaussian()
    test_count()
