#!/usr/bin/env python3
# join_bn.py — cycle-weighted global bottleneck fractions per bottlenecks run.
# Joins MetricTable rows on start-time id: frac_global = sum(frac_t * cyc_t)/sum(cyc).
import re, glob
from collections import defaultdict
for xml in sorted(glob.glob('tmp/p22pmu/exp/bottlenecks-*.xml')):
    s = open(xml, encoding='utf-8', errors='replace').read()
    fmtmap = {m.group(2): m.group(3) for m in re.finditer(r'<(\w+)[^>]*\bid="(\d+)"[^>]*\bfmt="([^"]*)"', s)}
    tag = xml.split('/')[-1][:-4]
    want = 'orc_loop' if '-orc-' in tag else ('port_loop_nolazy' if 'nolazy' in tag else 'port_loop')
    cyc = defaultdict(float)
    frac = defaultdict(lambda: defaultdict(float))
    for r in re.findall(r'<row>(.*?)</row>', s):
        th = re.search(r'<thread[^>]*?(?:fmt="([^"]*)"|ref="(\d+)")', r)
        thn = th.group(1) if th and th.group(1) is not None else (fmtmap.get(th.group(2), '') if th else '')
        isno = 'nolazy' in thn
        if want == 'port_loop' and ('port_loop' not in thn or isno):
            continue
        if want != 'port_loop' and want not in thn:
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
    fr = {m: tot[m] / C for m in ['useful', 'delivery', 'discarded', 'processing']}
    print('%-22s Cyc=%.4g %s (sum=%.4f)' % (tag, C, ' '.join('%s=%.4f' % (k, fr[k]) for k in fr), sum(fr.values())))
