#!/usr/bin/env python3
# probe_q7e.py — (e) TAG-11 ROUND-2: per-family ACCEPT hunt + D6 edges.
import sys
sys.path.insert(0, '.')
from o7 import *

ND = [0]
out = []
def log(s):
    out.append(s)
    print(s, flush=True)

def V(blob, base_out, sel, cap):
    ND[0] += 1
    o = dec(blob, sel, cap)
    if len(o) == 0:
        return 'REF'
    return 'SAME' if o == base_out else 'DIFF'

def screen(src, sel, want_led=None):
    blob = enc(src, sel)
    blocks, _, _ = walk(blob)
    if len(blocks) != 1 or blocks[0]['tag'] != 1:
        return None, shape1(blob)
    b = blocks[0]
    led = blob[b['bo']] if b['bo'] < len(blob) else None
    info = '%s led=%02x' % (shape1(blob), led if led is not None else -1)
    if want_led is not None and led != want_led:
        return None, info
    return (blob, b, led), info

def headmap(name, blob, b, sel, L0len, lanelen, base_out, cap, tests):
    """tests: list of (label, fn(byte)->newbyte). Returns per-head verdicts."""
    bo = b['bo']
    heads = [bo + L0len + i * lanelen for i in range(7)]
    log('%s heads=%s nat=%s' % (name, heads,
        ['%02x' % blob[h] for h in heads]))
    for label, fn in tests:
        row = []
        for i, h in enumerate(heads):
            m = bytearray(blob)
            m[h] = fn(blob[h])
            row.append('H%d:%s' % (i + 1, V(bytes(m), base_out, sel, cap)))
        log('  %s: %s' % (label, ' '.join(row)))

# ---------- F1: s01-class (09-led 51B, expect 11-REFUSE) ----------
log('== F1 s01-class hunt (ucycle 3/4 n50 e00, want led09) ==')
F1 = None
for u in (3, 4):
    src = ucycle(u, 50)
    r, info = screen(src, SEL['e00'], 0x09)
    log('u=%d %s %s' % (u, info, 'PICK' if r else ''))
    if r and F1 is None:
        F1 = (src,) + r
if F1 is None:  # fallback: any 09-led bo11fo40
    for u, n in ((3, 51), (4, 51), (2, 45), (5, 60)):
        src = ucycle(u, n)
        r, info = screen(src, SEL['e00'], 0x09)
        log('u=%d n=%d %s %s' % (u, n, info, 'PICK' if r else ''))
        if r and F1 is None:
            F1 = (src,) + r
if F1:
    src, blob, b, led = F1
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    log('F1 base RT=%s' % (base_out == src))
    headmap('F1', blob, b, SEL['e00'], 10, 2, base_out, cap, [
        ('kill00', lambda x: x & 0xFC),
        ('tag11', lambda x: (x & 0xFC) | 0x03),
        ('tag01', lambda x: (x & 0xFC) | 0x01)])
else:
    log('F1: NO 09-led base found')

# ---------- F2: runs100-class (09-led bit0/N=2, expect 11-ok) ----------
log('== F2 runs100-class hunt (want led09, ds~100) ==')
cands = {'AB50': bytes('AB' * 50, 'ascii'), 'ab50': bytes('ab' * 50, 'ascii'),
         'A50B50': b'A' * 50 + b'B' * 50,
         'uc2-100': ucycle(2, 100), 'uc4-100': ucycle(4, 100)}
F2 = None
for nm, src in cands.items():
    r, info = screen(src, SEL['e00'], 0x09)
    log('%s %s %s' % (nm, info, 'PICK' if r else ''))
    if r and F2 is None:
        F2 = (nm, src) + r
if F2:
    nm, src, blob, b, led = F2
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    log('F2 base %s RT=%s' % (nm, base_out == src))
    # geometry: assume 10+2B; verify
    if b['bo'] + 10 + 14 <= b['fo']:
        headmap('F2', blob, b, SEL['e00'], 10, 2, base_out, cap, [
            ('force00', lambda x: 0x00),
            ('tag11', lambda x: (x & 0xFC) | 0x03),
            ('tag01', lambda x: (x & 0xFC) | 0x01),
            ('force03', lambda x: 0x03)])
    else:
        log('F2 geometry NOT 10+2B, skip headmap')
else:
    log('F2: NO 09-led ds100 base found')

# ---------- F3: p16-class (01-led, REQUIRES 11) ----------
log('== F3 p16-class hunt (ucycle16 x8 e00, want led01) ==')
F3 = None
for u, n in ((16, 128), (16, 120), (8, 128)):
    src = ucycle(u, n)
    r, info = screen(src, SEL['e00'], 0x01)
    log('u=%d n=%d %s %s' % (u, n, info, 'PICK' if r else ''))
    if r and F3 is None:
        F3 = (src,) + r
if F3:
    src, blob, b, led = F3
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    log('F3 base RT=%s' % (base_out == src))
    # Q3: 17+9B geometry?
    for L0len, lanelen in ((17, 9),):
        if b['bo'] + L0len + 7 * lanelen <= b['fo']:
            headmap('F3', blob, b, SEL['e00'], L0len, lanelen, base_out, cap, [
                ('tag01', lambda x: (x & 0xFC) | 0x01),
                ('tag10', lambda x: (x & 0xFC) | 0x02),
                ('kill00', lambda x: x & 0xFC)])
        else:
            log('F3 geometry NOT 17+9B (bo=%d fo=%d), skip' % (b['bo'], b['fo']))
else:
    log('F3: NO 01-led base found')

# ---------- F4: abc-class (91-led, 11 native) ----------
log('== F4 abc-class hunt (want led91) ==')
F4 = None
cands4 = {'abc': bytes('abc' * 34, 'ascii')[:100],
          'abcab': bytes('abcab' * 20, 'ascii'),
          'uc3-100': ucycle(3, 100)}
for nm, src in cands4.items():
    r, info = screen(src, SEL['e00'])
    log('%s %s' % (nm, info))
    if r and r[2] == 0x91 and F4 is None:
        F4 = (nm, src) + r
        log('%s PICK' % nm)
if F4:
    nm, src, blob, b, led = F4
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    log('F4 base %s RT=%s' % (nm, base_out == src))
    for L0len, lanelen in ((11, 3), (12, 4)):
        if b['bo'] + L0len + 7 * lanelen <= b['fo']:
            headmap('F4-%d+%d' % (L0len, lanelen), blob, b, SEL['e00'],
                    L0len, lanelen, base_out, cap, [
                        ('tag11', lambda x: (x & 0xFC) | 0x03),
                        ('kill00', lambda x: x & 0xFC)])
            break
else:
    log('F4: NO 91-led base found')

# ---------- F5: p12-class (02-led structured) ----------
log('== F5 p12-class hunt (want led02) ==')
F5 = None
for u, n in ((12, 120), (12, 100), (6, 120)):
    src = ucycle(u, n)
    r, info = screen(src, SEL['e00'], 0x02)
    log('u=%d n=%d %s %s' % (u, n, info, 'PICK' if r else ''))
    if r and F5 is None:
        F5 = (src,) + r
if F5:
    src, blob, b, led = F5
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    log('F5 base RT=%s' % (base_out == src))
    if b['bo'] + 16 + 56 <= b['fo']:
        headmap('F5', blob, b, SEL['e00'], 16, 8, base_out, cap, [
            ('tag11', lambda x: (x & 0xFC) | 0x03),
            ('tag01', lambda x: (x & 0xFC) | 0x01),
            ('kill00', lambda x: x & 0xFC)])
    else:
        log('F5 geometry NOT 16+8B (bo=%d fo=%d), skip' % (b['bo'], b['fo']))
else:
    log('F5: NO 02-led base found')

log('Q7e oracle decodes: %d' % ND[0])
open('res_q7e.txt', 'w').write('\n'.join(out) + '\n')
