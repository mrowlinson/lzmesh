import glob, statistics, sys
MIB = 1048576
def load(d):
    cells = {}
    for fn in sorted(glob.glob(f"{d}/run*.tsv")):
        for line in open(fn):
            if line.startswith("#"): continue
            p = line.rstrip("\n").split("\t")
            if len(p) != 6: continue
            c, lv, op, inb, outb, ns = p[0], int(p[1]), p[2], int(p[3]), int(p[4]), int(p[5])
            if ns == 0: continue
            num = inb if op == "enc" else outb
            cells.setdefault((c, lv, op), []).append(num / MIB / (ns / 1e9))
    return cells
import re
base, opt = load(sys.argv[1]), load(sys.argv[2])
hdr_re = re.compile(r"--- (\S+) (\w+) ---")
cell_re = re.compile(r"L(\d): base \S+ \(\S+-\S+\) opt \S+ \(\S+-\S+\) uplift (\S+)% n=\d+/\d+")
filed, corp, op = {}, None, None
for line in open(sys.argv[3]):
    h = hdr_re.search(line)
    if h: corp, op = h.group(1), h.group(2); continue
    m = cell_re.search(line)
    if m and corp: filed[(corp, int(m.group(1)), op)] = m.group(2)
fails = 0
for k in sorted(filed):
    calc = f"{(statistics.median(opt[k])-statistics.median(base[k]))/statistics.median(base[k])*100:+.1f}"
    if calc != filed[k]:
        fails += 1
        print(f"FAIL {k}: filed {filed[k]} calc {calc}")
print(f"{sys.argv[4]}-UPLIFT: {'EXACT-24/24' if fails == 0 else f'{fails} FAILS'}")
