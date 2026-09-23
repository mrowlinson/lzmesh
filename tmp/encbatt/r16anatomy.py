#!/usr/bin/env python3
"""R16 anatomy: dump MISS-708 samples (input nonzeros + o/p payloads)."""
import json, subprocess

REPO = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = REPO + "/tmp/portrepo"
R15 = PORT + "/results/encbatt-r15"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"

def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout

rows = [json.loads(l) for l in
        open(REPO + "/tmp/encbatt/r16work/struct.jsonl")]
miss = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP"
        and len(r["p"]) == 1 and r["p"][0]["tag"] == "COMP"
        and r["o"][0]["dist"] > 0 and r["p"][0]["dist"] == 0]
# dominant pattern samples across sizes
dom = [r for r in miss if (r["o"][0]["tok"], r["o"][0]["lit"],
                           r["o"][0]["dist"]) == (3, 2, 2)]
dom.sort(key=lambda r: r["size"])
picks = []
seen = set()
for r in dom:
    b = r["size"] // 20
    if b not in seen:
        seen.add(b)
        picks.append(r)
    if len(picks) >= 10:
        break

for r in picks:
    inp, size, sel = r["input"], r["size"], r["selector"]
    level = int(sel, 16) - 0xE00
    # find vector
    import glob
    v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R15, inp, sel))[0]
    data = open(v, "rb").read()
    nz = [(i, data[i]) for i in range(len(data)) if data[i] != 0]
    ob = enc(ORACLE, level, data)
    pb = enc(PCLI, level, data)
    o0, p0 = r["o"][0], r["p"][0]
    print("=== %s n=%d %s" % (sel, size, inp))
    print("  input: len=%d zeros=%d nonzeros=%s" %
          (len(data), len(data) - len(nz), nz[:12]))
    print("  o_foot: bo=%d fo=%d modes=%d tok=%d len=%d lit=%d dist=%d" %
          (o0["bo"], o0["fo"], o0["modes"], o0["tok"], o0["len"],
           o0["lit"], o0["dist"]))
    print("  o_pay: %s" % ob[9:o0["bo"]].hex())
    print("  o_blk: %s" % ob.hex())
    print("  p_foot: bo=%d fo=%d modes=%d tok=%d len=%d lit=%d dist=%d" %
          (p0["bo"], p0["fo"], p0["modes"], p0["tok"], p0["len"],
           p0["lit"], p0["dist"]))
    print("  p_pay: %s" % pb[9:p0["bo"]].hex())
    print("  p_blk: %s" % pb.hex())
