from codeword import encode
from offsets import index


def image_for(a, b):
    return encode(index(a, b))
