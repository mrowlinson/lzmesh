#!/usr/bin/env python3
"""20 fresh cells: BLIND predictions from consts only, then encode+solve+score."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q5lib import *

CELLS = []
# Group P: P-sweep, N8000 K12 d12
for i, P in enumerate([200, 500, 800, 1040, 1300, 1600, 2000, 3000]):
    CELLS.append(("P%02d" % i, dict(n=8000, P=P, K=12, d_near=12,
                 seed=0x5EED500 + i, qseed=0xA100 + i)))
# Group D: d-sweep, N8000 P2000 K12
for i, d in enumerate([8, 16, 24, 64, 256, 1024]):
    CELLS.append(("D%02d" % i, dict(n=8000, P=2000, K=12, d_near=d,
                 seed=0x5EEDD00 + i, qseed=0xB200 + i)))
# Group F: far cells, N8000 P1000 K12 d_near12
for i, df in enumerate([40, 44, 64, 100, 200, 500]):
    CELLS.append(("F%02d" % i, dict(n=8000, P=1000, K=12, d_near=12, d_far=df,
                 seed=0x5EEDF00 + i, qseed=0xC300 + i)))

assert len(CELLS) == 20

pred_lines = []
datas = {}
for name, kw in CELLS:
    P = kw["P"]
    data, Q = island_cell(**kw)
    datas[name] = (data, kw)
    pr = predict_site1(data, P)
    hs = pr["heads"]
    hstr = " ".join("%s:idx%d,head%s,ml%d" % (k, v[0], v[1], v[2]) for k, v in hs.items())
    pred_lines.append("%s P=%d hb=%d %s best=%d src=%s ext=%s take_pred=%s" % (
        name, P, pr["hb"], hstr, pr["best_len"], pr["best_src"], pr["ext_ok"],
        "TAKE" if pr["take_pred"] else "SKIP"))

with open(os.path.join(HERE, "logs", "q5-predict.log"), "w") as f:
    f.write("\n".join(pred_lines) + "\n")
print("\n".join(pred_lines))

# ---- now encode + solve ----
print("---- outcomes ----")
score = 0
out_lines = []
for name, kw in CELLS:
    data, kw2 = datas[name]
    P = kw2["P"]
    kv, enc = run_enc("h20-" + name, data)
    try:
        sol, recent, total = solve_stream(enc)
    except Exception as e:
        out_lines.append("%s SOLVE-FAIL %s enc=%s" % (name, e, kv.get("enc")))
        print(out_lines[-1]); continue
    # find event covering P: event with out-range containing P, or token at P
    # replay positions: track output offset per event; island at P taken iff some
    # event has match covering [P, P+K) i.e. event start <= P and start+run+mlen covers
    take_obs = None; detail = ""
    # reconstruct: walk events with running output pos
    opos = 0
    # first-byte rule shifts: solver started at gout 0; first literal consumed
    # find token whose literal-run end <= P < token end
    for blk in sol:
        if blk.get("raw") or blk["sol"].get("huffman"):
            if blk.get("raw"): opos += blk["blk"]["raw"]
            else: detail = "HUFFMAN"; break
            continue
        for e in blk["sol"]["events"]:
            start = opos  # output pos at token start (after prev token)... approx
            # opos tracks end; token covers [end - lrun - mlen, end)
            opos = e["out"]
            tstart = opos - e["lrun"] - e["mlen"]
            mend = opos
            mstart = opos - e["mlen"]
            if mstart <= P < mend and e["mlen"] >= 4 and e["d"] is not None:
                # match covers P: taken (check distance points at a copy)
                take_obs = True
                detail = "S(d%d,L%d,tok%02x)" % (e["d"], e["mlen"], e["tok"])
                break
        if take_obs: break
    if take_obs is None:
        take_obs = False; detail = "LIT"
    pred_take = "take_pred=TAKE" in [l for l in pred_lines if l.startswith(name + " ")][0]
    hit = (pred_take == take_obs)
    score += hit
    out_lines.append("%s pred=%s obs=%s %s %s enc=%s tc=%s" % (
        name, "TAKE" if pred_take else "SKIP", "TAKE" if take_obs else "SKIP", detail,
        "HIT" if hit else "MISS", kv.get("enc"),
        sol[0]["sol"].get("footer", {}).get("tc") if sol and not sol[0].get("raw") else "-"))
    print(out_lines[-1])
print("SCORE %d/20" % score)
with open(os.path.join(HERE, "logs", "q5-verify.log"), "w") as f:
    f.write("\n".join(out_lines) + "\nSCORE %d/20\n" % score)
