#!/usr/bin/env python3
"""tab_edges.py — own tabulator: guard/T4 edges from *_hist.txt (own files).
Prints combined counts for edge values + per-file details. No sibling reads."""
import glob, re, collections
files = sorted(glob.glob("*_hist.txt"))
# parse lines like "A-T3 n=530: 1:27 2:14 ..."
pat = re.compile(r"^(\S+) n=(\d+)(?::\s*(.*))?$")
combined = collections.defaultdict(collections.Counter)
perfile = {}
for f in files:
    d = {}
    for line in open(f):
        line = line.strip()
        m = pat.match(line)
        if not m: continue
        site, n, rest = m.group(1), int(m.group(2)), m.group(3) or ""
        c = collections.Counter()
        for tok in rest.split():
            if ":" in tok:
                k, v = tok.split(":")
                try: c[int(k)] = int(v)
                except ValueError: pass
        d[site] = c
        if not site.startswith("WP-"):
            combined[site].update(c)
    perfile[f] = d

def edge(site, vals):
    c = combined[site]
    return " ".join(f"{v}:{c.get(v,0)}" for v in vals)

print("== COMBINED (all hist files incl reps) ==")
for s in ["A-T3","A-T1","A-T2","B-T3","B-T1","B-T2","T4-1","T4-2","T4-3","T4-4","T4-5","T4-6"]:
    tot = sum(combined[s].values())
    print(f"{s} total={tot} | #15-edge 13,14,15,16,17: {edge(s,[13,14,15,16,17])} | #7-edge 5,6,7,8,9: {edge(s,[5,6,7,8,9])} | T4-edge 2,3,4,5,6,7: {edge(s,[2,3,4,5,6,7])} | zero0:{combined[s].get(0,0)}")
print()
print("== FILES ==", len(files))
for f in files:
    print(f)
