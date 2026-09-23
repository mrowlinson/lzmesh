"""scan_repro.py — validate sea gen + DOWN def vs COMPRAW6 counts."""
import c7lib

# 1. sea head check for 0xC0FFEE
sea = c7lib.gen_sea(0xC0FFEE, 12)
print("sea C0FFEE head:", sea.hex(" "))
print("expect        : f5 95 9e 2c 04 1f a9 6d 30 4c c4")

# 2. DOWN repro per seed
for seed in (100, 101, 102, 103):
    for mode in ("sea_only", "S41"):
        if mode == "sea_only":
            buf = c7lib.gen_sea(seed)
            iend = 2041  # ref S41
        else:
            buf = c7lib.gen_input(seed, 41)
            iend = 2000 + 41
        cands = c7lib.scan_3mers(buf)
        # exact shape: cnt2 (by construction), ml3, backext0
        shape = [c for c in cands if c["ml"] == 3 and c["backext"] == 0]
        dst_down = [c for c in shape if c["dst"] >= iend]
        both_down = [c for c in shape if c["src"] >= iend and c["dst"] >= iend]
        # also ml3 only (any backext), cnt2
        ml3 = [c for c in cands if c["ml"] == 3]
        print(f"seed {seed} {mode}: total_cnt2={len(cands)} ml3={len(ml3)} shape(ml3+be0)={len(shape)} dst_down={len(dst_down)} both_down={len(both_down)}")
        if mode == "S41":
            for c in sorted(dst_down, key=lambda d: d["dst"]):
                print(f"  DOWN? {c['mer']} {c['src']}->{c['dst']} d{c['dist']} ml{c['ml']} be{c['backext']} b4 {c['b4s']:02x}/{c['b4d']:02x} bb {c['bbs']:02x}/{c['bbd']:02x}")
print("done")
