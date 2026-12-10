from head import Head
from programmer import write_ring
from transmitter import ScanRecord
from transport import deliver


class Bench:
    def __init__(self, publish):
        self.head = Head(publish)

    def measure(self, zero, raw, start=0, direction=1, flips=(), widths=()):
        ring = write_ring(*zero)
        record = ScanRecord(ring, start, direction, flips)
        receipt = deliver(self.head, raw, record.packet(), widths)
        return record, receipt
