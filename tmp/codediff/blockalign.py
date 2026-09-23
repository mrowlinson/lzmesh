#!/usr/bin/env python3
"""Block-order alignment of two slices. Stats only."""
import re, sys, difflib
from analyze import analyze

def blocks(path):
    r = analyze(path)
    ins = r['insns']
    amap = {a: i for i, (a, _, _, _) in enumerate(ins)}
    leaders = {ins[0][0]}
    for i, (a, b, mn, ops) in enumerate(ins):
        m = re.search(r'0x([0-9a-f]+)', ops)
        t = int(m.group(1), 16) if m else None
        if mn in ('b', 'bl', 'ret') or mn.startswith('b.') or mn in (
                'cbz', 'cbnz', 'tbz', 'tbnz', 'br'):
            if t is not None and t in amap:
                leaders.add(t)
            if i + 1 < len(ins) and mn != 'bl':
                leaders.add(ins[i + 1][0])
    starts = sorted(leaders)
    out = []
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else ins[-1][0] + 4
        seq = [x for x in ins if s <= x[0] < e]
        term = seq[-1][2] if seq else '?'
        out.append((s, len(seq), term))
    return out

def align(p1, p2):
    b1, b2 = blocks(p1), blocks(p2)
    k1 = [(s, t) for _, s, t in b1]
    k2 = [(s, t) for _, s, t in b2]
    sm = difflib.SequenceMatcher(None, k1, k2, autojunk=False)
    print(f'{p1}: {len(b1)} blocks; {p2}: {len(b2)} blocks; ratio={sm.ratio():.4f}')
    for tag, a0, a1, b0, b1_ in sm.get_opcodes():
        if tag == 'equal':
            continue
        print(f'--- {tag} 265blocks[{a0}:{a1}] 270blocks[{b0}:{b1_}]')
        for k in range(a0, a1):
            print(f'  -265 B{k} @{b1[k][0]:x} size={b1[k][1]} term={b1[k][2]}')
        for k in range(b0, b1_):
            print(f'  +270 B{k} @{b2[k][0]:x} size={b2[k][1]} term={b2[k][2]}')

if __name__ == '__main__':
    align(sys.argv[1], sys.argv[2])
