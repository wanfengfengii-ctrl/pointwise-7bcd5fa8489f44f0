class Readings:
    def __init__(self, raw):
        self.a, self.b = raw
        if type(self.a) is not int or type(self.b) is not int:
            raise ValueError('integer probe counts required')

    def corrected(self, zero):
        a, b = zero
        return self.a - a, self.b - b
