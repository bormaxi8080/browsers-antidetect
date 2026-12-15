import unittest

from docs.examples.interval import estimate


class IntervalTests(unittest.TestCase):
    def test_two_different_questions(self):
        interval, bounds = estimate(20, 80, 12, 8)
        self.assertEqual(tuple(round(p, 3) for p in interval), (0.168, 0.355))
        self.assertEqual(bounds, (0.2, 0.4))
        self.assertEqual(interval, estimate(20, 80, 0, 0)[0])

    def test_invalid_counts(self):
        for counts in [(0, 0, 0, 0), (12, 10, 0, 1), (4, 6, -1, 0)]:
            with self.assertRaises(ValueError):
                estimate(*counts)
