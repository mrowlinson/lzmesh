"""autopsy.py — miss vs hit discriminators. Own code."""
import os, math, json
import c7lib

HERE = os.path.dirname(os.path.abspath(__file__))

def suffix_bits(d):
    v = d + 7
    return v.bit_length() - 1 - 3  # floor(log2(v))-3

def feat_row(seed, S, ref_name=None):
    buf = c7lib.gen_input(seed, S)
    iend = 2000 + S
    cands = c7lib.scan_3mers(buf)
    shape = [c for c in cands if c["ml"] == 3 and c["backext"] == 0]
    down = [c for c in shape if c["dst"] >= iend]
    name = ref_name or f"s{seed}"
    print(f"\n=== {name} S{S} end{iend}%6={iend%6} down={len(down)} ===")
    for c in sorted(down, key=lambda d: d["dst"]):
        lit1 = c["dst"] - iend
        sb = suffix_bits(c["dist"])
        print(f"  mer={c['mer']} src={c['src']}(%6={c['src']%6},%8={c['src']%8}) "
              f"dst={c['dst']}(%6={c['dst']%6},%8={c['dst']%8}) d={c['dist']} sb={sb} "
              f"ml={c['ml']} be={c['backext']} b4={c['b4s']:02x}/{c['b4d']:02x} "
              f"bb={c['bbs']:02x}/{c['bbd']:02x} lit1={lit1}(%6={lit1%6})")
    return down

# S41 cells: 3 misses (100,102,103) + 1 hit (101) + firing ref (C0FFEE)
print("######## S41 AUTOPSY ########")
all_down = {}
for seed in (100, 101, 102, 103):
    all_down[seed] = feat_row(seed, 41)
ref_down = feat_row(0xC0FFEE, 41, ref_name="C0FFEE-FIRE")

# firing candidate detail
print("\n######## FIRING vs NON-FIRING FEATURE TABLE ########")
print("fire: mer=45c366 src=2664 dst=3442 d=778 sb=6 lit1=1401 lit1%6=3 src%6=0 dst%6=4 src%8=? dst%8=?")
print(f"  src2664%8={2664%8} dst3442%8={3442%8}")
# check each non-firing for src%6==0 & dst%6==4
print("\n-- overfit-pattern check: src%6==0 & dst%6==4 --")
for seed in (100, 102, 103):
    for c in all_down[seed]:
        if c["src"] % 6 == 0 and c["dst"] % 6 == 4:
            print(f"  s{seed} {c['mer']} {c['src']}->{c['dst']} MATCHES src0/dst4 yet NO take (kills pattern)")
print("-- sb6 check --")
for seed in (100, 102, 103):
    for c in all_down[seed]:
        if suffix_bits(c["dist"]) == 6:
            print(f"  s{seed} {c['mer']} d={c['dist']} sb6 MATCHES yet NO take")
print("  (no output above = no sb6 among 10 non-firing; fire sb6 unique in this sample)")
print("-- lit1%6==3 check --")
for seed in (100, 102, 103):
    for c in all_down[seed]:
        lit1 = c["dst"] - 2041
        if lit1 % 6 == 3:
            print(f"  s{seed} {c['mer']} dst={c['dst']} lit1={lit1} %6==3 yet NO take")
print("-- dist value check: is 778 present in non-firing? --")
found778 = any(c["dist"] == 778 for seed in (100,102,103) for c in all_down[seed])
print(f"  dist778 in non-firing: {found778}")
print("-- 4th-byte values (fire b4=c7/b8) --")
for seed in (100,102,103):
    for c in all_down[seed]:
        print(f"  s{seed} {c['mer']} b4s={c['b4s']:02x} b4d={c['b4d']:02x}")

# S38 gate autopsy: T2 size slope
print("\n######## S38 GATE AUTOPSY (T2 sizes sea-independent, slope -1) ########")
rows = json.load(open(os.path.join(HERE, "RUN32.json")))
for seed in (100,101,102,103):
    sizes = [(r["S"], r["e05"]["enc"], r["e05"]["tag"]) for r in rows if r["seed"] == seed]
    sizes.sort()
    print(f"s{seed}: " + " ".join(f"S{s}={e}{'R' if t==0 else 'C'}" for s,e,t in sizes))
print("extrapolate S38 T2: S39=8193 slope-1 => S38=8194 > gate8193 => RAW. All 4 S38 RAW both algos.")
