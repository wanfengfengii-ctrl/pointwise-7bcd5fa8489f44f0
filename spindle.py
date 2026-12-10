class Spindle:
    def __init__(self, ring, start=0, direction=1):
        if not 0 <= start < 48 or direction not in (-1, 1):
            raise ValueError('invalid mount')
        self.ring = ring
        self.position = start
        self.step = direction

    def tick(self):
        level = self.ring.reflectance(self.position)
        self.position = (self.position + self.step) % 48
        return level
