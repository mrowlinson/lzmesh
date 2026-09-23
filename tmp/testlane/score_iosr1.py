#!/usr/bin/env python3
"""IOS-PINSET-R1 scorer: redrive staged pins on M36 TODAY, record ret+bytes."""
import hashlib
import pathlib
import subprocess
import sys

VEC = pathlib.Path('vec-iosr1')
OUT = pathlib.Path('out-iosr1')
fails, rows = [], []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def redrive(files, base):
    OUT.mkdir(exist_ok=True)
    for p in OUT.glob(base + '.*.bin'):
        p.unlink()
    cmd = ['./redrive_iosr1', '70000', str(OUT / base)] + [str(f) for f in files]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print('REDRIVE-FAIL', r.returncode, r.stdout[-1500:], r.stderr[-300:])
        sys.exit(1)
    d = {}
    for line in r.stdout.splitlines():
        ret, path = line.split(' ', 1)
        d[path] = ret
    return d


def record(pset, files, base, expect):
    rets = redrive(files, base)
    for i, f in enumerate(files):
        ret = int(rets[str(f)])
        ob, osha = b'', '-'
        if ret > 0:
            ob = (OUT / f'{base}.{i}.bin').read_bytes()
            assert len(ob) == ret, (f, ret)
            osha = sha(ob)[:16]
        exp = expect.get(f.name, ('watch', None))
        kind, ref = exp
        if kind == 'refuse':
            ok, note = (ret == 0), 'REFUSE-pinned'
        elif kind in ('exact', 'roundtrip'):
            ok = (ob == pathlib.Path(ref).read_bytes())
            note = f'{kind}-vs-{pathlib.Path(ref).name}'
        else:
            ok, note = True, 'WATCH-record'
        rows.append((pset, f.name, f.stat().st_size, ret,
                     len(ob) if ret else 0, osha, note, ok))
        if not ok:
            fails.append((pset, f.name, ret, osha, note))


def main():
    ol = sorted((VEC / 'ol').glob('*.bin'))
    assert len(ol) == 18
    record('OL', ol, 'ol', {f.name: ('refuse', None) for f in ol})

    cc = sorted((VEC / 'cc').glob('c*.bin'))
    assert len(cc) == 64
    cexp = {f.name: (('exact', str(f.with_suffix('.raw')))
                     if int(f.stem[1:]) <= 5 else ('watch', None)) for f in cc}
    record('CC', cc, 'cc', cexp)
    bn = {r[1]: r for r in rows if r[0] == 'CC'}
    us = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17,
          18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 254]
    for k, u in enumerate(us):
        a, b = bn[f'c{k*2+6:03d}.bin'], bn[f'c{k*2+7:03d}.bin']
        agree = (a[3] == b[3]) and (a[3] == 0 or a[5] == b[5])
        want = 31 if u in (2, 3, 4) else 0
        if not (agree and a[3] == want):
            fails.append(('CC-pair', f'u={u}', a[3], b[3], 'AGREE+set'))

    r19 = sorted((VEC / 'r19').glob('r*.bin'))
    assert len(r19) == 32
    rexp = {f.name: (('exact', str(f.with_suffix('.raw')))
                     if 6 <= int(f.stem[1:]) <= 11 else ('watch', None))
            for f in r19}
    record('R19', r19, 'r19', rexp)
    bn = {r[1]: r for r in rows if r[0] == 'R19'}
    us19 = [0, 1, 2, 7, 8, 14, 16, 18, 19, 20, 21, 27, 254]
    for k, u in enumerate(us19):
        a, b = bn[f'r{k*2+18:03d}.bin'], bn[f'r{k*2+19:03d}.bin']
        agree = (a[3] == b[3]) and (a[3] == 0 or a[5] == b[5])
        want = 45 if u in (18, 19, 20) else 0
        if not (agree and a[3] == want):
            fails.append(('R19-pair', f'u={u}', a[3], b[3], 'AGREE+set'))

    w = sorted((VEC / 'r7r1').glob('*.bin'))
    assert len(w) == 29
    record('WATCH', w, 'w', {})

    enc = sorted((VEC / 'enc').glob('e-*-e*.bin'))
    assert len(enc) == 18, len(enc)
    eexp = {}
    for f in enc:
        stem = f.stem  # e-flip-e05
        raw = VEC / 'enc' / (stem.rsplit('-', 1)[0] + '.raw')
        eexp[f.name] = ('roundtrip', str(raw))
    record('ENC', enc, 'enc', eexp)

    nfail = sum(1 for r in rows if not r[7]) + len(fails)
    with open(OUT / 'score.txt', 'w') as fh:
        fh.write(f'pins={len(rows)} fails={nfail}\n')
        for r in rows:
            fh.write(' '.join(map(str, r)) + '\n')
        for f in fails:
            fh.write('FAIL ' + ' '.join(map(str, f)) + '\n')
    print(f'pins={len(rows)} fails={nfail}')
    for f in fails:
        print('FAIL', f)
    # watch summary
    acc = [r for r in rows if r[0] == 'WATCH' and r[3] > 0]
    print(f'watch: {len(acc)}/29 accept, {29-len(acc)}/29 refuse')
    sys.exit(1 if nfail else 0)


main()
