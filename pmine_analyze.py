#!/usr/bin/env python3
"""pmine A4: offline log mining for pmirror3 go/no-go (MEASUREMENT ONLY).

Inputs (scratch copies, read-only sources):
  fresh-tip.tsv / fresh-v1.tsv / heldout-tip.tsv / heldout-v1.tsv / census2-v1repro.tsv
      dual-driver TSVs: tag lvl n plen alen plen-alen ok1 ok2 ok3 (viol = plen>alen)
  prof4-e09.tsv  (pmirror2 profiler, e09): tag lvl n base (legplen eq)x8 features13
      legs (bare9 v1 set): 0 LAG0|TC1|SB0, 1 F2NS, 2 F3NS, 3 TC1,
                           4 TC1|TC2|TC4, 5 RUN2, 6 RSPAN3, 7 RSPAN3|RMO3
      features: distinct ent zf w8 w4 prt nl sdist w16 w8b dead far szf
  prof3-e05.tsv  (e05): tag lvl n base leg0 eq0 features10
      features: distinct ent zf w8 w4 prt nl sdist w16 w8b

NO holdout2 files are read anywhere in this lane.
Usage: PMINE_DATA=<dir with TSVs> python3 pmine_analyze.py
"""
import os, sys, collections
import numpy as np

D = os.environ.get("PMINE_DATA", "/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pmine/tmp-api-tmp/data")
LEG9 = ["LAG0|TC1|SB0", "F2NS", "F3NS", "TC1", "TC1|TC2|TC4", "RUN2", "RSPAN3", "RSPAN3|RMO3"]
SMALL = 256 * 1024

def load_dual(name):
    d = {}
    for ln in open(os.path.join(D, name)):
        f = ln.rstrip("\n").split("\t")
        if len(f) < 9: continue
        d[(f[0], f[1])] = dict(n=int(f[2]), plen=int(f[3]), alen=int(f[4]))
    return d

def load_prof(name, nlegs, featnames):
    rows = []
    for ln in open(os.path.join(D, name)):
        f = ln.rstrip("\n").split("\t")
        r = dict(tag=f[0], lvl=f[1], n=int(f[2]), base=int(f[3]),
                 legs=[int(f[4 + 2 * i]) for i in range(nlegs)],
                 eqs=[int(f[5 + 2 * i]) for i in range(nlegs)])
        off = 4 + 2 * nlegs
        for j, fn in enumerate(featnames):
            r[fn] = float(f[off + j])
        rows.append(r)
    return rows

def src_of(tag):
    if tag.startswith("fresh-"): return "fresh"
    if tag.startswith("gen-") or tag.startswith("vec-"): return "census"
    return "heldout"

# ---------------- labels ----------------
fresh_tip, fresh_v1 = load_dual("fresh-tip.tsv"), load_dual("fresh-v1.tsv")
held_tip, held_v1 = load_dual("heldout-tip.tsv"), load_dual("heldout-v1.tsv")
cen = load_dual("census2-v1repro.tsv")

def bed_stats(name, tip, v1):
    cells = len(tip)
    viols = {k: v for k, v in tip.items() if v["plen"] > v["alen"]}
    fixed = {k for k in viols if v1[k]["plen"] <= tip[k]["alen"]}
    by_lvl = collections.Counter(k[1] for k in viols)
    by_lvl_fix = collections.Counter(k[1] for k in fixed)
    print(f"{name}: cells={cells} tip_viols={len(viols)} v1_fixed={len(fixed)} "
          f"v1_viols={len(viols)-len(fixed)} viols_by_lvl={dict(by_lvl)} fixed_by_lvl={dict(by_lvl_fix)}")
    return viols, fixed

f_viols, f_fixed = bed_stats("fresh", fresh_tip, fresh_v1)
h_viols, h_fixed = bed_stats("heldout", held_tip, held_v1)
c_viols = {k: v for k, v in cen.items() if v["plen"] > v["alen"]}
print(f"census2(v1repro): cells={len(cen)} viols={len(c_viols)}")

RESIST5 = {("fresh-doc-013-079", "e09"), ("fresh-doc-042-072", "e09"),
           ("fresh-doc-062-076", "e09"), ("fresh-doc-115-060", "e09"),
           ("fresh-ml-ggml-vocab-deepseek-llm-007", "e09")}
print("fresh resisters still viol in v1 (expect the 5):",
      sorted(k for k in f_viols if k not in f_fixed))

# ---------------- prof4 e09 rows + join ----------------
FEAT4 = ["distinct", "ent", "zf", "w8", "w4", "prt", "nl", "sdist", "w16", "w8b", "dead", "far", "szf"]
rows = load_prof("prof4-e09.tsv", 8, FEAT4)
tip_all = dict(fresh_tip); tip_all.update(held_tip)
mism = 0
for r in rows:
    r["src"] = src_of(r["tag"])
    t = tip_all.get((r["tag"], "e09")) or cen.get((r["tag"], "e09"))
    r["alen"] = t["alen"] if t else None
    r["tip_plen"] = t["plen"] if t else None
    if t and r["base"] != t["plen"]:
        mism += 1
        if mism <= 3: print("  base!=tip:", r["tag"], r["base"], t["plen"])
    r["best"] = min([l for l in r["legs"] if l] + [r["base"]])
    r["winner"] = min((l for l in r["legs"] if l), default=None, key=lambda x: (x, r["legs"].index(x))) \
        if r["legs"] else None
    # argmin leg index (lowest index wins ties)
    bi = min(range(8), key=lambda i: (r["legs"][i] if r["legs"][i] else 1 << 62, i))
    r["win_idx"] = bi if r["legs"][bi] and r["legs"][bi] < r["base"] else -1
    r["viol"] = r["alen"] is not None and r["base"] > r["alen"]
    r["fixed_by_leg"] = r["viol"] and r["best"] <= r["alen"]
    r["ratio"] = r["base"] / r["n"] if r["n"] else 0.0
print(f"prof4 rows={len(rows)} by_src={dict(collections.Counter(r['src'] for r in rows))} base!=tip mismatches={mism}")
unmatched = [r["tag"] for r in rows if r["alen"] is None]
print(f"rows without alen join: {len(unmatched)} {unmatched[:5]}")

# ---------------- (2) winning-leg histogram ----------------
print("\n== (2) WINNING-LEG HISTOGRAM (prof4 e09, 8 v1 legs) ==")
for scope, sel in [("fresh", lambda r: r["src"] == "fresh"),
                   ("heldout", lambda r: r["src"] == "heldout"),
                   ("tuning fresh+heldout", lambda r: r["src"] in ("fresh", "heldout"))]:
    fixes = [r for r in rows if sel(r) and r["fixed_by_leg"]]
    fixwin = collections.Counter()
    for r in fixes:
        cand = [i for i in range(8) if 0 < r["legs"][i] <= r["alen"]]
        w = min(cand, key=lambda i: (r["legs"][i], i))
        fixwin[w] += 1
    saves = [r for r in rows if sel(r) and r["win_idx"] >= 0]
    savewin = collections.Counter(r["win_idx"] for r in saves)
    tot_f = len(fixes)
    top2 = sum(c for _, c in fixwin.most_common(2))
    print(f"-- {scope}: violation fixes={tot_f} saves>=1B cells={len(saves)}")
    for i in range(8):
        print(f"   leg{i} {LEG9[i]:14s} fixes={fixwin.get(i,0):3d} saves={savewin.get(i,0):3d}")
    print(f"   top2 fixes cover {top2}/{tot_f} = {100.0*top2/max(tot_f,1):.1f}%  (PASS needs >=90%)")
    sole = collections.Counter()
    for r in fixes:
        cand = [i for i in range(8) if 0 < r["legs"][i] <= r["alen"]]
        if len(cand) == 1: sole[cand[0]] += 1
    print(f"   sole-fixer legs: {dict(sorted(sole.items()))}")
    if scope == "fresh":
        print("   fresh fixes not won by best leg<=alen:", [r["tag"] for r in fixes if r["win_idx"] < 0])

# cross-check: prof-leg fixes vs bed v1-fixed (dispatch cells beyond profiler window/legs)
prof_fixed = {(r["tag"], "e09") for r in rows if r["fixed_by_leg"]}
bed_fixed_e09 = {k for k in f_fixed | h_fixed if k[1] == "e09"}
print(f"\nprof4 e09 leg-fixes={len(prof_fixed)} bed v1-fixed e09 cells={len(bed_fixed_e09)} "
      f"prof-only={sorted(prof_fixed-bed_fixed_e09)[:6]} bed-only={sorted(bed_fixed_e09-prof_fixed)[:10]}")

# generous bound for (2): best PAIR by membership coverage (cell counts for a leg
# if that leg alone <= alen). If even this <90%, no top-2 reading passes.
print("\n== (2) generous membership bound: max over leg pairs of fix coverage ==")
import itertools
for scope, sel in [("fresh", lambda r: r["src"] == "fresh"),
                   ("tuning", lambda r: r["src"] in ("fresh", "heldout"))]:
    fixes = [r for r in rows if sel(r) and r["fixed_by_leg"]]
    memb = [collections.Counter(i for i in range(8) if 0 < r["legs"][i] <= r["alen"]) for r in fixes]
    mcount = collections.Counter()
    for c in memb: mcount.update(c.keys())
    best_pair, best_cov = None, -1
    for a, b in itertools.combinations(range(8), 2):
        cov = sum(1 for c in memb if a in c or b in c)
        if cov > best_cov: best_pair, best_cov = (a, b), cov
    print(f"{scope}: membership fixes per leg={dict(sorted(mcount.items()))} "
          f"best pair {best_pair} covers {best_cov}/{len(fixes)} = {100.0*best_cov/max(len(fixes),1):.1f}%")

# ---------------- (1) gate fire rate, prof-feature approximation ----------------
def gate_approx(r, szf_key):
    if r["n"] < 136: return 0
    if r["sdist"] < 48: return 0
    if not (0.004 <= r["w8"] <= 0.90): return 0
    if r["w16"] <= 0 and not (r[szf_key] >= 0.10 and r["ratio"] <= 0.15): return 0
    if r["ent"] >= 6.5 and r[szf_key] <= 0.02 and r["prt"] >= 0.55: return 0
    return 1

print("\n== (1) GATE FIRE (prof-cols approximation of shipped gate; exact replica in pmine_gate.py) ==")
def fire_table(label, sel, szf_key):
    sub = [r for r in rows if sel(r)]
    elig = [r for r in sub if 1024 <= r["n"] < 8 * 1024 * 1024]
    for nm, grp in [("all", sub), ("elig[1K,8M)", elig)]:
        if not grp: continue
        ff = sum(gate_approx(r, szf_key) for r in grp)
        fb = sum(r["n"] for r in grp if gate_approx(r, szf_key))
        tb = sum(r["n"] for r in grp)
        print(f"{label} {nm:12s} files {ff}/{len(grp)} = {100.0*ff/len(grp):.1f}%  "
              f"bytes {fb}/{tb} = {100.0*fb/max(tb,1):.1f}%")

fire_table("e09 fresh<256K", lambda r: r["src"] == "fresh" and r["n"] < SMALL, "szf")
fire_table("e09 census<256K", lambda r: r["src"] == "census" and r["n"] < SMALL, "szf")
fire_table("e09 heldout<256K", lambda r: r["src"] == "heldout" and r["n"] < SMALL, "szf")
fire_table("e09 combined<256K", lambda r: r["n"] < SMALL, "szf")
fire_table("e09 census-all", lambda r: r["src"] == "census", "szf")
fire_table("e09 fresh-all", lambda r: r["src"] == "fresh", "szf")

FEAT3 = ["distinct", "ent", "zf", "w8", "w4", "prt", "nl", "sdist", "w16", "w8b"]
rows5 = load_prof("prof3-e05.tsv", 1, FEAT3)
for r in rows5:
    r["src"] = src_of(r["tag"])
    r["ratio"] = r["base"] / r["n"] if r["n"] else 0.0
rows_bak = rows
rows = rows5
fire_table("e05 fresh<256K", lambda r: r["src"] == "fresh" and r["n"] < SMALL, "zf")
fire_table("e05 census<256K", lambda r: r["src"] == "census" and r["n"] < SMALL, "zf")
fire_table("e05 combined<256K", lambda r: r["n"] < SMALL, "zf")
rows = rows_bak
print("note: prof features use sampler stride n>>13 / WW128NW48; shipped gate uses n>>11 / WW80NW24 "
      "(exact replica separately). ent here is full-scan entropy, shipped uses sampled entropy.")

# ---------------- (3) separability on prof input features ----------------
print("\n== (3) SEPARABILITY: fresh e09 prof4 universe, input features ==")
fresh9 = [r for r in rows if r["src"] == "fresh"]
pos_keys = {(r["tag"], "e09") for r in fresh9 if (r["tag"], "e09") in f_fixed}
viol_keys = {(r["tag"], "e09") for r in fresh9 if (r["tag"], "e09") in f_viols}
neg = [r for r in fresh9 if (r["tag"], "e09") not in f_viols]
pos = [r for r in fresh9 if (r["tag"], "e09") in pos_keys]
resist_in = [r for r in fresh9 if (r["tag"], "e09") in viol_keys and (r["tag"], "e09") not in pos_keys]
print(f"universe fresh e09 prof4: N={len(fresh9)} positives(v1-fixed)={len(pos)} "
      f"negatives(non-viol)={len(neg)} resisters_in_universe={len(resist_in)}")
print(f"bed f_fixed=39 total; e09 in-universe={len(pos_keys)}; missing-from-universe (dispatch >=8MiB etc.)="
      f"{sorted(k for k in f_fixed if k[1]=='e09' and k not in {(r['tag'],'e09') for r in fresh9})}; "
      f"non-e09 fixed={sorted(k for k in f_fixed if k[1]!='e09')}")

FEATS = ["distinct", "ent", "zf", "w8", "w4", "prt", "nl", "sdist", "w16", "dead", "far", "szf", "ratio", "n"]
uni = pos + neg
y = np.array([1] * len(pos) + [0] * len(neg))
X = np.array([[r[f] for f in FEATS] for r in uni], dtype=float)
P, Nneg = int(y.sum()), int((1 - y).sum())
N = len(uni)
print(f"P={P} Nneg={Nneg} N={N} prevalence={P/N:.3f}")

def thresholds(col, k=40):
    qs = np.quantile(col, np.linspace(0.02, 0.98, k))
    return sorted(set(float(q) for q in qs))

rules = []  # (feat_idx, thresh, dir) dir=+1 fire if x>=t, -1 if x<=t
masks = []
for fi in range(len(FEATS)):
    for t in thresholds(X[:, fi]):
        for d in (+1, -1):
            m = (X[:, fi] >= t) if d > 0 else (X[:, fi] <= t)
            if m.sum() == 0 or m.sum() == N: continue
            rules.append((fi, t, d)); masks.append(m)
M = np.array(masks)  # R x N bool
print(f"single rules(prefire masks)={len(rules)}")

def eval_mask(m):
    tp = int((m & (y == 1)).sum()); fp = int((m & (y == 0)).sum())
    return tp / P, (tp + fp) / N, fp / max(Nneg, 1)

best_single_fire = None; best_single_recall = None
for i, (fi, t, d) in enumerate(rules):
    rec, fire, fpr = eval_mask(M[i])
    if rec >= 0.80 and (best_single_fire is None or fire < best_single_fire[0]):
        best_single_fire = (fire, rec, fpr, FEATS[fi], t, d)
    if fire <= 0.05 and (best_single_recall is None or rec > best_single_recall[0]):
        best_single_recall = (rec, fire, fpr, FEATS[fi], t, d)
print(f"best SINGLE @recall>=0.80: fire/recall/fpr/feat/thr/dir = {best_single_fire}")
print(f"best SINGLE @fire<=0.05: recall/fire/fpr/feat/thr/dir = {best_single_recall}")

# shipped-gate rule point (approx on prof cols) in same universe
gm = np.array([gate_approx(r, "szf") for r in uni], dtype=bool)
rec, fire, fpr = eval_mask(gm)
print(f"shipped gate(approx) on universe: recall={rec:.3f} fire={fire:.3f} fpr={fpr:.3f} "
      f"resisters fired={sum(gate_approx(r,'szf') for r in resist_in)}/{len(resist_in)}")

# depth-2: root rule splits universe; each child = none/all/single-rule.
# Per child precompute (tp,fp) for every rule via matmul; combine frontiers.
Mf = M.astype(float)
posv = (y == 1).astype(float); negv = (y == 0).astype(float)
need_tp = int(np.ceil(0.80 * P))

def child_options(child_mask):
    cp = child_mask & (y == 1); cn = child_mask & (y == 0)
    tp_r = Mf @ cp.astype(float); fp_r = Mf @ cn.astype(float)
    opts = [(0, 0, -1), (int(cp.sum()), int(cn.sum()), -2)]  # none, all
    for i in range(len(rules)):
        opts.append((int(round(tp_r[i])), int(round(fp_r[i])), i))
    # pareto: for each tp keep min fp
    best = {}
    for tp, fp, ri in opts:
        if tp not in best or fp < best[tp][0]: best[tp] = (fp, ri)
    return sorted((tp, fp, ri) for tp, (fp, ri) in best.items())

best_d2_fire = None; best_d2_recall = None
best_d2_desc = None
for ri, (fi, t, d) in enumerate(rules):
    left = M[ri]; right = ~left
    if left.sum() < 2 or right.sum() < 2: continue
    lo = child_options(left); ro = child_options(right)
    # right frontier: suffix min fp by tp
    ro_sorted = sorted(ro, key=lambda z: z[0])
    suf = []
    cur = None
    for tp, fp, rj in reversed(ro_sorted):
        if cur is None or fp < cur[0]: cur = (fp, rj, tp)
        suf.append((tp, cur[0], cur[1], cur[2]))
    suf_min = {}
    for tp, fp, rj, atp in suf:
        if tp not in suf_min: suf_min[tp] = (fp, rj, atp)
    r_tps = sorted(suf_min.keys())
    # (b) max recall at fire<=5% via full cross-product of pareto options
    cap = int(0.05 * N)
    for ltp, lfp, li in lo:
        for rtp2, rfp2, rj2 in ro:
            if ltp + lfp + rtp2 + rfp2 <= cap:
                rec2 = (ltp + rtp2) / P
                if best_d2_recall is None or rec2 > best_d2_recall[0]:
                    best_d2_recall = (rec2, (ltp + rtp2 + lfp + rfp2) / N, (lfp + rfp2) / Nneg)
    for ltp, lfp, li in lo:
        need_r = need_tp - ltp
        if need_r <= 0:
            rtp, rfp, rj, ratp = (0, 0, -1, 0)
        else:
            cand = [x for x in r_tps if x >= need_r]
            if not cand: continue
            rtp = min(cand, key=lambda x: suf_min[x][0])
            rfp, rj, ratp = suf_min[rtp]
        tot_tp = ltp + rtp; tot_fp = lfp + rfp
        fire2 = (tot_tp + tot_fp) / N; rec2 = tot_tp / P
        if best_d2_fire is None or fire2 < best_d2_fire[0]:
            best_d2_fire = (fire2, rec2, tot_fp / Nneg)
            best_d2_desc = (fi, t, d, li, rj)
        if fire2 <= 0.05 and (best_d2_recall is None or rec2 > best_d2_recall[0]):
            best_d2_recall = (rec2, fire2, tot_fp / Nneg)
print(f"best DEPTH2 @recall>=0.80 (need_tp={need_tp}): fire/recall/fpr = {best_d2_fire} desc(rootfeat,thr,dir,leftRule,rightRule)={best_d2_desc}")
if best_d2_desc:
    fi, t, d, li, rj = best_d2_desc
    def rd(i):
        return "none" if i == -1 else ("all" if i == -2 else f"{FEATS[rules[i][0]]}{'>=' if rules[i][2]>0 else '<='}{rules[i][1]:.6g}")
    print(f"   root: {FEATS[fi]}{'>=' if d>0 else '<='}{t:.6g} | left(fire-side)={rd(li)} right={rd(rj)}")
print(f"best DEPTH2 @fire<=0.05: recall/fire/fpr = {best_d2_recall}")
print(f"PASS(3) needs fire<=0.05 AND recall>=0.80 simultaneously (single or depth-2).")

# all-39 recall cap with e09 input features (files not in prof4 count as misses)
prof_by_tag = {r["tag"]: r for r in rows}
have = [k for k in f_fixed if (k[0], "e09") in {(r["tag"], "e09") for r in rows}]
print(f"all-39: files present in prof4 e09 rows = {sum(1 for k in f_fixed if k[0] in prof_by_tag)}/39 "
      f"missing files={[k for k in f_fixed if k[0] not in prof_by_tag]}")
