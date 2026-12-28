"""Exact checks of the frequency and mass identities in fast-clocks.md."""
from fractions import Fraction as F
from random import Random


def split_loss(rows):
    target = F(0)
    for k, row in rows.items():
        q = sum(a * a for a in row.values())
        target += q * q - sum(a ** 4 for a in row.values())
    return target


def check_chords(rows, gap):
    target = split_loss(rows)
    by_chord = {}
    for k, row in rows.items():
        for i, a in row.items():
            for l, b in row.items():
                if i == l:
                    continue
                key = i - l, -(i - l) * (gap * (i + l) + 2 * k)
                assert key not in by_chord
                by_chord[key] = a * b
    assert sum(a * a for a in by_chord.values()) == target
    return len(by_chord)


def check_grid(rows, gap, rng):
    B, X = F(rng.randrange(73), 73), F(rng.randrange(89), 89)
    t, x = (rng.randrange(gap) + B) / gap, (rng.randrange(gap) + X) / gap
    count = 0
    for k, row in rows.items():
        for i in row:
            n = k + i * gap
            direct = n * x - n * n * t
            old = k * x - k * k * t
            fast = i * X - (gap * i * i + 2 * k * i) * B
            assert (direct - old - fast).denominator == 1
            count += 1
    return count


def check_trees(rng):
    count = 0
    for variant in range(60):
        weights = [F(1)]
        cutoffs = [F(1, 2 ** p) for p in (1, 2, 3, 5, 9, 17)]
        debit = dict.fromkeys(cutoffs, F(0))
        initial = F(1)
        for _ in range(160):
            pos = rng.randrange(len(weights)) if variant % 2 else weights.index(max(weights))
            q = weights.pop(pos)
            ratios = [rng.randrange(1, 129) for _ in range(rng.randrange(2, 6))]
            children = [q * a / sum(ratios) for a in ratios]
            weights.extend(children)
            loss = q * q - sum(c * c for c in children)
            v = 1 - max(children) / q
            assert q * q * v <= loss <= q * q
            initial -= loss
            for s in cutoffs:
                if q <= s:
                    debit[s] += loss
            count += 1
        assert sum(weights) == 1 and sum(w * w for w in weights) == initial
        assert all(debit[s] <= s for s in cutoffs)
    return count


def alias_check():
    count = 0
    for n in (5, 13, 31):
        length = n * n
        speed = n ** 3
        gap = speed ** 2
        for j in range(length):
            for m in (1, 2, n):
                t = (j + F(3, 7)) / length / gap + F(25, gap)
                phase = F(j * m * m, length) - (m * speed) ** 2 * t
                assert (phase + F(3 * m * m, 7 * length)).denominator == 1
                count += 1
    return count


def main():
    rng = Random(7948501)
    terms = chords = 0
    for step in range(125):
        width = rng.randrange(2, 20)
        gap = width + 1 if step % 2 else 4 * width * width
        labels = list(range(-3, 5)) + [10 ** 7 + step]
        rows = {k: {i: F(rng.randrange(-13, 14), 19) for i in labels}
                for k in range(-5, width - 4)}
        terms += check_grid(rows, gap, rng)
        chords += check_chords(rows, gap)
    print(f"{terms} phase identities on shifted grids")
    print(f"{chords} nonconstant ordered terms, exact variance matched")
    print(f"{check_trees(rng)} mass splits, six stopped loss bounds per tree")
    print(f"{alias_check()} phase resets at the square-step obstruction")


if __name__ == "__main__":
    main()
