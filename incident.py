from bench import Bench


def main():
    published = []
    bench = Bench(published.append)
    record, result = bench.measure((1, 0), (20, 20), start=1, widths=(1, 3, 2))
    print(f'written={record.written.hex()} observed={record.observed.hex()} {result.line()}')
    wrong = (result.zero, published) != ((1, 0), [(19, 20)]) or result.corrected != (19, 20)
    if wrong:
        print('WRONG_ZERO_PAIR', result.line(), 'published=', published)
    published.clear()
    _, second = bench.measure((1, 0), (20, 20), flips=(0, 1))
    bad = (second.status, published) != ('BAD_RING', [])
    print('two_cells', second.line(), 'published=', published)
    return int(wrong or bad)


if __name__ == '__main__':
    raise SystemExit(main())
