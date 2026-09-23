#!/usr/bin/env python3
# probe_q7c.py — (c) H1/H2 SPLIT: decode-map HUF classes, de-confound dc.
import sys, hashlib
sys.path.insert(0, '.')
from o7 import *

ND = [0]
out = []
def log(s):
    out.append(s)
    print(s, flush=True)

SEL5 = SEL['e05']

# ---- bases (all RT-verified) ----
H1a = bytes.fromhex(  # win43-e00 published (e00 n42, dc0)
    '012a0000000b002000c026090000000002000000010100000800001911110120'
    '4a00010001002a000000ff')
sH1b = ucycle(2, 42)          # my e00 u2 n42 (dc0, known input)
H1b = enc(sH1b, SEL['e00'])
W63 = bytes.fromhex(  # win63-e05 published (e05 dc0 tc2, known src62)
    '013e0000000c003400c0290c8022000002000000ae34bf0a10671e3abedd009'
    'c2a0b421d04e6700779bfb3016353053c343304200a00020002003c000000ff')
sW63 = bytes.fromhex(
    '0406040203050206010105030602050201060604040307020500'
    '0701020605060202040303000004070604050606060002010107050301060203'
    '04060506')
core = ucycle(8, 60)
sH2a = core + bytes(i % 8 for i in range(7))   # B2-R7 (e05 dc1)
H2a = enc(sH2a, SEL5)
sH2b = core + bytes(i % 8 for i in range(8))   # B2-R8 (e05 dc1)
H2b = enc(sH2b, SEL5)

BASES = [('H1a-e00-pub', H1a, None, SEL['e00']),
         ('H1b-e00-uc2', H1b, sH1b, SEL['e00']),
         ('H1c-e05-w63', W63, sW63, SEL5),
         ('H2a-e05-R7', H2a, sH2a, SEL5),
         ('H2b-e05-R8', H2b, sH2b, SEL5)]

def verdict(blob, base_out, sel, cap):
    ND[0] += 1
    outb = dec(blob, sel, cap)
    if len(outb) == 0:
        return 'REF'
    return 'SAME' if outb == base_out else 'DIFF'

for name, blob, src, sel in BASES:
    blocks, end_ok, _ = walk(blob)
    b = blocks[0]
    ds = b['ds']
    cap = ds + 64
    ND[0] += 1
    base_out = dec(blob, sel, cap)
    rt_ok = (src is None and len(base_out) == ds) or (src is not None and base_out == src)
    h = hashlib.sha256(base_out).hexdigest()[:8] if base_out else '-'
    log('%s: %s end=%s RT=%s outlen=%d sha=%s' % (name, shape1(blob), end_ok, rt_ok, len(base_out), h))
    if not rt_ok or len(base_out) != ds:
        log('%s: BASE BAD - SKIP MAP' % name)
        continue
    bo, fo = b['bo'], b['fo']
    L = len(blob)
    # full XOR01 sweep over [bo, L-1) (payload+index+ib+footer; skip END)
    acc = []
    for pos in range(bo, L - 1):
        m = bytearray(blob)
        m[pos] ^= 0x01
        v = verdict(bytes(m), base_out, sel, cap)
        if v != 'REF':
            acc.append((pos, v))
    # ib low3 tolerance: ib-byte |0x07
    ibpos = fo - 1
    m = bytearray(blob)
    m[ibpos] |= 0x07
    vib = verdict(bytes(m), base_out, sel, cap)
    # litc exact-gate: fo+6 u16
    litc = b['litc']
    vlit = {}
    for v in (litc - 1, litc + 1, litc - 2, litc + 2):
        if v < 0 or v > 0xFFFF:
            continue
        m = bytearray(blob)
        m[fo+6] = v & 0xFF
        m[fo+7] = (v >> 8) & 0xFF
        vlit[v] = verdict(bytes(m), base_out, sel, cap)
    # tc variants
    tc = b['tokc']
    vtc = {}
    for v in set([0, 1, 2, tc - 1, tc + 1]):
        if v < 0 or v == tc or v > 0xFFFF:
            continue
        m = bytearray(blob)
        m[fo+2] = v & 0xFF
        m[fo+3] = (v >> 8) & 0xFF
        vtc[v] = verdict(bytes(m), base_out, sel, cap)
    # m1 2->0 / 2->1
    modes = b['modes']
    vm1 = {}
    for m1v in (0, 1):
        m = bytearray(blob)
        nm = (modes & ~7) | m1v
        m[fo] = nm & 0xFF
        m[fo+1] = (nm >> 8) & 0xFF
        vm1[m1v] = verdict(bytes(m), base_out, sel, cap)
    log('  tol-XOR01: %s (n=%d/%d swept)' % (acc, len(acc), L - 1 - bo))
    log('  ib|07=%s litc%s tc%s m1%s' % (vib, vlit, vtc, vm1))

log('Q7c oracle decodes: %d' % ND[0])
open('res_q7c.txt', 'w').write('\n'.join(out) + '\n')
