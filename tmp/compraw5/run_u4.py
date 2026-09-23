"""run_u4 — P1978..2010 x S43..51 e05 (+e01 if T3), trigger map."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C

P0, S0 = 1994, 47
Ps = range(P0-16, P0+17)
Ss = range(S0-4, S0+5)
print(f"# U4 P{Ps.start}..{Ps.stop-1} x S{Ss.start}..{Ss.stop-1} e05")
print("# cols: P S v enc t L l0 m0 m1 lit1 sha8 e01v e01enc e01t")

def cell(P, S):
    buf = C.base_input(P, S)
    r5 = C.encode(buf, 0xE05, tag="u4")
    v5 = C.verdict(r5["enc"])
    t = L = l0 = m0 = m1 = lit1 = "-"
    pc = None
    if v5 == "C":
        pc = C.summarize_comp(r5["lz"])
        t = pc.get("t"); L = pc.get("L"); l0 = pc.get("l0"); m0 = pc.get("m0")
        rp = pc.get("replay", [])
        if len(rp) >= 2:
            m1 = rp[1].get("mlen"); lit1 = rp[1].get("lit")
    # e01 only if T3 or R (to save time? do all for boundary? do if T3/R)
    v1 = e1 = t1 = "-"
    if (t == 3) or (v5 == "R"):
        r1 = C.encode(buf, 0xE01, tag="u4")
        v1 = C.verdict(r1["enc"]); e1 = r1["enc"]
        if v1 == "C":
            pc1 = C.summarize_comp(r1["lz"])
            t1 = pc1.get("t")
        e01sha = r1["sha8"]
    else:
        e01sha = "-"
    left = "-"
    if isinstance(l0, int):
        left = (1 + l0) - P
    print(f"{P} {S} {v5} {r5['enc']} {t} {L} {l0} {m0} {m1} {lit1} {left} {r5['sha8']} {v1} {e1} {t1} {e01sha} f={r5['in_p']}")
    return (P, S, v5, r5["enc"], t)

rows = []
for P in Ps:
    for S in Ss:
        rows.append(cell(P, S))
