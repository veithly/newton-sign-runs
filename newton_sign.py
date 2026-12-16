"""Exact integer sign runs of polynomials given by consecutive values."""

from math import comb


def _jet(samples):
    row = tuple(samples)
    if not row:
        raise ValueError("provide at least one integer")
    if any(type(x) is not int for x in row):
        raise TypeError("all samples must be integers")
    jet = []
    while row:
        jet.append(row[0])
        row = tuple(b - a for a, b in zip(row, row[1:]))
    while len(jet) > 1 and jet[-1] == 0:
        jet.pop()
    return tuple(jet)


def _at(jet, n):
    return sum(x * comb(n, j) for j, x in enumerate(jet))


def _sign(x):
    return (x > 0) - (x < 0)


def _edge(jet, lo, hi, direction, threshold):
    """First i in [lo, hi) where direction * value(i) >= threshold."""
    def done(i):
        return direction * _at(jet, i) >= threshold

    if done(lo):
        return lo
    if hi is None:
        # The final run has nonzero difference of fixed sign, hence divergence.
        hi = lo + 1
        while not done(hi):
            hi = lo + 2 * (hi - lo)
    elif not done(hi - 1):
        return hi
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if done(mid):
            hi = mid
        else:
            lo = mid
    return hi


def _runs(jet):
    if len(jet) == 1:
        return [(0, None, _sign(jet[0]))]
    out = []

    def append(start, end, sign):
        if start == end:
            return
        if out and out[-1][2] == sign:
            out[-1] = out[-1][0], end, sign
        else:
            out.append((start, end, sign))

    for start, end, direction in _runs(jet[1:]):
        if direction == 0:
            append(start, end, _sign(_at(jet, start)))
        else:
            z = _edge(jet, start, end, direction, 0)
            positive = _edge(jet, start, end, direction, 1)
            append(start, z, -direction)
            append(z, positive, 0)
            append(positive, end, direction)
    return out


def sign_runs(samples):
    """Return maximal (start, stop, sign) intervals; None denotes infinity.

    For exactly d+1 inputs this considers the unique polynomial of degree
    at most d taking these values at 0, ..., d. The domain is nonnegative
    integers, not the real line. Results are half-open intervals.
    """
    return _runs(_jet(samples))


def first_nonpositive(samples):
    """First nonnegative integer at which the interpolant is <= 0, or None."""
    return next((lo for lo, _, sign in sign_runs(samples) if sign <= 0), None)
