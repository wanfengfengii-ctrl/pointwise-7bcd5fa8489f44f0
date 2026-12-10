from codeword import decode
from offsets import pair


def identify(image):
    field = decode(int.from_bytes(image, 'big'))
    if field is None:
        return None
    return pair(field)
