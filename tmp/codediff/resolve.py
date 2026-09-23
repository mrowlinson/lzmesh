#!/usr/bin/env python3
"""Resolve adrp+use pairs to absolute addrs, map to nm symbols. Stats only."""
import re, sys

INSN = re.compile(r'^\s*([0-9a-f]+):\s+([0-9a-f]{8})\s+(\S+)\s*(.*)$')

def parse(path):
    out = []
    for line in open(path):
        m = INSN.match(line.rstrip())
        if m:
            out.append([int(m.group(1), 16), m.group(2), m.group(3), m.group(4)])
    return out

def load_nm(p):
    rows = []
    for l in open(p):
        m = re.match(r'^([0-9a-f]+)\s+(\S)\s+(\S.*)$', l.strip())
        if m:
            rows.append((int(m.group(1), 16), m.group(2), m.group(3)))
    return sorted(rows)

def nearest(rows, a):
    best = None
    for x in rows:
        if x[0] <= a:
            best = x
        else:
            break
    return best

def resolve(dis_path, nm_rows):
    ins = parse(dis_path)
    idx = {a: i for i, (a, _, _, _) in enumerate(ins)}
    results = []
    for i, (a, b, mn, ops) in enumerate(ins):
        if mn == 'adrp':
            m = re.match(r'(x\d+),\s*0x([0-9a-f]+)', ops)
            if not m:
                results.append((hex(a), 'adrp?', ops, None, None)); continue
            rd, page = m.group(1), int(m.group(2), 16)
            hit = None
            for j in range(i + 1, min(i + 7, len(ins))):
                _, _, mn2, ops2 = ins[j]
                # add rd, rd, #imm
                m2 = re.match(rf'{rd},\s*{rd},\s*#(.+)$', ops2)
                if mn2 == 'add' and m2:
                    try: imm = int(m2.group(1), 0)
                    except ValueError: imm = None
                    if imm is not None:
                        hit = (page + imm, f'+add#{imm:#x} @{ins[j][0]:x}'); break
                    continue
                # ldr/str Rt, [rd, #imm] or [rd]
                m3 = re.match(rf'\S+,\s*\[{rd}(?:,\s*#(.+?))?\](.*)$', ops2)
                if mn2.startswith(('ldr', 'str', 'ldp', 'stp', 'ldur', 'stur', 'prfm')) and m3:
                    try: imm = int(m3.group(1), 0) if m3.group(1) else 0
                    except ValueError: imm = 0
                    hit = (page + imm, f'+mem#{imm:#x} @{ins[j][0]:x}'); break
                # reg clobbered?
                if re.match(rf'{rd}\b', ops2):
                    break
            if hit is None:
                results.append((hex(a), hex(page), ops, None, '(unpaired>6)'))
            else:
                addr, how = hit
                sym = nearest(nm_rows, addr)
                results.append((hex(a), hex(addr), how, sym, None))
    return results

if __name__ == '__main__':
    dis, nmf = sys.argv[1], sys.argv[2]
    rows = load_nm(nmf)
    for a, addr, how, sym, note in resolve(dis, rows):
        if sym:
            print(f'{a} -> {addr} {how} :: {sym[0]:#x} {sym[1]} {sym[2]} +{int(addr,16)-sym[0]:#x}')
        else:
            print(f'{a} -> {addr} {how} :: {note}')
