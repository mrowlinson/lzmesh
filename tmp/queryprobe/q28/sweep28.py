"""sweep28.py — chunk runner. argv: chunk_id f_lo f_hi outfile.
Textures keyed by chunk_id. Appends JSONL rows (flush per row)."""
import sys, json, random
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq
from decode28 import dissect, ScopeExclude, ShapeFail

ALG = 0xe01


def uni(f, u, n):
    rng = random.Random(300000 + f)
    return bytes(rng.randrange(u) for _ in range(n))


def skew(f, heavies, lights):
    rng = random.Random(400000 + f)
    ms = []
    for v, c in heavies:
        ms += [v] * c
    for v, c in lights:
        ms += [v] * c
    rng.shuffle(ms)
    return bytes(ms)


def gen(chunk, f):
    if chunk == 'A1':   # skew256 7x200+249x10 n3890
        return skew(f, [(v, 200) for v in range(7)],
                    [(v, 10) for v in range(7, 256)]), 'sk256', 256, 3890
    if chunk == 'A2':   # skew256-rare 7x200+249x2 n1898
        return skew(f, [(v, 200) for v in range(7)],
                    [(v, 2) for v in range(7, 256)]), 'sk256r', 256, 1898
    if chunk == 'A3':   # U u256 n8000
        return uni(f, 256, 8000), 'U', 256, 8000
    if chunk == 'A4':   # U u256 n12000
        return uni(f, 256, 12000), 'U', 256, 12000
    if chunk == 'A5':   # U u224 n12000
        return uni(f, 224, 12000), 'U', 224, 12000
    if chunk == 'A6':   # skew256-mid 7x400+249x10 n5290
        return skew(f, [(v, 400) for v in range(7)],
                    [(v, 10) for v in range(7, 256)]), 'sk256m', 256, 5290
    if chunk in ('C1', 'C2', 'C3', 'C4'):  # skew256 7x200+249xL
        L = {'C1': 4, 'C2': 5, 'C3': 6, 'C4': 8}[chunk]
        return skew(f, [(v, 200) for v in range(7)],
                    [(v, L) for v in range(7, 256)]), 'sk256x%d' % L, \
            256, 1400 + 249 * L
    if chunk in ('D1', 'D2', 'D3', 'D4'):
        if chunk == 'D1':   # spread heavy 20x70+236x2 n1872
            H, L, u = [(v, 70) for v in range(20)], [(v, 2) for v in
                                                     range(20, 256)], 256
        if chunk == 'D2':   # 14x100+242x2 n1884
            H, L, u = [(v, 100) for v in range(14)], [(v, 2) for v in
                                                      range(14, 256)], 256
        if chunk == 'D3':   # 7x200+249x3 n2147
            H, L, u = [(v, 200) for v in range(7)], [(v, 3) for v in
                                                     range(7, 256)], 256
        if chunk == 'D4':   # 20x70+236x3 n2108
            H, L, u = [(v, 70) for v in range(20)], [(v, 3) for v in
                                                     range(20, 256)], 256
        n = sum(c for _, c in H) + sum(c for _, c in L)
        return skew(f, H, L), chunk.lower(), u, n
    if chunk == 'B1':   # sk1 n1770 (band grower)
        return skew(f, [(v, 200) for v in range(7)],
                    [(v, 10) for v in range(7, 44)]), 'sk1', 44, 1770
    if chunk == 'B2':   # sk1-odd n1779 (band grower, tc7 hit Q27)
        return skew(f, [(v, 200) for v in range(6)] + [(6, 209)],
                    [(v, 10) for v in range(7, 44)]), 'sk1o9', 44, 1779
    if chunk == 'B3':   # sk1-heavy 7x300+37x10 n2470
        return skew(f, [(v, 300) for v in range(7)],
                    [(v, 10) for v in range(7, 44)]), 'sk1h', 44, 2470
    if chunk == 'B4':   # U u96 n1770
        return uni(f, 96, 1770), 'U', 96, 1770
    if chunk == 'B5':   # sk1-odd n1771 6x200+1x201
        return skew(f, [(v, 200) for v in range(6)] + [(6, 201)],
                    [(v, 10) for v in range(7, 44)]), 'sk1o1', 44, 1771
    raise ValueError(chunk)


def main():
    chunk, lo, hi, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), \
        sys.argv[4]
    fh = open(out, 'a')
    for f in range(lo, hi + 1):
        data, tex, u, n = gen(chunk, f)
        assert len(data) == n, (chunk, f, len(data), n)
        blob = oq.encode(data, ALG)
        ret, outb = oq.decode(blob, ALG, n + 1024)
        rt = (ret == n and bytes(outb[:ret]) == data)
        row = {'chunk': chunk, 'f': f, 'tex': tex, 'u': u, 'n': n,
               'rt': rt}
        try:
            c = dissect(blob, n)
            row.update({'status': 'parsed', 'tc': c['tc'], 'lc': c['lc'],
                        'litc': c['litc'], 'm': [c['m1'], c['m2'], c['m3'],
                                                 c['m4']],
                        'nff': c['nff'], 'kmax': c['kmax'],
                        'lanes': [(o['k'], o['lastL'], o['P'])
                                  for o in c['lanes']]})
        except ScopeExclude as e:
            row['status'] = 'excl:' + str(e)
            try:
                d = oq.parse_comp(blob)
                if isinstance(d, dict):
                    row['tc'] = d['tc']
                    row['m'] = [d['m1'], d['m2'], d['m3'], d['m4']]
            except Exception:
                pass
        except ShapeFail as e:
            row['status'] = 'SHAPEFAIL:' + str(e)
        fh.write(json.dumps(row) + '\n')
        fh.flush()
    fh.close()
    print('done %s %d-%d' % (chunk, lo, hi), flush=True)


main()
