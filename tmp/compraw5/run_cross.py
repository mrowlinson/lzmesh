"""run_cross — P1994 S47 + U1-poison variants, e05+e01."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C

P, S = 1994, 47
cells = [
    ("C1-orig", C.base_input(P, S)),
    ("C2-w2657-8", C.window_alt_input(P, S, 2657, 8)),
    ("C3-w2665-8", C.window_alt_input(P, S, 2665, 8)),
    ("C4-w2657-16", C.window_alt_input(P, S, 2657, 16)),
]
for name, buf in cells:
    for algo in (0xE05, 0xE01):
        r = C.encode(buf, algo, tag="cross")
        v = C.verdict(r["enc"])
        t = L = l0 = m0 = m1 = lit1 = "-"
        toks = lens = dist = bs = "-"
        if v == "C":
            pc = C.summarize_comp(r["lz"])
            t = pc.get("t"); L = pc.get("L"); l0 = pc.get("l0"); m0 = pc.get("m0")
            rp = pc.get("replay", [])
            if len(rp) >= 2:
                m1 = rp[1].get("mlen"); lit1 = rp[1].get("lit")
            toks = C.fmt_hex(pc["subs"].get("tok"), 8)
            lens = C.fmt_hex(pc["subs"].get("len"), 20)
            dist = C.fmt_hex(pc["subs"].get("dist"), 8)
            bs = C.fmt_hex(pc.get("bitstream"), 8)
        print(f"{name} algo=0x{algo:X} v={v} enc={r['enc']} t={t} L={L} l0={l0} m0={m0} m1={m1} lit1={lit1} sha8={r['sha8']} match={r['match']} | toks:{toks} lens:{lens} dist:{dist} bs:{bs} f={r['in_p']}")
