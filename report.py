class Receipt:
    __slots__ = ('status', 'zero', 'corrected')

    def __init__(self, status, zero=None, corrected=None):
        self.status = status
        self.zero = zero
        self.corrected = corrected

    def line(self):
        if self.status != 'OK':
            return self.status
        return f'OK zero={self.zero} corrected={self.corrected}'
