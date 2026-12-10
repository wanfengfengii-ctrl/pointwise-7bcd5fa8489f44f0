from offsets import pair


def identify(image):
    word = int.from_bytes(image, 'big')
    readings = [(word >> shift) & 4095 for shift in (0, 12, 24, 36)]
    number = 0
    for bit in range(12):
        votes = sum((value >> bit) & 1 for value in readings)
        if votes == 2:
            return None
        number |= int(votes > 2) << bit
    return pair(number)
