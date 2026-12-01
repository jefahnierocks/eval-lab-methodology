"""Regression controls for the repository-only two-sided sign test."""

import unittest
from fractions import Fraction
from itertools import product
from math import inf, nan

from analysis.sign_test_v2 import sign_test_v2


class SignTestV2Tests(unittest.TestCase):
    def test_enumerated_sign_sequences(self):
        for n in range(9):
            null_distribution = [sum(signs) for signs in product((-1, 1), repeat=n)]
            for wins in range(n + 1):
                losses = n - wins
                extreme = sum(abs(s) >= abs(wins - losses) for s in null_distribution)
                expected = float(Fraction(extreme, len(null_distribution)))
                self.assertEqual(
                    sign_test_v2([1] * wins + [-1] * losses + [0, -0.0]),
                    (wins, losses, 2, expected),
                )

    def test_large_balanced_and_skewed_counts(self):
        # Independent lower-tail recurrence counts configurations from zero successes.
        n = 1100
        counts = [1]
        for i in range(1, 31):
            counts.append(counts[-1] * (n - i + 1) // i)
        p = float(Fraction(2 * sum(counts), 1 << n))
        self.assertGreater(p, 0.0)
        for wins, losses in ((1070, 30), (30, 1070)):
            self.assertEqual(
                sign_test_v2([1] * wins + [-1] * losses), (wins, losses, 0, p)
            )
        self.assertEqual(sign_test_v2([1, -1] * 550), (550, 550, 0, 1.0))

    def test_binary64_rounding_boundary(self):
        for n in (1074, 1075, 1076, 1100):
            with self.subTest(n=n):
                self.assertEqual(
                    sign_test_v2([1] * n), (n, 0, 0, float(Fraction(2, 1 << n)))
                )

    def test_preserves_sign_classification(self):
        self.assertEqual(sign_test_v2([]), (0, 0, 0, 1.0))
        self.assertEqual(sign_test_v2([0, -0.0, nan]), (0, 0, 2, 1.0))
        self.assertEqual(sign_test_v2([inf, -inf, -0.0]), (1, 1, 1, 1.0))
