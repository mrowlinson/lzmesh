#!/usr/bin/env python3
# verify6: global gate check over all hist + walks. terse.
import glob, os, collections, struct
H = "hist"; fails = []; nrun = 0
for p in sorted(glob.glob(f"{H}/*.txt")):
    nrun += 1
    counts = {}; avals = []; bvals = []
    for ln in open(p):
        t = ln.split()
        if not t: continue
        if t[0] == "C": counts[t[1]] = int(t[2])
        elif t[0] == "H":
            d = dict(kv.split("=") for kv in t[2:] if "=" in kv)
            (avals if t[1]=="A_c15" else bvals).append(int(d["x23"]))
            if d.get("phase") != "dec": fails.append(f"{p}: phase={d.get('phase')}")
    b = os.path.basename(p)
    for s, vs in (("A", avals), ("B", bvals)):
        c15 = counts.get(f"{s}_c15", 0)
        t3, t1, c7, t2 = (counts.get(f"{s}_T3",0), counts.get(f"{s}_T1",0),
                          counts.get(f"{s}_c7",0), counts.get(f"{s}_T2",0))
        if c15 != len(vs): fails.append(f"{b}: {s} c15={c15} hits={len(vs)}")
        if not (t3 == t1 == c7): fails.append(f"{b}: {s} T3={t3} T1={t1} c7={c7}")
        if not (t2 <= t3 <= max(c15,0)): fails.append(f"{b}: {s} T2={t2} T3={t3} c15={c15}")
        live = [v for v in vs if 1 <= v <= 15]
        if t3 != len(live): fails.append(f"{b}: {s} T3={t3} liven={len(live)} vs={vs}")
        if t2 != len([v for v in vs if 1 <= v <= 7]): fails.append(f"{b}: {s} T2={t2} vs={vs}")
        if any(v <= 0 for v in vs): fails.append(f"{b}: {s} nonpositive {vs}")
        if any(v > 16777216 for v in vs): fails.append(f"{b}: {s} huge {vs}")
    if counts.get("B_c15",0) not in (0,1): fails.append(f"{b}: B={counts.get('B_c15')}")
print(f"runs={nrun} fails={len(fails)}")
for f in fails[:40]: print("FAIL", f)
