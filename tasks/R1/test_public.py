import sqlite3
import unittest
from solution import summarize

SCHEMA = """
CREATE TABLE orders(id INTEGER PRIMARY KEY, shop INTEGER NOT NULL,
 customer INTEGER NOT NULL, placed INTEGER NOT NULL, status TEXT NOT NULL);
CREATE TABLE lines(id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders(id),
 sku TEXT NOT NULL, qty INTEGER NOT NULL, price INTEGER NOT NULL);
CREATE TABLE refunds(id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders(id),
 amount INTEGER NOT NULL, state TEXT NOT NULL);
"""


class Reports(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(SCHEMA)
        self.db.executemany("INSERT INTO orders VALUES(?,?,?,?,?)", [
            (7, 1, 10, 20, "paid"), (2, 1, 10, 20, "shipped"),
            (3, 1, 12, 29, "paid"), (4, 1, 12, 30, "paid"),
            (5, 2, 10, 20, "paid"), (6, 1, 13, 20, "cancelled"),
        ])
        self.db.executemany("INSERT INTO lines VALUES(?,?,?,?,?)", [
            (1, 7, "a", 2, 10), (2, 7, "a", 2, 10), (3, 2, "a", 1, 3),
            (4, 2, "A", 1, 5), (5, 4, "late", 1, 900),
        ])
        self.db.executemany("INSERT INTO refunds VALUES(?,?,?,?)", [
            (1, 7, 22, "ok"), (2, 7, 22, "ok"), (3, 2, 5, "pending"),
        ])

    def test_fanout_and_clipping(self):
        self.assertEqual(summarize(self.db, 1, 20, 30),
                         [(10, 2, 48, 44, 8, 2, 7), (12, 1, 0, 0, 0, 0, 3)])

    def test_no_lines(self):
        self.assertEqual(summarize(self.db, 2, 20, 21), [(10, 1, 0, 0, 0, 0, 5)])

    def test_empty(self):
        self.assertEqual(summarize(self.db, 1, 20, 20), [])

    def test_row_factory_and_repeat(self):
        self.db.row_factory = sqlite3.Row
        self.assertEqual(summarize(self.db, 1, 29, 31), [(12, 2, 900, 0, 900, 1, 4)])
        self.db.execute("UPDATE lines SET price=123 WHERE id=5")
        self.assertEqual(summarize(self.db, 1, 29, 31), [(12, 2, 123, 0, 123, 1, 4)])
        self.assertTrue(self.db.in_transaction)


if __name__ == "__main__":
    unittest.main()
