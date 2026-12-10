import unittest
from bench import Bench
from head import Head
from programmer import write_ring
from transport import deliver


class Ordinary(unittest.TestCase):
    def test_shift(self):
        published = []
        bench = Bench(published.append)
        for zero in ((0, 0), (1, 0), (-32, 31), (31, -32), (-7, -4)):
            expected = (18 - zero[0], -21 - zero[1])
            for cut in range(11):
                record, receipt = bench.measure(zero, (18, -21), widths=(cut,))
                self.assertEqual(len(record.written), 6)
                self.assertEqual((receipt.zero, receipt.corrected), (zero, expected))
                self.assertEqual(published.pop(), expected)
        for zero in ((32, 0), (0, -33)):
            with self.assertRaises(ValueError):
                write_ring(*zero)

    def test_bad_then_good(self):
        messages = []
        bench = Bench(messages.append)
        record, _ = bench.measure((1, 0), (20, 20))
        packet = record.packet()
        bad = [packet[:n] for n in range(10)] + [packet + b'x']
        for i in range(4):
            bad.append(packet[:i] + bytes([packet[i] ^ 1]) + packet[i+1:])
        for data in bad:
            messages.clear()
            self.assertEqual(deliver(bench.head, (20, 20), data, (1,)*11).status, 'BAD_FRAME')
            bench.head.begin((20, 20))
            for octet in packet:
                self.assertIsNone(bench.head.feed(bytes([octet])))
                self.assertEqual(messages, [])
            self.assertEqual(bench.head.end().corrected, (19, 20))
            self.assertEqual(messages, [(19, 20)])

    def test_aligned_one_flip(self):
        bench = Bench(lambda value: None)
        for i in range(48):
            _, result = bench.measure((-9, 17), (0, 0), flips=(i,))
            self.assertEqual(result.corrected, (9, -17))


class OpticalContract(unittest.TestCase):
    def setUp(self):
        from capture import photograph
        self.written = photograph(write_ring(-32, 31))
        self.messages = []
        self.head = Head(self.messages.append)

    def observe(self, start, step, flips):
        bits = ''.join(format(x, '08b') for x in self.written)
        view = [int(bits[(start + step*i) % 48]) ^ (i in flips) for i in range(48)]
        data = bytes(int(''.join(map(str, view[j:j+8])), 2) for j in range(0, 48, 8))
        return deliver(self.head, (20, 20), bytes.fromhex('52313000') + data, (3, 2, 1))

    def test_pose(self):
        for start in range(48):
            for step in (-1, 1):
                for flips in [()] + [(i,) for i in range(48)]:
                    r = self.observe(start, step, flips)
                    self.assertEqual((r.zero, r.corrected), ((-32, 31), (52, -11)))
                    self.assertEqual(self.messages, [(52, -11)])
                    self.messages.clear()

    def test_two(self):
        from itertools import combinations
        from capture import photograph
        self.written = photograph(write_ring(1, 0))
        for ij in combinations(range(48), 2):
            r = self.observe(5, -1, ij)
            self.assertEqual((r.status, r.zero, r.corrected), ('BAD_RING', None, None))
            self.assertEqual(self.messages, [])
        self.assertEqual(self.observe(1, 1, ()).corrected, (19, 20))
        self.assertEqual(self.messages, [(19, 20)])
