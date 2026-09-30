#!/usr/bin/env python3
"""capdiff: base-vs-fused differential over inputs x caps (Air).
Compares (rc,len,bytes). Also reports fused slow-path rate (huge cap).
Usage: capdiff.py <workdir> ; binaries cap_base, cap_new, cap_bed3 present."""
import hashlib
import os
import random
import subprocess
import sys

W = sys.argv[1]
BASE = [W + "/cap_base"]
NEW = [W + "/cap_new"]
BED3 = [W + "/cap_bed3"]

random.seed(20260929)
alpha = b"etaoin shrdluETAOIN0123456789.,"


def gen(kind, n, r):
    if kind == "text":
        return bytes(r.choice(alpha) for _ in range(n))
    if kind == "alpha":
        return bytes((i * 37 + 7) % 251 + 1 for i in range(n))
    if kind == "sparse":
        b = bytearray(n)
        for i in r.sample(range(n), min(5, n)):
            b[i] = r.randrange(1, 256)
        return bytes(b)
    if kind == "zeros":
        return bytes(n)
    if kind == "period":
        p = r.randrange(2, 65)
        pat = bytes(r.randrange(256) for _ in range(p))
        return (pat * (n // p + 1))[:n]
    if kind == "rand":
        return bytes(r.randrange(256) for _ in range(n))
    raise AssertionError


def run(harness, lv, data, cap, tag, env=None):
    inp = W + "/cd-in.bin"
    out = W + f"/cd-{tag}.bin"
    open(inp, "wb").write(data)
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run(harness + [f"0x{lv:03x}", inp, str(cap), out],
                       capture_output=True, text=True, env=e)
    assert p.returncode == 0, (harness, lv, len(data), cap, p.stderr[-300:])
    parts = dict(kv.split("=") for kv in p.stdout.strip().split())
    rc, ln = int(parts["rc"]), int(parts["len"])
    blob = open(out, "rb").read() if rc == 0 else b""
    assert len(blob) == ln
    return rc, ln, hashlib.sha256(blob).hexdigest(), p.stderr


r = random.Random(20260929)
sizes = [0, 1, 2, 3, 4, 5, 10, 41, 62, 63, 64, 80, 100, 1000, 10000,
         65536, 131072, 262144]
kinds = ["text", "alpha", "sparse", "zeros", "period", "rand"]
levels = [0xE01, 0xE05, 0xE09]
n_case = n_diff = 0
slow = fast = 0
for si, n in enumerate(sizes):
    for kind in kinds:
        data = gen(kind, n, r)
        for lv in levels:
            huge = n * 2 + (1 << 20)
            brc, bln, bsha, _ = run(BASE, lv, data, huge, "b")
            nrc, nln, nsha, _ = run(NEW, lv, data, huge, "n")
            _, _, _, err = run(BED3, lv, data, huge, "d",
                               {"P14_SLOWLOG": "1"})
            if "P14PATH slow" in err:
                slow += 1
            elif "P14PATH fast" in err:
                fast += 1
            n_case += 1
            if (brc, bln, bsha) != (nrc, nln, nsha):
                n_diff += 1
                print(f"DIFF {kind}:{n} lv={lv:03x} "
                      f"base=({brc},{bln}) new=({nrc},{nln})")
                if n_diff > 5:
                    sys.exit(1)
            # cap corners around base len (encode paths only)
            if brc == 0 and bln > 0:
                for cap in (bln - 1, bln, bln + 1, n + 6 if n + 6 < bln else bln):
                    if cap <= 0:
                        continue
                    b2 = run(BASE, lv, data, cap, "b")[:3]
                    n2 = run(NEW, lv, data, cap, "n")[:3]
                    n_case += 1
                    if b2 != n2:
                        n_diff += 1
                        print(f"CAPDIFF {kind}:{n} lv={lv:03x} cap={cap} "
                              f"base={b2[:2]} new={n2[:2]}")
                        if n_diff > 5:
                            sys.exit(1)
print(f"CAPDIFF-DONE cases={n_case} diffs={n_diff} "
      f"slowrate={slow}/{slow + fast}")
