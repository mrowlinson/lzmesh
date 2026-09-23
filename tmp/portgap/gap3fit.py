import json
# gap3fit: feature table + single-var split scan for ceiling points.
def kvparse(line):
    return dict(kv.split("=") for kv in line.split()[1:] if "=" in kv)
rows = json.load(open("gap3ceil2.json"))
pts = [r for r in rows if "rmax" in r and r.get("clean_n") == 255]
print(f"solid pts={len(pts)}")
def feats(r):
    gh = kvparse(r["gh"]); fin = kvparse(r["fin0"]); pre = kvparse(r["pre"]) if r["pre"] else {}
    tokc, lenc, litc, distc = (int(x) for x in gh["cnt"].split(","))
    d = {}
    d["bo"] = r["bo"]; d["fo"] = r["fo"]; d["blen"] = r["blen"]; d["rb"] = r["runbyte"]
    d["modes"] = int(gh["modes"]); d["tokc"] = tokc; d["lenc"] = lenc; d["litc"] = litc; d["distc"] = distc
    d["ssm"] = gh["ssm"]; d["llen"] = gh["llen"]
    for k in ("litf","sel","lenf","w0","lu0","mlen","mtake","d","du0","du1","littake"):
        d["f_"+k] = int(fin[k])
    d["f_rec"] = fin["rec"]; d["f_lenu"] = fin["lenu"]; d["f_lb0"] = int(fin["lb0"])
    d["f_lanebp"] = fin["bp"]; d["f_dsym"] = int(fin["dsym"]); d["f_sb"] = int(fin["sb"])
    d["f_suf"] = int(fin["suf"]); d["f_mc"] = int(fin["mc"]); d["f_didx"] = int(fin["didx"])
    for k in ("mlen","mtake","d","run","littake"):
        if k in pre: d["p_"+k] = int(pre[k])
    if "rec" in pre: d["p_rec"] = pre["rec"]
    d["R"] = r["rmax"]; d["take"] = r["take"]; d["O"] = r["rmax"] - r["take"]
    d["B"] = int(fin["lu0"]) + r["rmax"]
    d["wR"] = int(fin["w0"]) + r["rmax"]
    return d
T = [feats(r) for r in pts]
T.sort(key=lambda d: d["O"])
print("sd O R take B wR tokc lenc litc distc bo fo rb w0 lu0 mlen mtake d rec dsym sb suf mc lb0 lanebp")
for r, d in zip(sorted(pts, key=lambda r: r["rmax"]-r["take"]), T):
    print(f"{r['sd']} O={d['O']} R={d['R']} t={d['take']} B={d['B']} wR={d['wR']} tc={d['tokc']} lc={d['lenc']} lic={d['litc']} dc={d['distc']} bo={d['bo']} fo={d['fo']} rb={d['rb']} w0={d['f_w0']} lu0={d['f_lu0']} ml={d['f_mlen']} mt={d['f_mtake']} d={d['f_d']} rec={d['f_rec']} dsym={d['f_dsym']} sb={d['f_sb']} suf={d['f_suf']} mc={d['f_mc']} lb0={d['f_lb0']} bp={d['f_lanebp']}")
# single-var split scan: for each numeric feature, group by value, report O spread within groups
import collections
numkeys = [k for k in T[0] if isinstance(T[0][k], int) and k not in ("R","O","B","wR")]
print("\n--- split scan (feature: ngroups, max within-group O-spread, groups with spread>2) ---")
for k in sorted(numkeys):
    g = collections.defaultdict(list)
    for d in T: g[d[k]].append(d["O"])
    spreads = {v: (min(o), max(o)) for v, o in g.items() if len(o) > 1}
    big = {v: s for v, s in spreads.items() if s[1]-s[0] > 2}
    maxspread = max((s[1]-s[0] for s in spreads.values()), default=0)
    print(f"{k}: ng={len(g)} maxspread={maxspread} big={dict(list(big.items())[:6])}")
# string features
for k in ("ssm","llen","f_rec","f_lenu","f_lanebp","p_rec"):
    g = collections.defaultdict(list)
    for d in T: g[d.get(k)].append(d["O"])
    spreads = {v: (min(o), max(o)) for v, o in g.items() if len(o) > 1}
    big = {v: s for v, s in spreads.items() if s[1]-s[0] > 2}
    maxspread = max((s[1]-s[0] for s in spreads.values()), default=0)
    print(f"{k}: ng={len(g)} maxspread={maxspread} big={dict(list(big.items())[:4])}")
# B-frame: B vs features?
print("\n--- B spread overall:", min(d['B'] for d in T), max(d['B'] for d in T))
print("--- wR spread overall:", min(d['wR'] for d in T), max(d['wR'] for d in T))
