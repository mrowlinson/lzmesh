"""poison217.py — break upstream facb66, test flip causality. Own code."""
import os
import c7lib

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")

SEED = 217
S = 41
base = bytearray(c7lib.gen_input(SEED, S))
print(f"base facb66 src1067: {bytes(base[1067:1070]).hex()} dst1330: {bytes(base[1330:1333]).hex()}")

def test(buf, label):
    bin_path = os.path.join(WORK, f"p217_{label}.bin")
    with open(bin_path, "wb") as f:
        f.write(bytes(buf))
    outs = {}
    for algo in ("e05", "e01"):
        lz_path = os.path.join(WORK, f"p217_{label}.{algo}.lz")
        r = c7lib.run_enc(algo, bin_path, lz_path)
        with open(lz_path, "rb") as f:
            lz = f.read()
        tag = lz[0]
        v = "RAW" if tag == 0x00 else "COMP"
        outs[algo] = (v, r["enc"], c7lib.sha256_bytes(lz)[:8])
    take = (outs["e05"][2] != outs["e01"][2])
    # rescan downstream? just report
    print(f"{label}: e05 {outs['e05'][0]}{outs['e05'][1]} {outs['e05'][2]} | e01 {outs['e01'][0]}{outs['e01'][1]} {outs['e01'][2]} | take={int(take)}")
    return take

# base
test(base, "base")
# poison each of 6 bytes + 2 controls
for pos in (1066, 1067, 1068, 1069, 1070, 1329, 1330, 1331, 1332, 1333):
    b = bytearray(base)
    b[pos] ^= 0xFF
    test(b, f"pos{pos}")
print("done poison")
