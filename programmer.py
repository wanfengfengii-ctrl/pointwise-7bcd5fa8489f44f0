from itertools import groupby
from engraver import image_for
from raster import unpack
from stylus import Stylus


def write_ring(a, b):
    image = image_for(a, b)
    pen = Stylus()
    for level, run in groupby(unpack(image)):
        pen.mark(level, sum(1 for _ in run))
    return pen.eject()
