#!/usr/bin/env python3
# T2 lean upper-bound: warmed-base vs std-base medians per cell, R27 gate n=35.
# Same tip binary family (tippgo), adjacent runs => absolute rig gap per cell.
import statistics as st

def load(pat):
    cells = {}
    for r in (1, 2, 3, 4, 5):
        with open(pat % r) as f:
            for line in f:
                if line.startswith('#') or not line.strip():
                    continue
                p = line.rstrip('\n').split('\t')
                # file level op size out ns...
                key = (p[0].split('-')[0], p[1], p[2])
                vals = [float(x) for x in p[5:]]
                cells.setdefault(key, []).extend(vals)
    return {k: st.median(v) for k, v in cells.items()}

w = load('w_base%d.tsv')
s = load('s_base%d.tsv')
print('cell\tstd_med\tw_med\twarm_gap%')
for k in sorted(s):
    sv, wv = s[k], w[k]
    print('%s-L%s-%s\t%.0f\t%.0f\t%+.2f' % (k[0], k[1], k[2], sv, wv, 100*(sv-wv)/sv))
