import json
import unittest
from solution import Decoder, DecodeError


class Samples(unittest.TestCase):
    def test_empty(self):
        d = Decoder()
        self.assertEqual(d.feed(b'\n||\r\n|'), [[''], ['', '', '']])
        self.assertEqual(d.finish(), [['', '']])
        self.assertEqual(Decoder().finish(), [])

    def test_bytes(self):
        d = Decoder()
        data = '雪|"x""y\r\n|z"|a\\|b\\t\r\n'.encode()
        for b in data[:-1]:
            self.assertEqual(d.feed(bytes([b])), [])
        self.assertEqual(d.feed(data[-1:]), [['雪', 'x"y\r\n|z', 'a|b\t']])
        self.assertEqual(d.finish(), [])

    def test_branch(self):
        d = Decoder()
        self.assertEqual(d.feed(b'"a"'), [])
        s = json.loads(json.dumps(d.snapshot()))
        self.assertEqual(d.finish(), [['a']])
        self.assertEqual(Decoder.restore(s).feed(b'"b"\n'), [['a"b']])
        self.assertEqual(Decoder.restore(s).feed(b'|\n'), [['a', '']])

    def test_errors(self):
        for tail, code, offset in [(b'\\q', 'ESCAPE', 4), (b'a"', 'QUOTE', 5),
                                   (b'"a"x', 'TRAILING', 7), (b'\r!', 'CR', 4),
                                   (b'"x', 'UNCLOSED', 4), (b'\xf0', 'UTF8', 4)]:
            with self.subTest(code=code):
                d = Decoder()
                d.feed('猫|'.encode())
                with self.assertRaises(DecodeError) as e:
                    d.feed(tail)
                    d.finish()
                self.assertEqual((e.exception.code, e.exception.offset), (code, offset))


if __name__ == '__main__':
    unittest.main()
