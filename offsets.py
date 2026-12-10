def index(a, b):
    for value in (a, b):
        if type(value) is not int or not -32 <= value <= 31:
            raise ValueError('offset outside probe range')
    return (b & 63) << 6 | (a & 63)


def signed(field):
    return field - 64 if field >= 32 else field


def pair(number):
    return signed(number & 63), signed(number >> 6 & 63)
