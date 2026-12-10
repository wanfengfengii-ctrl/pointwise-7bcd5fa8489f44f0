def fragments(data, widths):
    view = memoryview(data)
    pos = 0
    for width in widths:
        if width < 0:
            raise ValueError('negative transfer size')
        yield view[pos:pos + width]
        pos = min(len(view), pos + width)
    if pos < len(view):
        yield view[pos:]


def deliver(head, raw, data, widths=()):
    head.begin(raw)
    for piece in fragments(data, widths):
        head.feed(piece)
    return head.end()
