"""Finite checks for the two-time moving cluster estimate."""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor
from random import Random


def run():
    rng = Random(9387912)
    n = 0
    for la, lb, fa, fb, t in product([1, 3, 5, 13], [1, 4, 7],
                                      [1, 3, 12, 50], [1, 4, 16],
                                      [F(1, 4), F(1, 51), F(11, 2), F(53)]):
        ha, hb = F(la, fa), F(lb, fb)
        b, spacing = hb/(2*t), lb/(2*t)
        raw = b*(1+1/(b*la))*(ha+1/spacing)
        target = ha*hb/(2*t) + ha/la + hb/lb + 2*t/(la*lb)
        assert raw == target
        m = ceil(t/(ha*la))
        a = t/m
        assert min(t, ha*la/2) <= a <= ha*la
        if t < ha*la:
            assert a == t and a/la <= ha
        n += 1
    print(n, "two-scale algebra and time subdivisions")
    n = 0
    for _ in range(60):
        k = rng.randint(1, 4)
        length = F(rng.randint(4, 60), rng.randint(1, 5))
        width = length/F(rng.randint(1, 30))
        b = F(rng.randint(1, 32), rng.randint(1, 30))
        centers = [(i+F(rng.randrange(1000), 1000))*length
                   for i in range(-7, 8) for _ in range(k)]
        dist = width+2/b
        for x in centers:
            count = sum(abs(x-y) <= dist for y in centers)
            assert count <= k*(floor(2*dist/length)+2)
            assert count <= 4*k*(1+1/(b*length))
            n += 1
    print(n, "overlap degrees at cutoff radius two")
    # Dyadic time selection using squares to keep every comparison exact.
    done = 0
    for _ in range(100):
        powers = [F(2)**rng.randint(-6, 7) for _ in range(64)]
        widths = [p/rng.randint(1, 512) for p in powers]
        b2, tests = F(0), {}
        for level in range(7):
            step = 64 >> level
            for lo in range(0, 64, step):
                terms = slice(lo, lo+step)
                x = 64*sum(h*h for h in widths[terms])/(step*step)
                y = sum(1/p for p in powers[terms])**2/(64*step)
                b2 = max(b2, min(x, y))
                tests[lo, step] = x, y
        # At a constant terminal cell, finer intervals can only increase
        # the first quantity and halve the second per generation.
        for i in range(64):
            x, y = tests[i, 1]
            while x < y:
                x, y = 2*x, y/2
                b2 = max(b2, min(x, y))
        for i in range(64):
            for level in range(7):
                step = 64 >> level
                lo = i//step*step
                x, y = tests[lo, step]
                if y <= b2:
                    break
            while y > b2:
                x, y = 2*x, y/2
            assert x <= 4*b2 or (level == 0 and x == tests[0, 64][0])
            done += 1
    print(done, "dyadic branch tests for varying spacing")


if __name__ == "__main__":
    run()
