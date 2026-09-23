#!/usr/bin/env python3
"""Round 2: K=40 (beat raw fallback), strided-skip sim, blind preds then score."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q5lib import *

CELLS = []
for i, P in enumerate([200, 500, 800, 1040, 1300, 1600, 2000, 3000]):
    CELLS.append(("P%02d" % i, dict(n=8000, P=P, K=40, d_near=12,
                 seed=0x5EED500 + i, qseed=0xA100 + i)))
for i, d in enumerate([8, 16, 24, 64, 256, 1024]):
    CELLS.append(("D%02d" % i, dict(n=8000, P=2000, K=40, d_near=d,
                 seed=0x5EEDD00 + i, qseed=0xB200 + i)))
for i, df in enumerate([40, 44, 64, 100, 200, 500]):
    CELLS.append(("F%02d" % i, dict(n=8000, P=1000, K=40, d_near=12, d_far=df,
                 seed=0x5EEDF00 + i, qseed=0xC300 + i)))
assert len(CELLS) == 20

pred_lines = []
datas = {}
for name, kw in CELLS:
    P = kw["P"]
    data, Q = island_cell(**kw)
    datas[name] = (data, kw)
    pr = predict_site1(data, P, strided=True)
    hs = pr["heads"]
    hstr = " ".join("%s:idx%d,head%s,ml%d" % (k, v[0], v[1], v[2]) for k, v in hs.items())
    vis = pr["visited"]
    dn = kw.get("d_near"); df = kw.get("d_far")
    nv = (P - dn) in vis if dn else None
    fv = (P - df) in vis if df else None
    pred_lines.append("%s P=%d hb=%d %s best=%d src=%s ext=%s nearVis=%s farVis=%s take_pred=%s" % (
        name, P, pr["hb"], hstr, pr["best_len"], pr["best_src"], pr["ext_ok"],
        nv, fv, "TAKE" if pr["take_pred"] else "SKIP"))

with open(os.path.join(HERE, "logs", "q5-predict2.log"), "w") as f:
    f.write("\n".join(pred_lines) + "\n")
print("\n".join(pred_lines))

print("---- outcomes ----")
score = 0; nobs = 0
out_lines = []
for name, kw in CELLS:
    data, kw2 = datas[name]
    P = kw2["P"]
    kv, enc = run_enc("h40-" + name, data)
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
    hit = (pred_take == take_obs)
    score += hit; nobs += 1
    nb = len([b for b in sol if not b.get("raw") or True])
    out_lines.append("%s pred=%s obs=%s %s %s enc=%s" % (
        name, "TAKE" if pred_take else "SKIP", "TAKE" if take_obs else "SKIP", detail,
        "HIT" if hit else "MISS", kv.get("enc")))
    print(out_lines[-1])
print("SCORE %d/%d observable (20 total)" % (score, nobs))
with open(os.path.join(HERE, "logs", "q5-verify2.log"), "w") as f:
    f.write("\n".join(out_lines) + "\nSCORE %d/%d\n" % (score, nobs))
