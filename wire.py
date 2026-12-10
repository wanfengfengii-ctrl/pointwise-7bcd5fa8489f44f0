HEADER = b'R1\x30\x00'


def telegram(photo):
    if len(photo) != 6:
        raise ValueError('expected one revolution')
    return HEADER + bytes(photo)


def inspect(data):
    if len(data) != 10 or data[:4] != HEADER:
        return None
    return bytes(data[4:])
