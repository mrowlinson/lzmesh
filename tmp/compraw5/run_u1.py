"""run_u1 — S41 P2000 poison sweep: sliding 8B + single-byte, e05+e01."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C

P, S = 2000, 41
print(f"# U1 S{S} P{P} orig-baseline + sliding8B starts 2653..2677 + single 2653..2677")
print("# cols: kind key e05v e05enc e05t e05L e05l0 e05m0 e05sha8 e01v e01enc e01t e01sha8 match5")

def dump_row(kind, key, buf):
    r5 = C.encode(buf, 0xE05, tag="u1")
    v5 = C.verdict(r5["enc"])
    t5 = L5 = l05 = m05 = "-"
    if v5 == "C":
        pc = C.summarize_comp(r5["lz"])
        t5 = pc.get("t"); L5 = pc.get("L"); l05 = pc.get("l0"); m05 = pc.get("m0")
        # also record toks/lens for diffs on flips
        toks = C.fmt_hex(pc["subs"].get("tok"), 8)
        lens = C.fmt_hex(pc["subs"].get("len"), 20)
    else:
        toks = lens = "-"
    r1 = C.encode(buf, 0xE01, tag="u1")
    v1 = C.verdict(r1["enc"])
    t1 = "-"
    if v1 == "C":
        pc1 = C.summarize_comp(r1["lz"])
        t1 = pc1.get("t")
    m = 1 if (r5["match"] == 1 and r1["match"] == 1) else 0
    print(f"{kind} {key} {v5} {r5['enc']} {t5} {L5} {l05} {m05} {r5['sha8']} {v1} {r1['enc']} {t1} {r1['sha8']} {m} | toks:{toks} lens:{lens} f5={r5['in_p']} f1={r1['in_p']}")
    return v5, r5, v1, r1

# baseline orig
dump_row("base", "orig", C.base_input(P, S))
# sliding 8B
for s in range(2653, 2678):
    dump_row("w8", s, C.window_alt_input(P, S, s, 8))
# single-byte
for p in range(2653, 2678):
    dump_row("s1", p, C.single_alt_input(P, S, p))
