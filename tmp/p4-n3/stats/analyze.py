#!/usr/bin/env python3
"""P4-N3 distribution analysis: scan-length/count histograms from N3LOG sweep."""
import glob
import os
import sys
from collections import Counter, defaultdict

STATSDIR = os.path.dirname(os.path.abspath(__file__))


def parse(fn):
    u19, owned, u27 = [], [], []
    with open(fn) as f:
        for line in f:
            p = line.split()
            if not p:
                continue
            tag = p[0]
            kv = {}
            for tok in p[1:]:
                if "=" in tok:
                    k, v = tok.split("=", 1)
                    kv[k] = v
            if tag == "U19":
                u19.append(kv)
            elif tag == "OWNED":
                owned.append(kv)
            elif tag == "U27":
                u27.append(kv)
    return u19, owned, u27


def ibins(sizes):
    b = Counter()
    for s in sizes:
        s = int(s)
        if s <= 16:
            b["<=16"] += 1
        elif s <= 256:
            b["17-256"] += 1
        elif s <= 4096:
            b["257-4K"] += 1
        elif s <= 65536:
            b["4K-64K"] += 1
        elif s <= 262144:
            b["64K-256K"] += 1
        else:
            b[">256K"] += 1
    return dict(b)


print("# P4-N3 scan distributions (bench corpus, base dd4517a1 + TEMP probes)")
cells = sorted(glob.glob(os.path.join(STATSDIR, "sweep-*.log")))
tot_calls = Counter()
tot_bytes = Counter()
for fn in cells:
    cell = os.path.basename(fn)[len("sweep-"):-len(".log")]
    u19, owned, u27 = parse(fn)
    tot_calls["U19"] += len(u19)
    tot_calls["OWNED"] += len(owned)
    tot_calls["U27"] += len(u27)
    tot_bytes["U19"] += sum(int(r["size"]) for r in u19)
    tot_bytes["OWNED"] += sum(int(r["size"]) for r in owned if r.get("exit") == "scan")
    tot_bytes["U27"] += sum(int(r["size"]) for r in u27)
    print(f"\n## {cell}: U19x{len(u19)} OWNEDx{len(owned)} U27x{len(u27)}")
    if u19:
        sizes = Counter(r["size"] for r in u19)
        print(f"  U19 sizes={dict(sizes)} k={[r['k'] for r in u19][:3]}"
              f"{'...' if len(u19) > 3 else ''} mn={sorted(set(r['mn'] for r in u19))}")
        print(f"  U19 fb(pos of 2nd run)={[r['fb'] for r in u19][:6]} "
              f"fs(1st short-run end)={[r['fs'] for r in u19][:6]}")
        grp = Counter((r["ptr"], r["size"]) for r in u19)
        print(f"  U19 distinct(ptr,size)={len(grp)} maxrepeat={max(grp.values())} "
              f"groups={sorted(grp.values(), reverse=True)}")
        full = sum(int(r["size"]) for r in u19)
        # predicate-only cost: stop at max(fb,fs)+1 (k>=2 known at fb, mn<3 at fs)
        pred = sum(min(int(r["size"]), max(int(r["fb"]), int(r["fs"])) + 1) for r in u19)
        print(f"  U19 bytes_full={full} bytes_predicate_exit={pred} "
              f"save={(1 - pred / full) * 100:.2f}%")
    if owned:
        print(f"  OWNED exits={dict(Counter(r.get('exit') for r in owned))}")
        for r in owned:
            if r.get("exit") == "scan":
                print(f"    scan size={r['size']} runs={r['runs']} maxr={r['maxr']} "
                      f"fresh={r['fresh']} fr={r['fr']} r3={r['r3']} pred={r['pred']}")
    if u27:
        print(f"  U27 exits={dict(Counter(r.get('exit') for r in u27))}")
        for r in u27:
            print(f"    size={r['size']} it={r.get('it')} nl={r.get('nl')} "
                  f"maxr={r.get('maxr')} tc={r.get('tc', '-')}")
print(f"\n## TOTALS calls={dict(tot_calls)} "
      f"bytes_scanned={dict(tot_bytes)}")
print("## size-bin histogram (all calls):")
all_sizes = []
for fn in cells:
    u19, owned, u27 = parse(fn)
    all_sizes += [r["size"] for r in u19] + [r["size"] for r in owned] + [r["size"] for r in u27]
print(f"  {ibins(all_sizes)} n={len(all_sizes)}")
