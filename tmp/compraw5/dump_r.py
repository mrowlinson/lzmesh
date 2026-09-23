"""dump_r — e01 T2 dumps for U1 R cells (base + w8 2653 + s1 2653)."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C
P, S = 2000, 41
for name, buf in [
    ("base-orig", C.base_input(P, S)),
    ("w8-2653-R", C.window_alt_input(P, S, 2653, 8)),
    ("s1-2653-R", C.single_alt_input(P, S, 2653)),
    ("w8-2657-C", C.window_alt_input(P, S, 2657, 8)),
    ("s1-2664-C", C.single_alt_input(P, S, 2664)),
]:
    for algo in (0xE05, 0xE01):
        r = C.encode(buf, algo, tag="dumpr")
        v = C.verdict(r["enc"])
        if v == "C":
            pc = C.summarize_comp(r["lz"])
            print(f"{name} 0x{algo:X} {v}{r['enc']} t={pc['t']} L={pc['L']} l0={pc['l0']} m0={pc['m0']} toks={C.fmt_hex(pc['subs']['tok'])} lens={C.fmt_hex(pc['subs']['len'])} sha8={r['sha8']}")
        else:
            print(f"{name} 0x{algo:X} {v}{r['enc']} sha8={r['sha8']}")
