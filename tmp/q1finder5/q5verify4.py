#!/usr/bin/env python3
"""Round 4: search model-SKIP + model-TAKE positions (fresh seeds), blind score."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q5lib import *

# search SKIP-pred and TAKE-pred cells
skips, takes = [], []
for s in range(40):
    seed = 0xBE0400 + s * 0x101
    qseed = 0xE400 + s
    P = 400 + s * 97  # spread 400..4183; clamp
    if P > 4000: P = 400 + (s * 97) % 3600
    kw = dict(n=8000, P=P, K=70, d_near=64, seed=seed, qseed=qseed)
    data, Q = island_cell(**kw)
    pr = predict_site1(data, P, strided=True)
    rec = (P, kw, pr["take_pred"], pr["best_len"], pr["ext_detail"])
    if not pr["take_pred"] and len(skips) < 10:
        skips.append(rec)
    elif pr["take_pred"] and len(takes) < 10:
        takes.append(rec)
    if len(skips) >= 10 and len(takes) >= 10: break

print("found skips=%d takes=%d" % (len(skips), len(takes)))
CELLS = [("S%02d" % i, r[1]) for i, r in enumerate(skips)] + \
        [("T%02d" % i, r[1]) for i, r in enumerate(takes)]
for name, kw in CELLS:
    print(name, "P=%d seed=%x" % (kw["P"], kw["seed"]))

pred_lines = []
datas = {}
for name, kw in CELLS:
    P = kw["P"]
    data, Q = island_cell(**kw)
    datas[name] = (data, kw)
    pr = predict_site1(data, P, strided=True)
    hs = pr["heads"]
    hstr = " ".join("%s:hd%s,ml%d" % (k, v[1], v[2]) for k, v in hs.items())
    pred_lines.append("%s P=%d %s best=%d ext=%s take_pred=%s" % (
        name, P, hstr, pr["best_len"], pr["ext_detail"],
        "TAKE" if pr["take_pred"] else "SKIP"))
with open(os.path.join(HERE, "logs", "q5-predict4.log"), "w") as f:
    f.write("\n".join(pred_lines) + "\n")
print("---- blind predictions ----")
print("\n".join(pred_lines))

print("---- outcomes ----")
score = 0; nobs = 0; nskip_pred_hit = 0; nskip_pred = 0
out_lines = []
for name, kw in CELLS:
    data, kw2 = datas[name]
    P = kw2["P"]
    kv, enc = run_enc("v4-" + name, data)
    try:
        sol, recent, total = solve_stream(enc)
    except Exception as e:
        out_lines.append("%s SOLVE-FAIL %s enc=%s" % (name, e, kv.get("enc")))
        print(out_lines[-1]); continue
    if sol and sol[0].get("raw") and len(sol) == 1:
        out_lines.append("%s RAW-FALLBACK enc=%s (unobservable)" % (name, kv.get("enc")))
        print(out_lines[-1]); continue
    take_obs = None; detail = ""
    opos = 0
    for blk in sol:
        if blk.get("raw") or blk["sol"].get("huffman"):
            if blk.get("raw"): opos += blk["blk"]["raw"]
            else: detail = "HUFFMAN"; break
            continue
        for e in blk["sol"]["events"]:
            opos = e["out"]
            mstart = opos - e["mlen"]
            if mstart <= P < opos and e["mlen"] >= 4:
                take_obs = True
                detail = "S(d%d,L%d,tok%02x)" % (e["d"], e["mlen"], e["tok"])
                break
        if take_obs: break
    if take_obs is None:
        take_obs = False; detail = "LIT"
    pred_take = "take_pred=TAKE" in [l for l in pred_lines if l.startswith(name + " ")][0]
    if not pred_take: nskip_pred += 1
    hit = (pred_take == take_obs)
    score += hit; nobs += 1
    if not pred_take and hit: nskip_pred_hit += 1
    out_lines.append("%s pred=%s obs=%s %s %s enc=%s" % (
        name, "TAKE" if pred_take else "SKIP", "TAKE" if take_obs else "SKIP", detail,
        "HIT" if hit else "MISS", kv.get("enc")))
    print(out_lines[-1])
print("SCORE %d/%d observable (20 total), SKIP-preds %d/%d" % (score, nobs, nskip_pred_hit, nskip_pred))
with open(os.path.join(HERE, "logs", "q5-verify4.log"), "w") as f:
    f.write("\n".join(out_lines) + "\nSCORE %d/%d SKIP %d/%d\n" % (score, nobs, nskip_pred_hit, nskip_pred))
