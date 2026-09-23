#!/usr/bin/env python3
"""Q23 bulletproof: re-decode each listed lane independently, capture the
last MAIN symbol value + its canonical code, slice-verify code bits and P
straight from lane bytes. Imports only parse1 helpers (Lane/invert/canon)."""
import sys, json
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq
from parse1 import Lane, invert, canon_msbmap, kraft, BTAB

res = json.load(open('res_q23.json'))

def getbit(data, p):
    return (data[p >> 3] >> (p & 7)) & 1

for cell in res:
    if 'lanes' not in cell:
        continue
    listed = [l for l in cell['lanes'] if l['listed']]
    if not listed:
        continue
    out = bytes.fromhex(cell['out_hex'])
    p = cell['footer']
    blk = out[:-1]
    region = blk[p['bo']:p['fo']]
    ib, lanebytes, _ = invert(region)
    assert ib == cell['ib']
    lanes = [Lane(b) for b in lanebytes]
    meta = [lanes[0].read(3) for _ in range(11)]
    bitmap = lanes[0].read(32)
    mrev = canon_msbmap(meta, 5)
    used = cell['used']
    # lengths phase (values only)
    for j in range(used):
        ln = lanes[j & 7]
        code = 0
        for L in range(1, 6):
            code = (code << 1) | ln.read(1)
            if L in mrev and code in mrev[L]:
                break
    lengths = [0] * 256
    # re-derive length values by re-decoding (repeat properly)
    lanes = [Lane(b) for b in lanebytes]
    lanes[0].read(33 + 32)
    lensyms = []
    for j in range(used):
        ln = lanes[j & 7]
        code = 0
        for L in range(1, 6):
            code = (code << 1) | ln.read(1)
            if L in mrev and code in mrev[L]:
                lensyms.append(mrev[L][code])
                break
    it = iter(lensyms)
    for g in range(32):
        if (bitmap >> g) & 1:
            for b in range(8):
                lengths[8 * g + b] = next(it)
    assert kraft(lengths, 10) == 1024
    trev = canon_msbmap(lengths, 10)
    # main phase, capture per-lane last (value, codelen)
    last = {}
    for s in range(p['litc']):
        j = used + s
        li = j & 7
        ln = lanes[li]
        code = 0
        for L in range(1, 11):
            code = (code << 1) | ln.read(1)
            if L in trev and code in trev[L]:
                last[li] = (trev[L][code], L, code)
                break
    # reverse map value -> (code, len) for slice check
    inv = {}
    for L, d in trev.items():
        for code, sym in d.items():
            inv[sym] = (code, L)
    for ln in listed:
        li = ln['lane']
        sym, Ll, code = last[li]
        lb = lanebytes[li]
        C = ln['C']
        # slice last-Ll bits ending at C, MSB-first value must equal code
        sv = 0
        for i in range(Ll):
            sv = (sv << 1) | getbit(lb, C - Ll + i)
        code_ok = (sv == code and Ll == ln['lastL'] and inv[sym] == (code, Ll))
        # pad slice
        pv = 0
        for i in range(ln['k']):
            pv |= getbit(lb, C + i) << i
        print('%s lane%d: lastsym=%d lastL=%d code=%0*x slice=%0*x codeOK=%s P=%d B=%d padOK=%s' % (
            cell['tag'], li, sym, Ll, (Ll + 3) // 4, code,
            (Ll + 3) // 4, sv, code_ok, pv, ln['B'], pv == ln['P']))
        assert code_ok and pv == ln['P']
print('BULLETPROOF-OK')
