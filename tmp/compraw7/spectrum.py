"""spectrum.py — (c) 20 fresh seeds x S41. Own code."""
import os
import c7lib

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")

SEEDS = list(range(200, 220))  # 20 blind fresh, avoid 100-103/C0FFEE/0x1
S = 41
IEND = 2000 + S  # 2041 %6==1 always

def suffix_bits(d):
    return (d + 7).bit_length() - 1 - 3

rows = []
for seed in SEEDS:
    name = f"sp{seed}_S{S}"
    bin_path = os.path.join(WORK, name + ".bin")
    buf = c7lib.gen_input(seed, S)
    with open(bin_path, "wb") as f:
        f.write(buf)
    cands = c7lib.scan_3mers(buf)
    shape = [c for c in cands if c["ml"] == 3 and c["backext"] == 0]
    down = [c for c in shape if c["dst"] >= IEND]
    # rule prediction: take iff down>0 & phase1 (phase1 true) => take iff down>0
    pred_take = len(down) > 0
    pred_verdict = "RAW" if pred_take else "COMP"  # S41 small-S discard per R3
    # encode both
    outs = {}
    for algo in ("e05", "e01"):
        lz_path = os.path.join(WORK, f"{name}.{algo}.lz")
        r = c7lib.run_enc(algo, bin_path, lz_path)
        with open(lz_path, "rb") as f:
            lz = f.read()
        sha = c7lib.sha256_bytes(lz)
        tag = lz[0]
        verdict = "RAW" if tag == 0x00 else ("COMP" if tag == 0x01 else "BAD")
        foot = c7lib.parse_comp_footer(lz) if tag == 0x01 else None
        tc = foot["token_count"] if foot else "-"
        outs[algo] = {"enc": r["enc"], "sha": sha, "tag": tag, "verdict": verdict, "tc": tc, "match": r["match"]}
    take = (outs["e05"]["sha"] != outs["e01"]["sha"])
    verdict_hit = (outs["e05"]["verdict"] == pred_verdict)
    take_hit = (take == pred_take)
    # overfit-pattern presence in this cell's down set
    has_src0dst4 = any(c["src"] % 6 == 0 and c["dst"] % 6 == 4 for c in down)
    has_src8_0 = any(c["src"] % 8 == 0 for c in down)
    has_sb6 = any(suffix_bits(c["dist"]) == 6 for c in down)
    has_lit13 = any((c["dst"] - IEND) % 6 == 3 for c in down)
    has_d778 = any(c["dist"] == 778 for c in down)
    rows.append({
        "seed": seed, "down": len(down), "pred_take": pred_take, "pred_verdict": pred_verdict,
        "take": take, "verdict": outs["e05"]["verdict"], "e05enc": outs["e05"]["enc"],
        "e05sha8": outs["e05"]["sha"][:8], "e01sha8": outs["e01"]["sha"][:8],
        "tc": outs["e05"]["tc"], "verdict_hit": verdict_hit, "take_hit": take_hit,
        "p_src0dst4": has_src0dst4, "p_src80": has_src8_0, "p_sb6": has_sb6,
        "p_lit13": has_lit13, "p_d778": has_d778,
        "cands": down,
    })
    print(f"sp{seed} down={len(down)} pred_take={int(pred_take)} predV={pred_verdict} | "
          f"meas take={int(take)} V={outs['e05']['verdict']} enc={outs['e05']['enc']} T={outs['e05']['tc']} "
          f"e05={outs['e05']['sha'][:8]} e01={outs['e01']['sha'][:8]} | Vhit={int(verdict_hit)} Thit={int(take_hit)} | "
          f"pat046={int(has_src0dst4)} s80={int(has_src8_0)} sb6={int(has_sb6)} lit3={int(has_lit13)} d778={int(has_d778)}")

# distributions
n = len(rows)
flips = sum(1 for r in rows if r["take"])
vhits = sum(1 for r in rows if r["verdict_hit"])
thits = sum(1 for r in rows if r["take_hit"])
down0 = [r for r in rows if r["down"] == 0]
downpos = [r for r in rows if r["down"] > 0]
print(f"\nSUMMARY n={n} flips={flips}/{n} flip_rate={flips/n:.3f}")
print(f"verdict_hits={vhits}/{n} ({vhits/n:.3f}) take_hits={thits}/{n} ({thits/n:.3f})")
print(f"down0 cells: {len(down0)}, flips in down0: {sum(1 for r in down0 if r['take'])}")
print(f"down>0 cells: {len(downpos)}, flips in down>0: {sum(1 for r in downpos if r['take'])}")
import collections
print(f"down-count dist: {sorted(collections.Counter(r['down'] for r in rows).items())}")
# pattern kill checks (pattern present yet no take)
for pname, key in (("src0/dst4","p_src0dst4"),("src%8==0","p_src80"),("sb6","p_sb6"),("lit1%6==3","p_lit13"),("d778","p_d778")):
    present = [r for r in rows if r[key]]
    takes = [r for r in present if r["take"]]
    print(f"pattern {pname}: present in {len(present)}/{n}, takes among present {len(takes)}/{len(present) if present else 0}")
    for r in present[:6]:
        if not r["take"]:
            # show one example candidate matching pattern
            ex = [c for c in r["cands"] if (
                (key=="p_src0dst4" and c["src"]%6==0 and c["dst"]%6==4) or
                (key=="p_src80" and c["src"]%8==0) or
                (key=="p_sb6" and suffix_bits(c["dist"])==6) or
                (key=="p_lit13" and (c["dst"]-IEND)%6==3) or
                (key=="p_d778" and c["dist"]==778))]
            if ex:
                c = ex[0]
                print(f"  kill-ex sp{r['seed']} {c['mer']} {c['src']}->{c['dst']} d{c['dist']} (no take)")
            break
# detail dump for down>0 no-take cells (first few)
print("\n-- down>0 no-take detail (up to 5 cells) --")
shown = 0
for r in rows:
    if r["down"] > 0 and not r["take"] and shown < 5:
        print(f"sp{r['seed']} down={r['down']}:")
        for c in sorted(r["cands"], key=lambda d: d["dst"])[:8]:
            lit1 = c["dst"] - IEND
            print(f"  {c['mer']} {c['src']}(%6={c['src']%6},%8={c['src']%8})->{c['dst']}(%6={c['dst']%6},%8={c['dst']%8}) "
                  f"d{c['dist']} sb{suffix_bits(c['dist'])} lit1={lit1}(%6={lit1%6}) b4={c['b4s']:02x}/{c['b4d']:02x}")
        shown += 1
print("done (c)")
