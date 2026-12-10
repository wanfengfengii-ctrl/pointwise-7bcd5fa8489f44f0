from decoder import identify
from ingress import Ingress
from readings import Readings
from report import Receipt


class Cycle:
    def __init__(self, raw):
        self.readings = Readings(raw)
        self.input = Ingress()

    def settle(self, outlet):
        image = self.input.finish()
        if image is None:
            return Receipt('BAD_FRAME')
        zero = identify(image)
        if zero is None:
            return Receipt('BAD_RING')
        result = Receipt('OK', zero, self.readings.corrected(zero))
        return outlet.send(result)
