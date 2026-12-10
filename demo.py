from bench import Bench
from transport import deliver
from programmer import write_ring
from transmitter import ScanRecord


def main():
    published = []
    bench = Bench(published.append)
    ring = write_ring(1, 0)
    record = ScanRecord(ring, 0, 1, ())
    packet = record.packet()
    short = deliver(bench.head, (20, 20), packet[:-1], (2, 5))
    print(f'{short.line()} published={len(published)}')
    clean = short.status == 'BAD_FRAME' and not published
    double = ScanRecord(ring, 0, 1, (1, 25))
    refused = deliver(bench.head, (20, 20), double.packet(), (4, 5))
    print(f'{refused.line()} published={len(published)}')
    clean = clean and refused.status == 'BAD_RING' and not published
    result = deliver(bench.head, (20, 20), packet, (1,)*10)
    print(f'{result.line()} published={len(published)}')
    return int(not (clean and result.zero == (1, 0) and result.corrected == (19, 20) and published == [(19, 20)]))


if __name__ == '__main__':
    raise SystemExit(main())
