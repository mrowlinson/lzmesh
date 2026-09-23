"""calib28.py — calibrate decode28 against Q27 filed vectors (expect-only)."""
import sys, random
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq
from decode28 import dissect, emit_verdict, ScopeExclude, ShapeFail


def uni(f, u, n):
    rng = random.Random(300000 + f)
    return bytes(rng.randrange(u) for _ in range(n))


def skew(f, heavies, lights, u=44):
    rng = random.Random(400000 + f)
    ms = []
    for v, c in heavies:
        ms += [v] * c
    for v, c in lights:
        ms += [v] * c
    rng.shuffle(ms)
    return bytes(ms)


SK1 = ([(v, 200) for v in range(7)],
       [(v, 10) for v in range(7, 44)])
SK1_ODD1771 = ([(v, 200) for v in range(6)] + [(6, 201)],
               [(v, 10) for v in range(7, 44)])
SK1_ODD1779 = ([(v, 200) for v in range(6)] + [(6, 209)],
               [(v, 10) for v in range(7, 44)])


def run(name, data, alg=0xe01):
    blob = oq.encode(data, alg)
    ret, out = oq.decode(blob, alg, len(data) + 1024)
    rt = (ret == len(data) and bytes(out[:ret]) == data)
    try:
        cell = dissect(blob, len(data))
    except ScopeExclude as e:
        return '%s rt=%s EXCL %s' % (name, rt, e)
    except ShapeFail as e:
        return '%s rt=%s SHAPEFAIL %s' % (name, rt, e)
    rows = emit_verdict(cell)
    listed = [(i, k, p) for (i, k, p, e, ok) in rows if e != 0]
    bad = [(i, k, p, e) for (i, k, p, e, ok) in rows if not ok]
    l10 = [(i, o['k'], o['P']) for i, o in enumerate(cell['lanes'])
           if o['lastL'] == 10]
    return ('%s rt=%s tc=%d nff=%d m=%d%d%d%d kmax=%d listed=%s bad=%s '
            'lastL10=%s' % (name, rt, cell['tc'], cell['nff'], cell['m1'],
                             cell['m2'], cell['m3'], cell['m4'],
                             cell['kmax'], listed, bad, l10))


CASES = [
    ('f0-U127n1771', uni(0, 127, 1771)),
    ('f1-U127n1771', uni(1, 127, 1771)),
    ('f2-U127n1771', uni(2, 127, 1771)),
    ('f50-U127n1771', uni(50, 127, 1771)),
    ('f101-U129n3999', uni(101, 129, 3999)),
    ('f235-U45n4001', uni(235, 45, 4001)),
    ('f529-U224n6000', uni(529, 224, 6000)),
    ('f2009-U160n1770', uni(2009, 160, 1770)),
    ('f2039-U224n4000', uni(2039, 224, 4000)),
    ('f2054-U224n4000', uni(2054, 224, 4000)),
    ('f657-sk1', skew(657, *SK1)),
    ('f849-sk1odd1779', skew(849, *SK1_ODD1779)),
]
for name, data in CASES:
    print(run(name, data), flush=True)
