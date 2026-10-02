#!/usr/bin/env python3
# join9.py — cycle-weighted global bottleneck fractions per run.
# adapted from tmp/p22pmu/join_bn.py (r9-memo SUPERADD-WHY).
import re, glob, sys
from collections import defaultdict
pat = sys.argv[1] if len(sys.argv) > 1 else 'tmp/r9memo/pmu/exp/bottlenecks-*.xml'
for xml in sorted(glob.glob(pat)):
    s = open(xml, encoding='utf-8', errors='replace').read()
    fmtmap = {m.group(2): m.group(3) for m in re.finditer(r'<(\w+)[^>]*\bid="(\d+)"[^>]*\bfmt="([^"]*)"', s)}
    tag = xml.split('/')[-1][:-4]
    want = {'base': 'bench-base', 'l9': 'bench-l9', 'mix1': 'bench-mix1',
            'union': 'bench-union'}[[k for k in ('base', 'l9', 'mix1', 'union') if f'-{k}-' in tag][0]]
    cyc = defaultdict(float)
    frac = defaultdict(lambda: defaultdict(float))
    for r in re.findall(r'<row>(.*?)</row>', s):
        th = re.search(r'<thread[^>]*?(?:fmt="([^"]*)"|ref="(\d+)")', r)
        thn = th.group(1) if th and th.group(1) is not None else (fmtmap.get(th.group(2), '') if th else '')
        if want not in thn:
            continue
        t = re.search(r'<start-time[^>]*?(?:id="(\d+)"|ref="(\d+)")', r)
        key = (t.group(1) or t.group(2)) if t else None
        st = [m.group(1) if m.group(1) is not None else fmtmap.get(m.group(2), '?')
              for m in re.finditer(r'<string(?:[^>]*\bid="\d+")?[^>]*?(?:fmt="([^"]*)"|ref="(\d+)")[^>]*/?>', r)]
        dec = re.search(r'<fixed-decimal[^>]*>([0-9.eE+-]+)</fixed-decimal>', r)
        if not key or len(st) < 2 or not dec:
            continue
        if st[0] == 'cycle':
            cyc[key] += float(dec.group(1))
        else:
            frac[key][st[0]] += float(dec.group(1))
    tot = defaultdict(float)
    C = sum(cyc.values())
    for t, c in cyc.items():
        for m, v in frac[t].items():
            tot[m] += v * c
    fr = {m: tot[m] / C if C else 0 for m in ['useful', 'delivery', 'discarded', 'processing']}
    print('%-24s Cyc=%.4g %s (sum=%.4f)' % (tag, C, ' '.join('%s=%.4f' % (k, fr[k]) for k in fr), sum(fr.values())))
