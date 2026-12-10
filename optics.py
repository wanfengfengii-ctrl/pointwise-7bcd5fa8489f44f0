class Pickup:
    def __init__(self, flips=()):
        self.flips = frozenset(flips)
        if any(not 0 <= i < 48 for i in self.flips):
            raise ValueError('invalid optical cell')

    def revolution(self, spindle):
        for ordinal in range(48):
            yield spindle.tick() ^ int(ordinal in self.flips)
