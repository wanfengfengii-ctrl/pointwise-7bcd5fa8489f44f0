import struct
import subprocess
import sys
from contextlib import contextmanager
from channel import RESULT


@contextmanager
def instrument(*args):
    child = subprocess.Popen([sys.executable, '-B', 'channel.py', *args], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def exchange(data, size):
        child.stdin.write(data)
        child.stdin.flush()
        answer = child.stdout.read(size)
        if len(answer) != size:
            raise RuntimeError('incomplete instrument reply')
        return answer
    try:
        yield exchange
    finally:
        child.stdin.close()
        child.stdout.close()
        if child.wait() != 0:
            raise RuntimeError('instrument failed')


def observation(image, n):
    cells = ''.join(format(octet, '08b') for octet in image)
    start = n % 48
    step = (-1, 1)[(n // 48) % 2]
    flip = (n * 17 + n // 48) % 48
    value = 0
    for i in range(48):
        value = (value << 1) | (int(cells[(start + step*i) % 48]) ^ (i == flip))
    return bytes.fromhex('52313000') + value.to_bytes(6, 'big')


def main():
    misses = 0
    cold = []
    with instrument() as unit:
        for n in range(4096):
            a, b = n // 64 - 32, n % 64 - 32
            image = unit(b'W' + struct.pack('bb', a, b), 6)
            packet = observation(image, n)
            expected = (0, a, b, 20-a, 20-b, 1)
            actual = RESULT.unpack(unit(b'R' + packet, RESULT.size))
            misses += actual != expected
            cold.append((packet, expected))
        peak, = struct.unpack('>Q', unit(b'Q', 8))
    with instrument('reader') as other:
        for packet, expected in reversed(cold):
            misses += RESULT.unpack(other(b'R' + packet, RESULT.size)) != expected
        other(b'Q', 8)
    print(f'pairs={len(cold)} wrong_replies={misses} channel_peak_bytes={peak}')
    return int(misses != 0 or peak > 1048576)


if __name__ == '__main__':
    raise SystemExit(main())
