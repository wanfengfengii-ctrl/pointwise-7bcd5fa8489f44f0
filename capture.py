from optics import Pickup
from raster import pack
from spindle import Spindle


def photograph(ring, start=0, direction=1, flips=()):
    mount = Spindle(ring, start, direction)
    return pack(Pickup(flips).revolution(mount))
