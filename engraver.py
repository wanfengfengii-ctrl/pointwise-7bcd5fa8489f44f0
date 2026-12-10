from offsets import index


def image_for(a, b):
    field = index(a, b)
    pattern = 0
    for _ in range(4):
        pattern = (pattern << 12) | field
    return pattern.to_bytes(6, 'big')
