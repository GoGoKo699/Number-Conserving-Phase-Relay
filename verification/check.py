"""Finite checks for charge-conserving sign readout. No external packages."""
from collections import defaultdict
from itertools import product
from math import cos, pi, prod, sin, sqrt


def close(x, y):
    assert abs(x - y) < 1e-11, (x, y)


def coefficient(j, r):
    return sqrt(2 / (r + 2)) * sin(pi * (j + 1) / (r + 2))


def column(a, b, left_cap, right_cap):
    """One Walsh column, including the neutral-bit padding rows."""
    t = a + b
    low, high = max(0, t - right_cap), min(t, left_cap)
    d = high - low + 1
    h = 1 << (d - 1).bit_length()
    assert d <= h <= 2 * d and low <= a <= high
    k = a - low
    return [((t, row), (-1) ** (row & k).bit_count() / sqrt(h))
            for row in range(h)]


def output(r, links, sign):
    """Sum signed amplitudes directly, without matching branch totals."""
    amplitudes = defaultdict(float)
    for js in product(range(r + 1), repeat=links):
        weight = prod(coefficient(j, r) for j in js) / sqrt(2)
        for s, phase in [(1, 1), (0, sign)]:
            cols = [column(s, js[0], 1, r)]
            cols.extend(column(r - j, k, r, r) for j, k in zip(js, js[1:]))
            cols.append(column(r - js[-1], 1 - s, r, 1))
            for outcome in product(*cols):
                record, factors = zip(*outcome)
                amplitudes[record] += phase * weight * prod(factors)
    law = {key: a * a for key, a in amplitudes.items()}
    close(sum(law.values()), 1)
    return law


def verify_readout():
    for r, k in product(range(1, 5), range(1, 4)):
        plus, minus = output(r, k, 1), output(r, k, -1)
        assert plus.keys() == minus.keys()
        delta = defaultdict(float)
        for word in plus:
            delta[tuple(t for t, row in word)] += plus[word] - minus[word]
        close(sum(abs(x) for x in delta.values()), 0)
        v = sum(abs(plus[y] - minus[y]) for y in plus) / 2
        close(v, cos(pi / (r + 2)) ** k)
        if (r, k) == (1, 2):
            close(v, 1/4)
            print(f"Two one-particle links give visibility {v:.6f}")


def apply_gate(state, i, theta):
    """Rotate the 01 and 10 basis words on zero-based sites i, i+1."""
    dst = defaultdict(float)
    mask = 3 << i
    for word, amp in state.items():
        pair = (word & mask) >> i
        if pair in (1, 2):
            dst[word] += cos(theta) * amp
            dst[word ^ mask] += (1 if pair == 1 else -1) * sin(theta) * amp
        else:
            dst[word] += amp
    return dst


def prefix(word, j):
    return (word & ((1 << j) - 1)).bit_count()


def increments(initial, state, cuts, budget):
    hist = defaultdict(float)
    for word, a in state.items():
        assert word.bit_count() == initial.bit_count()
        inc = tuple(prefix(word, j) - prefix(initial, j) for j in cuts)
        for j, z in zip(cuts, inc):
            x = prefix(initial, j)
            assert prefix(initial, j - budget) - x <= z
            assert z <= prefix(initial, j + budget) - x
        hist[inc] += a * a
    close(sum(hist.values()), 1)
    return hist


def factor_error(hist):
    first, second = defaultdict(float), defaultdict(float)
    for (a, b), p in hist.items():
        first[a] += p
        second[b] += p
    return max(abs(hist.get((i, j), 0) - first[i] * second[j])
               for i, j in product(first, second))


def verify_cuts():
    n, budget = 20, 4
    laws = []
    for endpoint in (0, n - 1):
        initial = (1 << endpoint) + sum(1 << i for i in range(2, n-1, 2))
        state = {initial: 1.0}
        for layer in (0, 1):
            for i in range(layer, n-1, 2):
                state = apply_gate(state, i, 0.35 + 0.02 * i)
        hist = increments(initial, state, (5, 13), budget)
        close(factor_error(hist), 0)
        laws.append(hist)
        assert factor_error(increments(initial, state, (5, 6), budget)) > 0.01
    close(sum(abs(laws[0].get(k, 0) - laws[1].get(k, 0))
              for k in laws[0].keys() | laws[1].keys()), 0)


def verify_layout():
    for budget in range(24, 121):
        b = budget // 12
        for n in range(16 * budget, 16 * budget + 2 * b):
            k, gap = divmod(n - 2, 2 * b)
            cuts = range(budget + 1, n - budget, 2 * budget)
            assert len(cuts) >= n / (4 * budget)
            assert cuts[0] - budget + 1 >= 2 and cuts[-1] + budget < n
            assert 2 * b + max(2 * b, b + gap + 1) <= budget
            assert k <= 12 * n / budget
            for m in [k, 2 * k, n // 2]:
                r = min(b, m // k)
                assert 1 <= r <= b and r * k <= m
                assert r >= min(budget / 24, m / (2 * k))
                overlap = sum(coefficient(j, r) * coefficient(j+1, r)
                              for j in range(r))
                close(overlap, cos(pi / (r + 2)))


if __name__ == "__main__":
    verify_readout()
    verify_cuts()
    verify_layout()
    print("Walsh readout, prefix increments and interval widths verified")
