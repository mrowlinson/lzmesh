#!/usr/bin/env python3
"""pmine A4 (3) parse-feature separability: stock e09 parse moments from
tokdump token dumps (existing dual-tip + tokdump binaries on fresh corpus;
every dump decode-verified == source). Labels from fresh-tip/fresh-v1 TSVs.
Fits: exhaustive single thresholds + depth-2 trees (frontier search).
Universe: fresh e09 cells (315). Positives: bed v1-fixed e09 (32).
Negatives: non-violator e09 cells. Resisters (5) excluded from both;
reported separately. PASS(3) needs fire<=5% at recall>=80%.
Also: combined parse+prof-input features on the prof4 306-file universe.
"""
import os, re, collections
import numpy as np

SCRATCH = os.environ.get("PMINE_SCRATCH", "/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pmine/tmp-api-tmp")
D = os.path.join(SCRATCH, "data")

def load_dual(name, lvl):
    d = {}
    for ln in open(os.path.join(D, name)):
        f = ln.rstrip("\n").split("\t")
        if len(f) >= 9 and f[1] == lvl:
            d[f[0]] = (int(f[2]), int(f[3]), int(f[4]))
    return d

tip = load_dual("fresh-tip.tsv", "e09")
v1 = load_dual("fresh-v1.tsv", "e09")
viols = {k for k, (n, p, a) in tip.items() if p > a}
fixed = {k for k in viols if v1[k][1] <= tip[k][2]}
print(f"fresh e09: cells={len(tip)} tip_viols={len(viols)} v1_fixed={len(fixed)} resisters={sorted(viols-fixed)}")

TOK = re.compile(r"TOK \d+ \d+ \d+ lit=(\d+) len=(\d+) dist=(\d+) sel=\d+")
BLKC = re.compile(r"BLK \d+ COMP ds=(\d+)")
BLKR = re.compile(r"BLK \d+ RAW ds=(\d+)")

def parse_feats(tag, n):
    lit, ln, dist = [], [], []
    comp_b = raw_b = 0
    for line in open(os.path.join(SCRATCH, "toks", tag + ".toks")):
        m = TOK.match(line)
        if m:
            lit.append(int(m.group(1))); ln.append(int(m.group(2))); dist.append(int(m.group(3)))
            continue
        m = BLKC.match(line)
        if m: comp_b += int(m.group(1)); continue
        m = BLKR.match(line)
        if m: raw_b += int(m.group(1))
    lit = np.array(lit, float); ln = np.array(ln, float); dist = np.array(dist, float)
    nt = len(ln)
    f = {}
    f["ntok"] = float(nt)
    f["tok_per_kb"] = nt / n * 1000.0 if n else 0.0
    f["match_tok_frac"] = float((ln > 0).mean()) if nt else 0.0
    ml = ln[ln > 0]
    f["len_mean"] = float(ml.mean()) if len(ml) else 0.0
    f["len_std"] = float(ml.std()) if len(ml) else 0.0
    f["len_p50"] = float(np.median(ml)) if len(ml) else 0.0
    f["frac_len_le3"] = float((ml <= 3).mean()) if len(ml) else 0.0
    f["frac_len_ge16"] = float((ml >= 16).mean()) if len(ml) else 0.0
    f["lit_mean"] = float(lit.mean()) if nt else 0.0
    f["lit_std"] = float(lit.std()) if nt else 0.0
    f["lit_p90"] = float(np.quantile(lit, 0.9)) if nt else 0.0
    f["frac_lit0"] = float((lit == 0).mean()) if nt else 0.0
    f["frac_lit_ge16"] = float((lit >= 16).mean()) if nt else 0.0
    md = dist[(ln > 0) & (dist > 0)]
    ld = np.log2(md) if len(md) else np.array([])
    f["logdist_mean"] = float(ld.mean()) if len(ld) else 0.0
    f["logdist_std"] = float(ld.std()) if len(ld) else 0.0
    if len(md):
        bins = np.floor(np.log2(md)).astype(int)
        _, c = np.unique(bins, return_counts=True)
        p = c / c.sum()
        f["dist_ent"] = float(-(p * np.log2(p)).sum())
        f["frac_dist_lt256"] = float((md < 256).mean())
        f["frac_dist_ge64k"] = float((md >= 65536).mean())
    else:
        f["dist_ent"] = f["frac_dist_lt256"] = f["frac_dist_ge64k"] = 0.0
    f["matched_byte_frac"] = float(ln.sum()) / n if n else 0.0
    f["lit_byte_frac"] = float(lit.sum()) / n if n else 0.0
    f["raw_block_frac"] = raw_b / n if n else 0.0
    f["n"] = float(n)
    f["ratio"] = tip[tag][1] / n if n else 0.0
    return f

FEATS = None
rows = {}
for tag, (n, p, a) in tip.items():
    rows[tag] = parse_feats(tag, n)
FEATS = sorted(rows[next(iter(rows))].keys())
print(f"parse features ({len(FEATS)}): {FEATS}")

def fit(uni_tags, pos_set, feat_of, label):
    pos = [t for t in uni_tags if t in pos_set]
    neg = [t for t in uni_tags if t not in viols_all]
    uni = pos + neg
    y = np.array([1] * len(pos) + [0] * len(neg))
    names = list(feat_of(uni[0]).keys())
    X = np.array([[feat_of(t)[k] for k in names] for t in uni], float)
    P, Nneg, N = int(y.sum()), int((1 - y).sum()), len(uni)
    print(f"\n-- {label}: P={P} Nneg={Nneg} N={N} feats={len(names)}")
    rules, masks = [], []
    for fi in range(len(names)):
        ths = sorted(set(float(q) for q in np.quantile(X[:, fi], np.linspace(0.02, 0.98, 40))))
        for t in ths:
            for d in (+1, -1):
                m = (X[:, fi] >= t) if d > 0 else (X[:, fi] <= t)
                if 0 < m.sum() < N:
                    rules.append((fi, t, d)); masks.append(m)
    M = np.array(masks); Mf = M.astype(float)
    def ev(m):
        tp = int((m & (y == 1)).sum()); fp = int((m & (y == 0)).sum())
        return tp / P, (tp + fp) / N, fp / max(Nneg, 1)
    bs_f = bs_r = None
    for i in range(len(rules)):
        rec, fire, fpr = ev(M[i])
        fi, t, d = rules[i]
        if rec >= 0.80 and (bs_f is None or fire < bs_f[0]): bs_f = (fire, rec, fpr, names[fi], t, d)
        if fire <= 0.05 and (bs_r is None or rec > bs_r[0]): bs_r = (rec, fire, fpr, names[fi], t, d)
    print(f"   SINGLE @recall>=80%: fire/rec/fpr/feat/thr/dir={bs_f}")
    print(f"   SINGLE @fire<=5%: rec/fire/fpr/feat/thr/dir={bs_r}")
    need_tp = int(np.ceil(0.80 * P))
    cap = int(0.05 * N)  # tp+fp <= cap for fire<=5%
    def child_options(cm):
        cp = cm & (y == 1); cn = cm & (y == 0)
        tpr = Mf @ cp.astype(float); fpr_ = Mf @ cn.astype(float)
        opts = [(0, 0, -1), (int(cp.sum()), int(cn.sum()), -2)]
        opts += [(int(round(tpr[i])), int(round(fpr_[i])), i) for i in range(len(rules))]
        best = {}
        for tp, fp, ri in opts:
            if tp not in best or fp < best[tp][0]: best[tp] = (fp, ri)
        return sorted((tp, fp, ri) for tp, (fp, ri) in best.items())
    bd_f = bd_r = None; bd_desc = None
    for ri in range(len(rules)):
        L = M[ri]; R = ~L
        if L.sum() < 2 or R.sum() < 2: continue
        lo, ro = child_options(L), child_options(R)
        # right min-fp per exact tp; also suffix-min for recall needs
        rbest = {}
        for tp, fp, rj in ro:
            if tp not in rbest or fp < rbest[tp][0]: rbest[tp] = (fp, rj)
        rtps = sorted(rbest)
        # suffix min fp (for need): suf[tp]=min fp over tp'>=tp
        suf = {}
        cur = None
        for tp in reversed(rtps):
            fp, rj = rbest[tp]
            if cur is None or fp < cur[0]: cur = (fp, rj, tp)
            suf[tp] = cur
        for ltp, lfp, li in lo:
            # (a) min fire at recall>=80%
            need_r = need_tp - ltp
            if need_r <= 0:
                rtp, rfp, rj = 0, 0, -1
            else:
                cand = [x for x in rtps if x >= need_r]
                if not cand: continue
                rtp = min(cand, key=lambda x: rbest[x][0]); rfp, rj = rbest[rtp]
            ttp, tfp = ltp + rtp, lfp + rfp
            fire = (ttp + tfp) / N
            if bd_f is None or fire < bd_f[0]:
                bd_f = (fire, ttp / P, tfp / Nneg); bd_desc = (ri, li, rj)
            # (b) max recall at fire<=5%: tp+fp total <= cap
            ok = [(tp, rj2) for tp, (fp2, rj2) in rbest.items() if ltp + lfp + tp + fp2 <= cap]
            if not ok: continue
            rtp2, rj2 = max(ok)
            ttp2, tfp2 = ltp + rtp2, lfp + rbest[rtp2][0]
            rec2 = ttp2 / P
            if bd_r is None or rec2 > bd_r[0]:
                bd_r = (rec2, (ttp2 + tfp2) / N, tfp2 / Nneg)
    print(f"   DEPTH2 @recall>=80%: fire/rec/fpr={bd_f}")
    if bd_desc:
        ri, li, rj = bd_desc
        def rd(i):
            return "none" if i == -1 else ("all" if i == -2 else f"{names[rules[i][0]]}{'>=' if rules[i][2]>0 else '<='}{rules[i][1]:.6g}")
        fi, t, d = rules[ri]
        print(f"      root {names[fi]}{'>=' if d>0 else '<='}{t:.6g} | left={rd(li)} right={rd(rj)}")
    print(f"   DEPTH2 @fire<=5%: rec/fire/fpr={bd_r}")
    return bd_f, bd_r

viols_all = viols
fit(sorted(tip.keys()), fixed, lambda t: rows[t], "parse-only, fresh e09 all 315")

# combined: parse + prof4 input features on prof4 universe (306 files)
FEAT4 = ["distinct", "ent", "zf", "w8", "w4", "prt", "nl", "sdist", "w16", "w8b", "dead", "far", "szf"]
prof = {}
for ln in open(os.path.join(D, "prof4-e09.tsv")):
    f = ln.rstrip("\n").split("\t")
    if f[0].startswith("fresh-"):
        prof[f[0]] = {fn: float(f[20 + j]) for j, fn in enumerate(FEAT4)}
def combined(t):
    d = dict(rows[t]); d.update(prof[t]); return d
fit(sorted(prof.keys()), fixed, combined, "parse+input combined, prof4 fresh 306")
