#!/usr/bin/env python3
# parse_trace.py — parse lldb HIT trace into per-site event tables (own tooling).
import re, sys
from collections import defaultdict

def parse(path):
    txt = open(path, errors="replace").read().splitlines()
    events = []  # (site, regs dict, pc)
    i = 0
    while i < len(txt):
        m = re.match(r"HIT (\w+)", txt[i])
        if m:
            site = m.group(1)
            regs = {}
            pc = None
            j = i + 1
            while j < len(txt) and "continue" not in txt[j]:
                rm = re.match(r"\s+(\w+) = (0x[0-9a-fA-F]+)", txt[j])
                if rm:
                    regs[rm.group(1)] = int(rm.group(2), 16)
                pm = re.search(r"\(unsigned long\) \$0 = (0x[0-9a-fA-F]+)", txt[j])
                if pm:
                    pc = int(pm.group(1), 16)
                j += 1
            events.append((site, regs, pc))
            i = j
        i += 1
    return events

def show(path, probes=()):
    ev = parse(path)
    by = defaultdict(list)
    for site, regs, pc in ev:
        by[site].append((regs, pc))
    print(f"== {path}: {len(ev)} hits")
    for site in sorted(by):
        print(f"  {site}: {len(by[site])}")
    # takes detail
    for site in sorted(by):
        if site.endswith("TAKE"):
            print(f" -- {site} detail (pos,len,code):")
            for regs, pc in by[site]:
                if site == "L5_TAKE":
                    print(f"    pos={regs.get('x26')} len={regs.get('w27')} code={regs.get('w21')} (0x{regs.get('w21',0):x})")
                elif site == "L9_TAKE":
                    print(f"    pos={regs.get('x27')} len={regs.get('w21')} code={regs.get('w26')} (0x{regs.get('w26',0):x})")
                elif site == "L1_TAKE":
                    print(f"    pos={regs.get('w28')} len={regs.get('w21')} code={regs.get('w26')} (0x{regs.get('w26',0):x})")
    # probe-pos detail
    for p in probes:
        print(f" -- pos {p}:")
        for site, regs, pc in ev:
            pos = regs.get("w28", regs.get("x26", regs.get("x27")))
            if pos == p:
                if site == "L5_REP0":
                    print(f"    {site} w11={regs['w11']:#x} low16={regs['w11']&0xffff:#x} -> {'TAKE' if (regs['w11']&0xffff)==0 else 'skip'}")
                elif site in ("L5_REP1", "L5_REP2"):
                    print(f"    {site} w10={regs['w10']:#x} w11={regs['w11']:#x} -> {'TAKE' if regs['w10']==regs['w11'] else 'skip'}")
                elif site == "L5_H1":
                    print(f"    {site} x13={regs['x13']:#x} low56={regs['x13']&0xffffffffffffff:#x} -> {'TAKE' if (regs['x13']&0xffffffffffffff)==0 else 'skip'}")
                elif site == "L5_H2":
                    print(f"    {site} x12={regs['x12']:#x} low40={regs['x12']&0xffffffffff:#x} -> {'TAKE' if (regs['x12']&0xffffffffff)==0 else 'skip'}")
                elif site == "L5_H3":
                    print(f"    {site} x8={regs['x8']:#x} low24={regs['x8']&0xffffff:#x} -> {'TAKE' if (regs['x8']&0xffffff)==0 else 'skip'}")
                elif site == "L5_FILT":
                    print(f"    {site} dist={regs['w21']} limit={regs['w9']} -> {'PASS' if regs['w21']<regs['w9'] else 'REJECT'}")
                elif site == "L1_H6":
                    print(f"    {site} x10={regs['x10']:#x} low48={regs['x10']&0xffffffffffff:#x} -> {'TAKE' if (regs['x10']&0xffffffffffff)==0 else 'skip'}")
                elif site == "L1_REP0":
                    print(f"    {site} w10={regs['w10']:#x} w11={regs['w11']:#x} -> {'TAKE' if regs['w10']==regs['w11'] else 'skip'}")
                elif site == "L9_H3":
                    print(f"    {site} x8={regs['x8']:#x} low24={regs['x8']&0xffffff:#x} -> {'TAKE' if (regs['x8']&0xffffff)==0 else 'skip'}")
                elif site == "L9_FILT":
                    print(f"    {site} dist={regs['w26']} limit={regs['w9']} -> {'PASS' if regs['w26']<regs['w9'] else 'REJECT'}")
                else:
                    print(f"    {site} regs={{{', '.join(f'{k}={v:#x}' for k,v in regs.items())}}}")

if __name__ == "__main__":
    show(sys.argv[1], [int(x) for x in sys.argv[2:]])
