#!/usr/bin/env python3
"""Control-flow skeleton + mnemonic histogram comparison. Stats only."""
import re, sys
from collections import Counter
from analyze import analyze

def skeleton(path):
    r = analyze(path)
    ins = r['insns']
    amap = {a: i for i, (a, _, _, _) in enumerate(ins)}
    leaders = {ins[0][0]}
    back, fwd, cond, uncond, cb, tb, calls, rets = 0, 0, 0, 0, 0, 0, 0, 0
    terms = Counter()
    for i, (a, b, mn, ops) in enumerate(ins):
        m = re.search(r'0x([0-9a-f]+)', ops)
        t = int(m.group(1), 16) if m else None
        if mn == 'bl':
            calls += 1
        elif mn == 'ret':
            rets += 1; terms['ret'] += 1
            if i + 1 < len(ins): leaders.add(ins[i+1][0])
        elif mn == 'b' and t is not None:
            uncond += 1; terms['b'] += 1
            leaders.add(t)
            if t < a: back += 1
            else: fwd += 1
            if i + 1 < len(ins): leaders.add(ins[i+1][0])
        elif mn.startswith('b.') and t is not None:
            cond += 1; terms[mn] += 1
            leaders.add(t)
            if t < a: back += 1
            else: fwd += 1
            if i + 1 < len(ins): leaders.add(ins[i+1][0])
        elif mn in ('cbz', 'cbnz') and t is not None:
            cb += 1; terms[mn] += 1
            leaders.add(t)
            if t < a: back += 1
            else: fwd += 1
            if i + 1 < len(ins): leaders.add(ins[i+1][0])
        elif mn in ('tbz', 'tbnz') and t is not None:
            tb += 1; terms[mn] += 1
            leaders.add(t)
            if t < a: back += 1
            else: fwd += 1
            if i + 1 < len(ins): leaders.add(ins[i+1][0])
    leaders &= set(amap)
    order = sorted(amap)
    starts = sorted(leaders)
    sizes = []
    for k, s in enumerate(starts):
        e = starts[k+1] if k + 1 < len(starts) else order[-1] + 4
        sizes.append((e - s) // 4)
    mns = Counter(mn for _, _, mn, _ in ins)
    return {'n': len(ins), 'bb': len(starts), 'back': back, 'fwd': fwd,
            'cond': cond, 'uncond': uncond, 'cb': cb, 'tb': tb,
            'calls': calls, 'rets': rets, 'terms': terms,
            'sizes': Counter(sizes), 'mns': mns}

def show(tag, p1, p2):
    s1, s2 = skeleton(p1), skeleton(p2)
    print(f'== {tag}')
    for k in ('n', 'bb', 'back', 'fwd', 'cond', 'uncond', 'cb', 'tb', 'calls', 'rets'):
        d = s2[k] - s1[k]
        print(f'  {k}: {s1[k]} -> {s2[k]} ({d:+d})')
    print(f'  terms265: {dict(sorted(s1["terms"].items()))}')
    print(f'  terms270: {dict(sorted(s2["terms"].items()))}')
    allk = set(s1['sizes']) | set(s2['sizes'])
    dl = {k: (s1['sizes'].get(k, 0), s2['sizes'].get(k, 0)) for k in sorted(allk)
          if s1['sizes'].get(k, 0) != s2['sizes'].get(k, 0)}
    print(f'  blocksizeΔ {{size:(265,270)}}: {dl}')
    allm = set(s1['mns']) | set(s2['mns'])
    dm = {k: (s1['mns'].get(k, 0), s2['mns'].get(k, 0)) for k in sorted(allm)
          if s1['mns'].get(k, 0) != s2['mns'].get(k, 0)}
    print(f'  mnemonicΔ {{mn:(265,270)}}: {dm}')

if __name__ == '__main__':
    pairs = [('decode', 'dis265-paldec.txt', 'dis270-msh_decode_buffer.txt'),
             ('fetch', 'dis265-PalDecoderFetchStream.txt', 'dis270-MshDecoderFetchStream.txt'),
             ('encscratch', 'dis265-pal_encode_scratch_size.txt', 'dis270-msh_encode_scratch_size.txt'),
             ('encode', 'dis265-pal_encode_buffer.txt', 'dis270-msh_encode_buffer.txt'),
             ('flush', 'dis265-PalEncoderFlush.txt', 'dis270-MshEncoderFlush.txt'),
             ('append', 'dis265-PalEncoderAppendStream.txt', 'dis270-MshEncoderAppendStream.txt')]
    for t, a, b in pairs:
        show(t, a, b)
