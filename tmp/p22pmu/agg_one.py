#!/usr/bin/env python3
# agg_one.py — parse one MetricTable export -> CSV rows (stdout, no header).
# Filters to target process main-thread rows only? No: MetricTable rows carry
# thread/process; launched-target-only template => keep rows whose process
# matches the side binary. Resolve id refs for process names.
import re, sys
xml, tag, mode, side, reps = sys.argv[1:6]
s = open(xml, encoding='utf-8', errors='replace').read()
fmtmap = {}
for m in re.finditer(r'<(\w+)[^>]*\bid="(\d+)"[^>]*\bfmt="([^"]*)"', s):
    fmtmap[m.group(2)] = m.group(3)
want = {'port': 'port_loop', 'orc': 'orc_loop', 'nolazy': 'port_loop_nolazy'}[side]
rows = re.findall(r'<row>(.*?)</row>', s)
from collections import defaultdict
agg = defaultdict(float)
n = defaultdict(int)
for r in rows:
    th = re.search(r'<thread[^>]*?(?:fmt="([^"]*)"|ref="(\d+)")', r)
    thn = ''
    if th:
        thn = th.group(1) if th.group(1) is not None else fmtmap.get(th.group(2), '')
    if want not in thn:
        continue
    st = []
    for m in re.finditer(r'<string(?:[^>]*\bid="\d+")?[^>]*?(?:fmt="([^"]*)"|ref="(\d+)")[^>]*/?>', r):
        st.append(m.group(1) if m.group(1) is not None else fmtmap.get(m.group(2), '?'))
    dec = re.search(r'<fixed-decimal[^>]*>([0-9.eE+-]+)</fixed-decimal>', r)
    if len(st) >= 2 and dec:
        agg[(st[0], st[1])] += float(dec.group(1))
        n[(st[0], st[1])] += 1
for (met, disp) in sorted(agg):
    print('%s,%s,%s,%s,%s,"%s",%d,%.6g' % (tag, mode, side, reps, met, disp, n[(met, disp)], agg[(met, disp)]))
sys.stderr.write('%s: %d target rows\n' % (tag, sum(n.values())))
