import unittest
from copy import deepcopy
from solution import resolve_many


class Export(unittest.TestCase):
    def test_standard(self):
        data = {"base": {"parent": None, "rules": {"a": ["1"], "b": ["3"]}},
                "east": {"parent": "base", "rules": {"a": None, "b": ["4", "4"]}}}
        self.assertEqual(resolve_many(lambda t, s: data.get(s), [("X", "east")]), [{"b": ["4", "4"]}])

    def test_read_budget_and_isolation(self):
        data = {"HQ": {"parent": None, "rules": {"a": ["1"]}},
                "A": {"parent": "HQ", "rules": {"b": []}},
                "B": {"parent": "HQ", "rules": {}}}
        before = deepcopy(data)
        calls = []

        def read(t, s):
            calls.append((t, s))
            return data.get(s)

        out = resolve_many(read, [("T", "A"), ("T", "B"), ("T", "A")])
        self.assertEqual(out, [{"a": ["1"], "b": []}, {"a": ["1"]}, {"a": ["1"], "b": []}])
        self.assertEqual(len(calls), 3)
        out[0]["a"].append("9")
        self.assertEqual(out[2]["a"], ["1"])
        self.assertEqual(data, before)

    def test_tenants_and_refresh(self):
        def read(t, s):
            return {"parent": None, "rules": {"x": [t, version]}}

        version = "1"
        keys = [("Red", "N"), ("Blue", "N")]
        self.assertEqual(resolve_many(read, keys), [{"x": ["Red", "1"]}, {"x": ["Blue", "1"]}])
        version = "2"
        self.assertEqual(resolve_many(read, keys[:1]), [{"x": ["Red", "2"]}])

    def test_invalid(self):
        data = {"bad": {"parent": "missing", "rules": {}},
                "loop": {"parent": "loop", "rules": {}},
                "ok": {"parent": None, "rules": {}}}
        self.assertEqual(resolve_many(lambda t, s: data.get(s), [("T", s) for s in data]), [None, None, {}])


if __name__ == "__main__":
    unittest.main()
