#!/usr/bin/env python3
# agg9.py — parse one MetricTable export -> CSV rows (stdout, no header).
# r9-memo SUPERADD-WHY. adapted from tmp/p22pmu/agg_one.py (same parse,
# side map bench-<side>). usage: agg9.py <xml> <tag> <mode> <side> <reps>
import re, sys
from collections import defaultdict
xml, tag, mode, side, reps = sys.argv[1:6]
s = open(xml, encoding='utf-8', errors='replace').read()
fmtmap = {}
for m in re.finditer(r'<(\w+)[^>]*\bid="(\d+)"[^>]*\bfmt="([^"]*)"', s):
    fmtmap[m.group(2)] = m.group(3)
want = {'base': 'bench-base', 'l9': 'bench-l9', 'mix1': 'bench-mix1',
        'union': 'bench-union', 'fn16': 'bench-shuf-fn16',
        'fn64': 'bench-shuf-fn64', 'fn128': 'bench-shuf-fn128',
        'align64': 'bench-shuf-align64'}[side]
rows = re.findall(r'<row>(.*?)</row>', s)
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
