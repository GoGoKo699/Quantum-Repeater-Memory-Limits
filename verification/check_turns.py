#!/usr/bin/env python3
"""Finite witnesses for directional histories, stored segments and overlapping jobs.

Use python verification/check_turns.py at the repository root. Only the
standard library is needed. All probability checks use exact fractions.
Decimal threshold displays are ordinary floating-point evaluations.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, groupby, product
from math import asinh, comb, exp, log, log2, sqrt
import sys


@lru_cache(None)
def strings(n):
    return tuple(product((0, 1), repeat=n))


def increments(v):
    return tuple(y - x for x, y in zip(v, v[1:]))


def runs_of_times(v):
    """Attach leading ties to the first nonzero step and later ties to their left."""
    diff = increments(v)
    sign = next((1 if x > 0 else -1 for x in diff if x), 1)
    tagged = []
    for x in diff:
        if x:
            sign = 1 if x > 0 else -1
        tagged.append((sign, abs(x)))
    for sign, part in groupby(tagged, key=lambda pair: pair[0]):
        distances = [value for _, value in part]
        yield sign, len(distances), sum(distances)


def check_witness(v, rows):
    """Check each greedy run from its prescribed start on the actual source field."""
    e = 0
    start = v[0]
    runs = list(runs_of_times(v))
    for sign, length, distance in runs:
        pos = start
        for _ in range(length):
            e += 1
            options = [sign * (t - pos) for t in rows[e] if sign * (t - pos) >= 0]
            assert options
            pos += sign * min(options)
        assert abs(pos - start) <= distance
        start += sign * distance
        assert start == v[e]
    return len(runs) - 1


def check_profiles():
    n, horizon = 4, 3
    counts = Counter()
    starts = 0
    for field in strings(n * horizon):
        rows = [tuple(t for t in range(horizon) if field[i*horizon+t]) for i in range(n)]
        for start in rows[0]:
            profiles = list(product([start], *rows[1:]))
            if not profiles:
                continue
            starts += 1
            for v in profiles:
                counts[check_witness(v, rows)] += 1

            def objective(v):
                distances = tuple(map(abs, increments(v)))
                return sum(distances), distances

            best = min(profiles, key=objective)
            forced = set()
            for i, (u, v) in enumerate(zip(best, best[1:]), 1):
                direction = 1 if v > u else -1
                forced.update((i, t) for t in range(u, v, direction))
            assert len(forced) == objective(best)[0]
            assert all(t not in rows[i] for i, t in forced)

            # Independent check of the minimum time among all nondecreasing paths.
            t = start
            for row in rows[1:]:
                t = min((v for v in row if v >= t), default=horizon)
            assert t == min((v[-1] for v in profiles if min(increments(v)) >= 0),
                            default=horizon)
    assert counts == {0: 6912, 1: 9728, 2: 4096}
    assert sum(counts.values()) == horizon**n * 2**(n*(horizon-1))
    assert starts == 4116
    print("4096 fields,", starts, "feasible starts, counts by turns", dict(counts))

    # For two edges and a prescribed start in the first of two slots, an
    # alternative that requires two failures per step gives a false upper bound.
    p = F(3, 4)
    q = 1 - p
    prob = sum(p**sum(bits) * q**(4-sum(bits)) for bits in strings(4)
               if bits[0] and (bits[2] or bits[3]))
    assert prob == F(45, 64) > p**2 * (1 + 2*q*q) == F(81, 128)
    print("Two failures per step rejected, 45/64 exceeds 81/128")


def swapped_runs(old):
    """Each half-open interval represents one intact stored link."""
    links = []
    for i, success in enumerate(old):
        if success:
            if i and old[i-1]:
                links[-1][1] += 1
            else:
                links.append([i, i+1])
    return links


def process_slot(old, now, d, coins):
    """Build actual ancestral intervals and add the ages of both stored ends."""
    n = len(now)
    links = swapped_runs(old)
    x = 0
    used = []
    while x < n:
        j = next((i for i in range(x, n) if not now[i]), n)
        eligible = [(a, b) for a, b in links if a <= j < b and
                    (b-j >= d or (b == n and all(coins[:d-(b-j)])))]
        if not eligible:
            used.extend((i, i+1, 0) for i in range(x, j))
            x = j
            break
        assert len(eligible) == 1
        a, b = eligible[0]
        assert x < a <= j
        used.extend((i, i+1, 0) for i in range(x, a))
        used.append((a, b, -1))
        x = b
    assert [i for a, b, _ in used for i in range(a, b)] == list(range(x))
    exposure = sum(-2 * t for _, _, t in used) + (x < n)
    return now[x:], exposure


def expected_from_flags(bound, d):
    """Solve a finite system for p=1/2 using full raw rows, one slot at a time."""
    values = {}
    for n in range(1, bound+1):
        partial = {}
        for tail in strings(n-1):
            old = (0,) + tail
            total = F(0)
            # Condition on a successful first fresh edge. This guarantees progress.
            for fresh in strings(n-1):
                for coins in strings(d-1):
                    rest, age = process_slot(old, (1,) + fresh, d, coins)
                    total += age + (values[rest] if rest else 0)
            partial[old] = total / 2**(n+d-2)
        # On first-edge failure the new old suffix is uniform. If its
        # mean cost is m, then m = (1+m)/2 + mean(partial)/2.
        mean = sum(partial.values()) / len(partial) + 1
        for old, value in partial.items():
            values[old] = (value + 1 + mean) / 2
        assert sum(values[x] for x in partial) / len(partial) == mean
        yield mean


@lru_cache(None)
def renewal(n, d):
    """Separate calculation from unbounded iid decision increments at p=1/2."""
    if n == 0:
        return F(0)
    total = F(1, 2)  # J=0 forces a wait, with continuation moved to the left.
    for j in range(1, n):
        rem = n-j
        val = (1-F(1, 2**d)) * (1+renewal(rem, d))
        for r in range(d, rem):
            val += F(1, 2**(r+1)) * (2+renewal(rem-r, d))
        val += F(2, 2**max(d, rem))  # old segment reaches the boundary
        total += val * F(1, 2**(j+1))
    return 2 * total


def check_segments():
    costs = list(expected_from_flags(8, 2))
    assert costs == [renewal(n, 2) for n in range(1, 9)]
    assert costs[3] == F(237, 64) and costs[7] == F(1828509, 262144)
    assert all(v <= F(9, 11)*(n+4) for n, v in enumerate(costs, 1))
    print("Costs from stored runs and renewal agree through eight edges")
    print("B=4 gives", costs[3], "and B=8 gives", costs[7])
    # A run overlaps the fresh prefix. Using only the part after the
    # failure would require splitting a previously swapped segment.
    rest, age = process_slot((0, 1, 1, 1, 0), (1, 1, 0, 0, 1), 2, (0,))
    assert not rest and age == 2


def check_pipeline():
    """Compare service clocks and every directed lattice path on a small grid."""
    m, k, supply = 3, 3, 6
    paths = list(combinations(range(m+k-2), m-1))
    assert len(paths) == comb(m+k-2, k-1)
    count = 0
    for grid in product(range(3), repeat=m*k):
        count += 1
        # Process packets in order through each group.
        arrival = [supply]*k
        for i in range(m):
            previous = 0
            for j in range(k):
                start = max(arrival[j], previous+2)
                assert start-1 > previous
                previous = start + grid[i*k+j]
                arrival[j] = previous

        def path_sum(downs):
            i = j = 0
            value = grid[0]
            for step in range(m+k-2):
                if step in downs:
                    i += 1
                else:
                    j += 1
                value += grid[i*k+j]
            return value

        assert arrival[-1] == supply + 2*(k-1) + max(map(path_sum, paths))
    print("Service times and path expansion agree on", count, "grids")


def check_constants():
    p = q = 0.5
    lo, hi = 0., 2*q/(1-q*q)
    for _ in range(60):
        c = (lo+hi)/2
        if log(p)+asinh(c)+c*asinh(1/c)+c*log(q) > 0:
            hi = c
        else:
            lo = c
    assert 0.29588675 < lo/log(3) < 0.29588676
    thresholds = lo/log(3), 9/(11*log(3)), 1/log(3)
    assert thresholds[1] < 0.8 < thresholds[2]
    print("Lifetime coefficients at p=1/2", *thresholds)
    # Wootters' two-qubit formula for a one-interval exposure at tau=1.
    concurrence = (3*exp(-1)-1)/2
    w = (1-sqrt(1-concurrence**2))/2
    entropy = -w*log2(w)-(1-w)*log2(1-w)
    bound = (1+18*q*entropy)*p**10
    assert 0.00104730555 < bound < 0.00104730556
    print("Ten-edge minimum-variation bound", bound)


if __name__ == "__main__":
    if sys.flags.optimize:
        raise SystemExit("Run with assertions enabled.")
    check_profiles()
    check_segments()
    check_pipeline()
    check_constants()
