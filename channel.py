import array
import bisect
import functools
import itertools
import math
import struct
import sys
import tracemalloc
import zlib


RESULT = struct.Struct('>BhhhhB')


def run(source, sink, reader_only):
    from head import Head
    from transport import deliver
    if not reader_only:
        from programmer import write_ring
        from raster import pack
    posted = []
    head = Head(posted.append)
    while True:
        op = source.read(1)
        if not op:
            return
        if op == b'W' and not reader_only:
            a, b = struct.unpack('bb', source.read(2))
            ring = write_ring(a, b)
            sink.write(pack(ring.reflectance(i) for i in range(48)))
            del ring
        elif op == b'R':
            posted.clear()
            packet = source.read(10)
            receipt = deliver(head, (20, 20), packet, (1, 2, 4))
            status = {'OK': 0, 'BAD_FRAME': 1, 'BAD_RING': 2}[receipt.status]
            if status == 0 and posted != [receipt.corrected]:
                raise ValueError('publication disagrees with receipt')
            sink.write(RESULT.pack(status, *(receipt.zero or (0, 0)), *(receipt.corrected or (0, 0)), len(posted)))
        elif op == b'Q':
            sink.write(struct.pack('>Q', tracemalloc.get_traced_memory()[1]))
            sink.flush()
            return
        else:
            raise ValueError('unknown fixture operation')
        sink.flush()


if __name__ == '__main__':
    source, sink = sys.stdin.buffer, sys.stdout.buffer
    reader_only = sys.argv[1:] == ['reader']
    tracemalloc.start()
    run(source, sink, reader_only)
