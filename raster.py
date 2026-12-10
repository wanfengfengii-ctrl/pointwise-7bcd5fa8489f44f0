def pack(cells):
    packed = bytearray()
    value = count = 0
    for cell in cells:
        if cell not in (0, 1) or count == 48:
            raise ValueError('invalid scan')
        value = (value << 1) | cell
        count += 1
        if count % 8 == 0:
            packed.append(value)
            value = 0
    if count != 48:
        raise ValueError('incomplete scan')
    return bytes(packed)


def unpack(image):
    if len(image) != 6:
        raise ValueError('invalid ring image')
    return tuple((octet >> bit) & 1 for octet in image for bit in range(7, -1, -1))
