from cycle import Cycle
from outlet import Outlet


class Head:
    def __init__(self, publish):
        self.outlet = Outlet(publish)
        self.active = None

    def begin(self, raw):
        if self.active is not None:
            raise RuntimeError('scan still open')
        self.active = Cycle(raw)

    def feed(self, fragment):
        if self.active is None:
            raise RuntimeError('no scan')
        self.active.input.append(fragment)

    def end(self):
        if self.active is None:
            raise RuntimeError('no scan')
        current, self.active = self.active, None
        return current.settle(self.outlet)
