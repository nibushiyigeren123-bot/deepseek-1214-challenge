import unittest
from copy import deepcopy
from solution import schedule


class ScheduleTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(schedule([], 2), [])

    def test_skip_blocked(self):
        jobs = [
            ("x", 5, 9, 1, ["A"], []),
            ("y", 3, 8, 2, ["A", "B"], []),
            ("z", 6, 7, 1, ["B"], []),
            ("w", 4, 6, 1, [], []),
        ]
        original = deepcopy(jobs)
        self.assertEqual(schedule(jobs, 3), [
            ("x", 0, 5, (0,)), ("z", 0, 6, (1,)),
            ("w", 0, 4, (2,)), ("y", 6, 9, (0, 1)),
        ])
        self.assertEqual(jobs, original)

    def test_release_batch(self):
        jobs = [
            ("beta", 2, -4, 2, [], []),
            ("alpha", 2, -4, 1, [], []),
            ("next", 1, 0, 1, [], ["alpha"]),
            ("join", 3, 4, 3, [], ["alpha", "beta"]),
        ]
        self.assertEqual(schedule(jobs, 3), [
            ("alpha", 0, 2, (0,)), ("beta", 0, 2, (1, 2)),
            ("join", 2, 5, (0, 1, 2)), ("next", 5, 6, (0,)),
        ])

    def test_holes(self):
        jobs = [(s, d, 2, 1, [], []) for s, d in zip("abc", [1, 7, 1])]
        jobs.append(("d", 1, 1, 2, [], []))
        self.assertEqual(schedule(jobs, 3)[-1], ("d", 1, 2, (0, 2)))

    def test_bad_dependencies(self):
        for dep in ("missing", "b"):
            with self.subTest(dep=dep), self.assertRaises(ValueError):
                schedule([("a", 1, 0, 1, [], []), ("b", 2, 1, 1, [], [dep])], 2)


if __name__ == "__main__":
    unittest.main()
