# sweep27.py — Q27 falsification sweep: adversarial row-(a) hunt + scale stress.
# Textures (fresh seeds, recorded verbatim):
#   uniform: random.Random(300000+f); byte = rng.randrange(u), length n
#   skew sk1: random.Random(400000+f); multiset 7 heavy x200 + 37 light x10
#             over u=44 (vals 0..43), shuffled; sums n=1770
#   sk1-odd1771: heavies 6x200+1x201 + 37x10 = 1771 ; sk1-odd1779: 6x200+1x209 + 37x10
# Usage: python3 sweep27.py CHUNK  (chunks A B C D); appends sweep27-CHUNK.jsonl
import sys as _sys
_sys.path.insert(0, '.')
_sys.path.insert(0, '..')
import json
import random
import oq  # noqa: E402  black-box only
from decode27 import measure, CellError, B_TAB  # noqa: E402

CHUNKS = {
    # A: odd sizes (odd u and/or odd n)
    'A': [('U', 127, 1771, f) for f in range(0, 60)]
         + [('U', 129, 3999, f) for f in range(100, 160)]
         + [('U', 43, 1777, f) for f in range(200, 230)]
         + [('U', 45, 4001, f) for f in range(230, 260)],
    # B: boundary lastL (big-u big-n hunters)
    'B': [('U', 224, 8000, f) for f in range(300, 360)]
         + [('U', 192, 8000, f) for f in range(400, 450)]
         + [('U', 224, 6000, f) for f in range(500, 550)],
    # C: lane-saturation (skew + mid-u)
    'C': [('SK1', 44, 1770, f) for f in range(600, 680)]
         + [('U', 96, 1770, f) for f in range(700, 730)]
         + [('U', 112, 4000, f) for f in range(730, 760)],
    # D: odd-n skew
    'D': [('SK1O1', 44, 1771, f) for f in range(800, 830)]
         + [('SK1O9', 44, 1779, f) for f in range(830, 860)],
    # E: lastL9 growers (Q26 E2 textures: u160 n1770/n4000, u224 n4000)
    'E': [('U', 160, 1770, f) for f in range(2000, 2030)]
         + [('U', 224, 4000, f) for f in range(2030, 2060)]
         + [('U', 160, 4000, f) for f in range(2060, 2090)],
}


def gen(tex, u, n, f):
    if tex == 'U':
        rng = random.Random(300000 + f)
        return bytes(rng.randrange(u) for _ in range(n))
    rng = random.Random(400000 + f)
    heavy = [200] * 7
    if tex == 'SK1O1':
        heavy[0] = 201
    elif tex == 'SK1O9':
        heavy[0] = 209
    bag = []
    for v in range(7):
        bag += [v] * heavy[v]
    for v in range(7, 44):
        bag += [v] * 10
    assert len(bag) == n, (tex, len(bag), n)
    rng.shuffle(bag)
    return bytes(bag)


def main():
    chunk = _sys.argv[1]
    cells = CHUNKS[chunk]
    out = open('sweep27-%s.jsonl' % chunk, 'w')
    n_rt = 0
    for tex, u, n, f in cells:
        data = gen(tex, u, n, f)
        blob = oq.encode(data, 0xE01)
        ret, back = oq.decode(blob, 0xE01, n + 1024)
        rt_ok = (ret == n and back == data)
        n_rt += rt_ok
        row = {'f': f, 'tex': tex, 'u': u, 'n': n, 'rt': rt_ok,
               'blen': len(blob)}
        if rt_ok:
            try:
                m = measure(blob)
                row['scope'] = 'ok'
                row['tc'] = m['tc']
                row['litc'] = m['litc']
                row['nff'] = m['nff']
                row['modes'] = [m['m1'], m['m2'], m['m3'], m['m4']]
                row['lanes'] = [(x['lastL'], x['k'], x['P']) for x in m['lanes']]
            except CellError as e:
                row['scope'] = 'ex-' + str(e)
        else:
            row['scope'] = 'ex-rt'
        out.write(json.dumps(row) + '\n')
        out.flush()
    out.close()
    print('%s: %d cells, rt-ok %d' % (chunk, len(cells), n_rt))


if __name__ == '__main__':
    main()
