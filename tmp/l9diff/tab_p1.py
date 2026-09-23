#!/usr/bin/env python3
"""tab_p1.py — tabulate P-region decision (take-p vs take-+1) for all gen4 cases."""
import re, subprocess, sys, glob, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

P = 460
print(f"{'case':22s} L5decision L9decision verdict")
for log in sorted(glob.glob('logs4/*.log')):
    base = os.path.basename(log).replace('.bin.log', '')
    inp = 'corpus4/' + os.path.basename(log).replace('.log', '')
    data = open(inp, 'rb').read()
    row = []
    for lab in ('L5', 'L9'):
        info = parse_log(log, lab)
        if info is None or info['toks'] is None:
            row.append('HUFF?'); continue
        ev, endpos = replay(info, data)
        # find tokens with match start in [P-2, P+3]
        desc = []
        for e in ev:
            if e[0] != 'tok':
                continue
            _, i, t, ls, le, ms, me, nd, rep, di = e
            if P - 2 <= ms <= P + 3 and not (ms == len(data)):
                # resolve distance
                if nd == 0:
                    desc.append(f't{i}:P{ms}len{me-ms}rep{rep}')
                else:
                    desc.append(f't{i}:P{ms}len{me-ms}d?')
        row.append('|'.join(desc) if desc else 'none')
    print(f"{base:22s} {row[0]:28s} {row[1]:28s}")
