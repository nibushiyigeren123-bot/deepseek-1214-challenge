import unittest
from solution import apply


class Examples(unittest.TestCase):
    def setUp(self):
        self.stock, self.orders, self.receipts = {'x': 4, 'y': 2}, {}, {}
        self.tables = self.stock, self.orders, self.receipts
        self.hold = ('hold', 'A', (('y', 1), ('x', 1), ('x', 3)))

    def test_merge(self):
        self.assertEqual(apply(*self.tables, 'a', (self.hold,)), ('OK', -1))
        self.assertEqual(self.stock, {'x': 0, 'y': 1})
        self.assertEqual(self.orders, {'A': (('x', 4), ('y', 1))})
        self.assertEqual(self.receipts, {'a': (self.hold,)})

    def test_rollback_retry(self):
        before = tuple(t.copy() for t in self.tables)
        events = (self.hold, ('hold', 'B', (('x', 1),)))
        self.assertEqual(apply(*self.tables, 'a', events), ('SHORT', 1))
        self.assertEqual(self.tables, before)
        self.assertEqual(apply(*self.tables, 'a', ()), ('OK', -1))
        self.assertEqual(apply(*self.tables, 'a', ()), ('REPLAY', -1))
        self.assertEqual(apply(*self.tables, 'a', events), ('CONFLICT', -1))

    def test_reuse(self):
        events = (self.hold, ('cancel', 'A'), self.hold, ('ship', 'A'))
        self.assertEqual(apply(*self.tables, 'a', events), ('OK', -1))
        self.assertEqual(self.orders, {})
        self.assertEqual(self.stock, {'x': 0, 'y': 1})
        self.assertEqual(apply(*self.tables, 'a', events), ('REPLAY', -1))

    def test_priority(self):
        event = ('hold', 'A', (('z', 3), ('x', 0)))
        self.assertEqual(apply(*self.tables, 'a', (event,)), ('INVALID', 0))
        self.assertEqual(apply(*self.tables, 'a', (self.hold, event)), ('EXISTS', 1))


if __name__ == '__main__':
    unittest.main()
