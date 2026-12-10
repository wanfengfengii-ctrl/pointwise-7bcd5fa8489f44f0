from wire import inspect


class Ingress:
    def __init__(self):
        self.data = bytearray()
        self.overflow = False

    def append(self, fragment):
        if len(fragment) > 10 - len(self.data):
            self.overflow = True
        elif not self.overflow:
            self.data.extend(fragment)

    def finish(self):
        return None if self.overflow else inspect(self.data)
