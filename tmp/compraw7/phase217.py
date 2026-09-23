"""phase217.py — upstream trigger vs island phase + C0FFEE full scan. Own code."""
import os
import c7lib

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")

# 1. sp217 x 8 sizes
print("== sp217 x S ==")
for S in (38, 39, 40, 41, 42, 46, 47, 48):
    buf = c7lib.gen_input(217, S)
    iend = 2000 + S
    name = f"ph217_S{S}"
    bin_path = os.path.join(WORK, name + ".bin")
    with open(bin_path, "wb") as f:
        f.write(buf)
    outs = {}
    for algo in ("e05", "e01"):
        lz_path = os.path.join(WORK, f"{name}.{algo}.lz")
        r = c7lib.run_enc(algo, bin_path, lz_path)
        with open(lz_path, "rb") as f:
            lz = f.read()
        v = "RAW" if lz[0] == 0x00 else "COMP"
        outs[algo] = (v, r["enc"], c7lib.sha256_bytes(lz)[:8])
    take = outs["e05"][2] != outs["e01"][2]
    print(f"S{S} end{iend}%6={iend%6}: e05 {outs['e05'][0]}{outs['e05'][1]} {outs['e05'][2]} | "
          f"e01 {outs['e01'][0]}{outs['e01'][1]} {outs['e01'][2]} | take={int(take)}")

# 2. C0FFEE full scan S41
print("\n== C0FFEE S41 full 3-mer census ==")
buf = c7lib.gen_input(0xC0FFEE, 41)
cands = c7lib.scan_3mers(buf)
print(f"total cnt2: {len(cands)}")
for c in sorted(cands, key=lambda d: d["dst"]):
    pos = "UP" if c["dst"] < 2000 else ("DOWN" if c["dst"] >= 2041 else "ISLE")
    print(f"  {c['mer']} {c['src']}->{c['dst']} d{c['dist']} ml{c['ml']} be{c['backext']} {pos} b4={c['b4s']:02x}/{c['b4d']:02x}")
print("done phase")
