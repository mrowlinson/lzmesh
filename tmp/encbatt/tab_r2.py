#!/usr/bin/env python3
import json, glob, collections, re
PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
pat = collections.Counter(); runfails = []; ss = collections.Counter()
sizes = collections.Counter()
for f in sorted(glob.glob(PR + "/results/encbatt-r2/shard*/findings.jsonl")):
    for line in open(f):
        d = json.loads(line)
        m = re.match(r"s(\d+)-n(\d+)-(\w+)", d["input"])
        sd, sz, pt = int(m.group(1)), int(m.group(2)), m.group(3)
        pat[(pt, d["selector"])] += 1
        ss[(sd, d["selector"])] += 1
        sizes[sz] += 1
        if pt == "run":
            runfails.append((d["input"], d["selector"], d["o_len"], d["p_len"], sz))
print("pattern x sel fails:")
for k in sorted(pat):
    print("  %s %s %d" % (k[0], k[1], pat[k]))
print("run fails:", len(runfails))
for r in runfails[:40]:
    print("  ", r)
print("--- per-seed x sel (fail counts; cells/seed/sel=155) ---")
for sd in range(77):
    print("s%02d %s" % (sd, " ".join("%s=%d" % (s, ss[(sd, s)])
          for s in ("0xe00", "0xe01", "0xe05", "0xe09"))))
print("--- failing sizes range ---")
print("min", min(sizes), "max", max(sizes), "nsizes", len(sizes))
