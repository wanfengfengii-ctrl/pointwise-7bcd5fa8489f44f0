from capture import photograph
from wire import telegram


class ScanRecord:
    def __init__(self, ring, start, direction, flips):
        self.written = photograph(ring)
        self.observed = photograph(ring, start, direction, flips)

    def packet(self):
        return telegram(self.observed)
