#!/usr/bin/env python3
"""Q23 token/len replay: full input reconstruction from tok + len + lit.
Validates lit decode bit-exact (order + multiset) + len accounting."""
import sys, json
from collections import Counter
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq

res = json.load(open('res_q23.json'))
npass, nfail = 0, 0
for cell in res:
    if 'parse_fail' in cell:
        print(cell['tag'], 'SKIP parse-fail')
        continue
    r = cell['row']
    inp = bytes.fromhex(cell['in_hex'])
    out = bytes.fromhex(cell['out_hex'])
    p = oq.parse_comp(out)
    blk = out[:-1]
    assert out[-1] == 0xFF and len(blk) == p['blklen']
    stored = blk[9:p['bo']]
    if r['m'] == '2100':
        assert p['bo'] == 9 + 1 + p['lc'], (cell['tag'], p['bo'], p['lc'])
        toks = [stored[0]] * p['tc']
        lenraw = stored[1:]
    else:
        assert p['bo'] == 9 + p['tc'] + p['lc'], (cell['tag'], p['bo'])
        toks = list(stored[:p['tc']])
        lenraw = stored[p['tc']:]
    assert len(lenraw) == p['lc']
    cur = [0]

    def getval(esc):
        e = lenraw[cur[0]]
        cur[0] += 1
        if e == 255:
            u = int.from_bytes(lenraw[cur[0]:cur[0] + 4], 'little')
            cur[0] += 4
            return esc + u
        return esc + e

    lr, ml, sels = [], [], []
    for T in toks:
        lv = (T >> 6) & 3
        sel = (T >> 3) & 7
        lo = T & 7
        sels.append(sel)
        lr.append(lv if lv != 3 else getval(3))
        if sel >= 4:
            ls = ((sel & 3) << 3) | lo
            ml.append((ls if ls != 31 else getval(31)) + 2)
        else:
            assert sel <= 2, (cell['tag'], hex(T))
            ml.append((lo if lo != 7 else getval(7)) + 2)
    assert cur[0] == len(lenraw), (cell['tag'], cur[0], len(lenraw))
    assert all(s <= 2 for s in sels), (cell['tag'], sels)
    total = 1 + sum(lr) + sum(ml)
    lit = bytes.fromhex(cell['lithex'])
    assert len(lit) == p['litc']
    outb = bytearray()
    outb.append(lit[0])
    lip = 1
    rec = [1, 1, 1, 1]
    dists = []
    clamped_at = None
    for i, T in enumerate(toks):
        sel = (T >> 3) & 7
        for _ in range(lr[i]):
            outb.append(lit[lip])
            lip += 1
        d = rec[sel]
        dists.append(d)
        rec = [d] + rec[:sel] + rec[sel + 1:]
        for _ in range(ml[i]):
            if len(outb) >= p['ds']:
                clamped_at = i
                break
            outb.append(outb[len(outb) - d])
        if clamped_at is not None:
            break
    ok = (bytes(outb) == inp and lip == p['litc'])
    if clamped_at is not None:
        ok = ok and clamped_at == p['tc'] - 1
    npass += ok
    nfail += (not ok)
    print('%s m=%s tc=%d toks=%s sel=%s total=%d ds=%d clamp=%s lip=%d/%d dists=%s %s' % (
        cell['tag'], r['m'], p['tc'],
        Counter('%02x' % t for t in toks), Counter(sels), total, p['ds'],
        clamped_at, lip, p['litc'], Counter(dists),
        'REPLAY-OK' if ok else 'REPLAY-FAIL'))
print('=== replay: %d ok, %d fail' % (npass, nfail))
