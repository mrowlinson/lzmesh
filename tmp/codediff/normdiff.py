#!/usr/bin/env python3
"""Normalized diff of two objdump slices. Structural shape only."""
import re, sys, difflib

INSN = re.compile(r'^\s*([0-9a-f]+):\s+[0-9a-f]{8}\s+(\S+)\s*(.*?)\s*$')

def parse(path):
    out = []
    for line in open(path):
        m = INSN.match(line.rstrip())
        if m:
            out.append((int(m.group(1), 16), m.group(2), m.group(3)))
    return out

def norm(insns):
    """Normalize: branch/bl targets -> relative; adrp page -> ordinal; strip comments."""
    pages = {}
    res = []
    for a, mn, ops in insns:
        ops = re.sub(r'\s*<.*>$', '', ops).strip()
        ops = re.sub(r';.*$', '', ops).strip()
        if mn in ('adrp',):
            m = re.match(r'(x\d+),\s*0x[0-9a-f]+', ops)
            if m:
                pg = m.group(0).split(',')[1].strip()
                if pg not in pages:
                    pages[pg] = f'P{len(pages)}'
                ops = f'{m.group(1)}, {pages[pg]}'
        elif mn in ('bl', 'b') or mn.startswith('b.') or mn in (
                'cbz', 'cbnz', 'tbz', 'tbnz'):
            m = re.search(r'0x([0-9a-f]+)', ops)
            if m:
                t = int(m.group(1), 16)
                ops = ops[:m.start()] + f'PC{(t - a):+d}' + ops[m.end():]
        res.append(f'{mn} {ops}'.strip())
    return res

def diff_files(p1, p2, ctx=2, max_hunks=10000):
    i1, i2 = parse(p1), parse(p2)
    n1, n2 = norm(i1), norm(i2)
    sm = difflib.SequenceMatcher(None, n1, n2, autojunk=False)
    print(f'{p1}: {len(i1)} insns @ {i1[0][0]:#x}; {p2}: {len(i2)} insns @ {i2[0][0]:#x}')
    print(f'match ratio: {sm.ratio():.5f}')
    nh = 0
    for tag, a0, a1, b0, b1 in sm.get_opcodes():
        if tag == 'equal':
            continue
        nh += 1
        if nh > max_hunks:
            print('... (truncated)'); break
        A = f'{i1[a0][0]:x}..{i1[a1-1][0]:x}' if a1 > a0 else f'(gap @{i1[a0][0]:x})' if a0 < len(i1) else '(end)'
        B = f'{i2[b0][0]:x}..{i2[b1-1][0]:x}' if b1 > b0 else f'(gap @{i2[b0][0]:x})' if b0 < len(i2) else '(end)'
        print(f'--- {tag} 265[{a0}:{a1}] {A} ({a1-a0}) vs 270[{b0}:{b1}] {B} ({b1-b0})')
        for k in range(a0, a1):
            print(f'  -265 {i1[k][0]:x}: {n1[k]}')
        for k in range(b0, b1):
            print(f'  +270 {i2[k][0]:x}: {n2[k]}')

if __name__ == '__main__':
    diff_files(sys.argv[1], sys.argv[2])
