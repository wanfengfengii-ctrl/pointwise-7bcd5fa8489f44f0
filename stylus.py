from raster import pack
from ring import Ring


class Stylus:
    def __init__(self):
        self.track = []

    def mark(self, level, count):
        if level not in (0, 1) or count < 1 or count > 48 - len(self.track):
            raise ValueError('mark outside track')
        self.track.extend([level] * count)

    def eject(self):
        image = pack(self.track)
        self.track.clear()
        return Ring(image)
