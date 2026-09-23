#!/usr/bin/env python3
"""Structural slice of one objdump --disassemble-symbols file. Stats only."""
import re, sys, json

INSN = re.compile(r'^\s*([0-9a-f]+):\s+([0-9a-f]{8})\s+(\S+)\s*(.*)$')
BRANCH = {'b', 'bl', 'br', 'blr', 'ret', 'cbz', 'cbnz', 'tbz', 'tbnz',
          'b.eq', 'b.ne', 'b.cs', 'b.hs', 'b.cc', 'b.lo', 'b.mi', 'b.pl',
          'b.vs', 'b.vc', 'b.hi', 'b.ls', 'b.ge', 'b.lt', 'b.gt', 'b.le'}

def parse(path):
    insns = []  # (addr, bytes, mnemonic, operands)
    for line in open(path):
        m = INSN.match(line.rstrip())
        if m:
            insns.append((int(m.group(1), 16), m.group(2), m.group(3), m.group(4)))
    return insns

def branch_target(ops):
    m = re.search(r'0x([0-9a-f]+)', ops)
    return int(m.group(1), 16) if m else None

def analyze(path):
    insns = parse(path)
    addrs = {a for a, _, _, _ in insns}
    start = insns[0][0]
    targets, calls, adrp_pages = set(), [], []
    leaders = {start}
    for i, (a, b, mn, ops) in enumerate(insns):
        base = mn.split('.')[0] if mn.startswith('b.') else mn
        if mn in BRANCH or base in ('b', 'bl'):
            t = branch_target(ops)
            if t is not None:
                targets.add(t)
                leaders.add(t)
            if mn == 'bl' and t is not None:
                calls.append((a, t, ops))
            # fall-through leader
            if i + 1 < len(insns):
                leaders.add(insns[i + 1][0])
        if mn == 'adrp':
            m = re.search(r'0x([0-9a-f]+)', ops)
            if m:
                page = int(m.group(1), 16)
                adrp_pages.append((a, page, ops))
    leaders &= (addrs | {start})
    # basic blocks: sort leaders within function range, count segments with insns
    order = sorted(addrs)
    lset = sorted(leaders & addrs)
    nbb = len(lset)
    return {
        'file': path, 'start': hex(start), 'n_insn': len(insns),
        'n_bytes': len(insns) * 4,
        'n_bb': nbb, 'n_branch_targets': len(targets),
        'targets': sorted(hex(t) for t in targets),
        'calls': [(hex(a), hex(t), o) for a, t, o in calls],
        'adrp': [(hex(a), hex(p), o) for a, p, o in adrp_pages],
        'insns': insns,
    }

if __name__ == '__main__':
    for p in sys.argv[1:]:
        r = analyze(p)
        ins = r.pop('insns')
        print(f"== {r['file']} start={r['start']} insns={r['n_insn']} "
              f"bytes={r['n_bytes']} BB={r['n_bb']} targets={r['n_branch_targets']} "
              f"bl={len(r['calls'])} adrp={len(r['adrp'])}")
        print('  CALLS: ' + (' '.join(f'{a}->{t}' for a, t, _ in r['calls']) or '(none)'))
        print('  ADRP:  ' + (' '.join(f'{a}->{p}' for a, p, _ in r['adrp']) or '(none)'))
