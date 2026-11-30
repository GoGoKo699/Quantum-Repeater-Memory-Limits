"""Check slot-level link joins and exposure accounting without simulation noise."""
from dataclasses import dataclass
from fractions import Fraction
from itertools import product


@dataclass
class Cycle:
    delivery: int | None
    swaps: list[int | None]
    age: int
    births: list[int | None]
    attempts: list[int]


def run_cycle(field, refresh):
    """Presample the slots, then decide attempts before each slot's flags."""
    n = len(field)
    links = {}
    births = [None] * n
    swaps = [None] * (n - 1)
    attempts = [0] * n
    age = 0
    for slot, outcomes in enumerate(zip(*field), start=1):
        active_edges = [
            edge for edge in range(n)
            if births[edge] is None or (refresh and (edge, edge + 1) in links)
        ]
        for edge in active_edges:
            attempts[edge] += 1
            if outcomes[edge]:
                # A successful spare-port attempt replaces the old elementary link.
                links[edge, edge + 1] = (slot, slot)
                births[edge] = slot

        for vertex in range(1, n):
            left = next((key for key in links if key[1] == vertex), None)
            right = next((key for key in links if key[0] == vertex), None)
            if left is None or right is None:
                continue
            assert swaps[vertex - 1] is None
            left_birth, left_inner = links.pop(left)
            right_inner, right_birth = links.pop(right)
            links[left[0], right[1]] = (left_birth, right_birth)
            age += 2 * slot - left_inner - right_inner
            swaps[vertex - 1] = slot

        if (0, n) in links:
            assert len(links) == 1
            return Cycle(slot, swaps, age, births, attempts)
    return Cycle(None, swaps, age, births, attempts)


def check_histories(n, slots):
    completed = 0
    strictly_improved = 0
    for bits in product((0, 1), repeat=n * slots):
        field = [bits[i * slots:(i + 1) * slots] for i in range(n)]
        base = run_cycle(field, refresh=False)
        fresh = run_cycle(field, refresh=True)
        first = [edge.index(1) + 1 if 1 in edge else None for edge in field]
        assert fresh.delivery == base.delivery
        assert fresh.swaps == base.swaps
        for swap, (left, right) in zip(fresh.swaps, zip(first, first[1:])):
            assert swap == (max(left, right) if None not in (left, right) else None)
        if None in first:
            assert fresh.delivery is None
            continue
        completed += 1
        assert fresh.delivery == max(first)
        degrees = [sum(0 < end < n for end in (i, i + 1)) for i in range(n)]
        savings = sum(degree * (new - old)
                      for degree, new, old in zip(degrees, fresh.births, first))
        assert base.age == sum(abs(a - b) for a, b in zip(first, first[1:]))
        assert 0 <= fresh.age == base.age - savings
        assert all(old <= new <= fresh.delivery for old, new in zip(first, fresh.births))
        assert base.attempts == first
        for edge, initial in enumerate(first):
            adjacent = [first[j] for j in (edge - 1, edge + 1) if 0 <= j < n]
            stop = max(initial, min(adjacent, default=initial))
            assert fresh.attempts[edge] == stop
        strictly_improved += fresh.age < base.age
    return completed, strictly_improved


def check_exact_means():
    """Enclose the infinite means by finite rational sums and a geometric tail."""
    cap = 256
    for q in (Fraction(1, 10), Fraction(1, 2), Fraction(4, 5), Fraction(9, 10)):
        for neighbors in (1, 2):
            s = q ** neighbors
            opens = (1 - q) * s / (1 - q * s)
            birth_gain = Fraction(0)
            attempts = Fraction(0)
            latest = Fraction(0)
            for length in range(1, cap + 1):
                mass = opens * (1 - s) * s ** (length - 1)
                # The new last slot wins on success and keeps the old index otherwise.
                latest = (1 - q) * length + q * latest
                birth_gain += mass * latest
                attempts += mass * length
            # Conditional on exceeding cap, the additional length is geometric.
            tail = opens * s ** cap * (cap + 1 / (1 - s))
            if neighbors == 1:
                exact_gain = q / ((1 - q * q) * (1 + q))
                exact_attempts = q / (1 - q * q)
            else:
                exact_gain = q * q / ((1 - q * q) * (1 + q + q * q) ** 2)
                exact_attempts = q * q / ((1 - q * q) * (1 + q + q * q))
            assert birth_gain < exact_gain < birth_gain + tail
            assert attempts + tail == exact_attempts
            assert tail < Fraction(1, 10 ** 8)

    q = Fraction(1, 2)
    mu = 2 * q / (1 - q * q)
    assert mu * (1 - q / (1 + q + q * q) ** 2) == Fraction(164, 147)


def main():
    single = check_histories(1, 4)
    double = check_histories(2, 4)
    four = check_histories(4, 4)
    assert single == (15, 0)
    assert double[0] == 225
    assert four == (50_625, 21_429)
    check_exact_means()
    print("All 65,808 slot histories preserve the first-success swap and delivery times.")
    print("Of 50,625 completed four-edge histories, 21,429 have smaller exposure.")
    print("Eight exact rational exposure and attempt comparisons passed.")


if __name__ == "__main__":
    main()
