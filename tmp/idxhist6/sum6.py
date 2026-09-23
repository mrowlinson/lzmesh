#!/usr/bin/env python3
# sum6: compact hist summary. terse.
import sys, glob, os, collections
for p in sorted(sys.argv[1:] if len(sys.argv)>1 else glob.glob("hist/*.txt")):
    if not os.path.isfile(p): continue
    base = os.path.basename(p)
    counts = {}; hits = collections.Counter(); avals = []; bvals = []
    slide = "?"; locs = "?"; stops = "?"; ec = "?"
    for ln in open(p):
        t = ln.split()
        if not t: continue
        if t[0] == "#" and ln.startswith("# slide="):
            for kv in ln[2:].split():
                k, _, v = kv.partition("=")
                if k == "slide": slide = v
                elif k == "locs1": locs = v
                elif k == "stops": stops = v
                elif k == "exit": ec = v
        elif t[0] == "C": counts[t[1]] = int(t[2])
        elif t[0] == "H":
            site = t[1]; d = dict(kv.split("=") for kv in t[2:] if "=" in kv)
            idx = int(d.get("x23", -1)); x8 = d.get("x8", "?")
            ph = d.get("phase", "?")
            aux = f"x8={x8}/x9={d.get('x9','?')}/x19={d.get('x19','?')}/x25={d.get('x25','?')}"
            hits[(site, idx, ph)] += 1
            (avals if site == "A_c15" else bvals).append((idx, aux, ph))
    a = counts.get("A_c15",0); b = counts.get("B_c15",0)
    at = (counts.get("A_T3",0),counts.get("A_T1",0),counts.get("A_c7",0),counts.get("A_T2",0))
    bt = (counts.get("B_T3",0),counts.get("B_T1",0),counts.get("B_c7",0),counts.get("B_T2",0))
    def fmt(vs):
        c = collections.Counter(v[0] for v in vs)
        return " ".join(f"{k}:{c[k]}" for k in sorted(c)) or "-"
    print(f"{base} slide={slide} locs={locs} stops={stops} exit={ec} A={a}[{fmt(avals)}] T={at} B={b}[{fmt(bvals)}] T={bt}")
    for v, aux, ph in avals + bvals:
        print(f"    idx={v} ph={ph} {aux}")
