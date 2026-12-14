import unittest
from solution import settle


class Billing(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(settle([], 5, -2, -2, 10), (0, []))
        self.assertEqual(settle([], 5, -2, 1, 10), (1, [(-2, 1, None, 10, 1)]))

    def test_retroactive(self):
        rows = [('a', 7, 0, None), ('a', 4, 2, (1, 3, -9, 120)),
                ('a', 4, 1, (0, 5, 3, 0)), ('a', 9, 0, (0, 6, 1, 0))]
        self.assertEqual(settle(rows, 4, 0, 4, 60),
                         (6, [(0, 1, None, 60, 1), (1, 3, 'a', 120, 4), (3, 4, None, 60, 1)]))
        self.assertEqual(settle(rows, 7, 0, 4, 60), (4, [(0, 4, None, 60, 4)]))
        self.assertEqual(settle(rows, 9, 0, 4, 60), (0, [(0, 4, 'a', 0, 0)]))

    def test_round_after_merge(self):
        rows = [('A', 1, 0, (-5, 2, 4, 30)), ('B', 1, 7, (1, 3, 4, 30))]
        self.assertEqual(settle(rows, 1, 0, 3, 60),
                         (2, [(0, 2, 'A', 30, 1), (2, 3, 'B', 30, 1)]))

    def test_resume(self):
        rows = [('z', 2, 0, (1, 2, 0, 0)), ('a', 1, 6, (-1, 4, 0, 60))]
        self.assertEqual(settle(rows, 2, 0, 3, 0),
                         (2, [(0, 1, 'a', 60, 1), (1, 2, 'z', 0, 0), (2, 3, 'a', 60, 1)]))


if __name__ == '__main__':
    unittest.main()
