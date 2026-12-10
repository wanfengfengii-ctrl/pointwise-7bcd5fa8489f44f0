from raster import unpack


class Ring:
    def __init__(self, image):
        self._cells = unpack(image)

    def reflectance(self, position):
        if not 0 <= position < 48:
            raise IndexError(position)
        return self._cells[position]
