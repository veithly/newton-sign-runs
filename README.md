# Newton sign runs

Find the exact sign of a polynomial on **every nonnegative integer** from
consecutive integer samples. Python 3.9+, standard library only.

Input of length d+1 specifies the unique interpolant of degree at most d
through the values at indices 0 through d. This is an interpolation tool,
not a test that a source process really follows that polynomial.

```pycon
>>> from newton_sign import sign_runs, first_nonpositive
>>> sign_runs([9, 4, 1])
[(0, 3, 1), (3, 4, 0), (4, None, 1)]
>>> first_nonpositive([7, 5])
4
>>> first_nonpositive([10, 5, 2]) is None
True

```

Each tuple is a half-open interval and a sign (-1, 0, or 1). The last stop
is None, meaning no upper bound.

The algorithm takes forward differences, recursively finds the monotone
runs, then locates sign boundaries by exponential bracketing and binary
search. It uses integer arithmetic and has no linear scan out to distant
roots. On the unbounded final run a nonconstant interpolant has a nonzero
difference of fixed sign. Since the values are integral, the search ends.
Intended for moderate degree: the recursion depth grows with the degree,
and large input values increase integer-arithmetic costs.

Run tests with `python -m unittest -q` and `python -m doctest README.md`.

MIT license.
