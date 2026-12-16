import unittest
from itertools import product
from newton_sign import first_nonpositive, sign_runs


class Tests(unittest.TestCase):
    def test_constants(self):
        for v in (-3, 0, 10):
            self.assertEqual(sign_runs([v] * 4), [(0, None, (v > 0) - (v < 0))])

    def test_all_short_samples(self):
        for seq in product(range(-2, 3), repeat=5):
            a = list(seq)
            while len(a) < 50:
                v, w, x, y, z = a[-5:]
                a.append(v - 5*w + 10*x - 10*y + 5*z)
            runs = sign_runs(iter(seq))
            self.assertEqual(runs[0][0], 0)
            self.assertIsNone(runs[-1][1])
            for left, right in zip(runs, runs[1:]):
                self.assertEqual(left[1], right[0])
                self.assertNotEqual(left[2], right[2])
                self.assertLess(left[0], left[1])
            for i, v in enumerate(a):
                k = next(s for l, r, s in runs if l <= i and (r is None or i < r))
                self.assertEqual(k, (v > 0) - (v < 0))

    def test_large_root(self):
        t = 10**80
        vals = [(i-t)**2 for i in range(3)]
        self.assertEqual(sign_runs(vals), [(0,t,1), (t,t+1,0), (t+1,None,1)])
        self.assertEqual(first_nonpositive(vals), t)
        self.assertIsNone(first_nonpositive([v+1 for v in vals]))

    def test_sign_change_without_integer_zero(self):
        self.assertEqual(sign_runs([7, 5]), [(0,4,1), (4,None,-1)])
        self.assertEqual(sign_runs([1,0,0,0,-1]), [(0,1,1), (1,4,0), (4,None,-1)])

    def test_validation(self):
        with self.assertRaises(ValueError):
            sign_runs([])
        for vals in ([0.5], [True], [1, None]):
            with self.assertRaises(TypeError):
                sign_runs(vals)


if __name__ == "__main__":
    unittest.main()
