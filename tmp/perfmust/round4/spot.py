#!/usr/bin/env python3
"""spot.py R4 — correctness/determinism/levelblind/L0-multiblock spots (r4 DUT).
Part A: roundtrip cmp + determinism (enc twice) on matrix sample.
Part B: A2 levelblind — same blob decoded under 4 level args, timing skew?
Part C: L0-multiblock enc+dec (zeros e00 n=32768/50000/62881/65535) + rates.
"""
import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bench_ab import gen_input
CLI = "bin/port_cli"
def run(args, data, env=None):
    e = dict(os.environ); e.pop("DECODE_SIZE", None)
    if env: e.update(env)
    t0 = time.perf_counter_ns()
    p = subprocess.run([CLI] + args, input=data, capture_output=True, env=e)
    return p.returncode, p.stdout, time.perf_counter_ns() - t0
def med(v): v = sorted(v); return v[len(v)//2]

print("== A: roundtrip + determinism ==")
bad = 0; n = 0
for size in (1024, 65536, 262144, 1048576):
    for fam in ("text", "random", "zeros", "runs", "mixed", "edge"):
        d = gen_input(size, fam, 0)
        for lv in ("e00", "e01", "e05", "e09"):
            r1, b1, _ = run(["enc", lv], d)
            r2, b2, _ = run(["enc", lv], d)
            n += 1
            if r1 != 0 or b1 != b2: print(f" ENC-BAD {size} {fam} {lv} rc={r1}/{r2}"); bad += 1; continue
            rd, o, _ = run(["dec", lv], b1, {"DECODE_SIZE": str(size + 1024)})
            if rd != 0 or o != d: print(f" DEC-BAD {size} {fam} {lv} rc={rd} out={len(o)}"); bad += 1
print(f"A: {n} cells, {bad} bad")

print("== B: A2 levelblind (same blob, 4 level args x11, min ms) ==")
for size, fam, lvl in ((262144, "zeros", "e05"), (262144, "text", "e05"), (65536, "runs", "e01")):
    d = gen_input(size, fam, 0)
    _, blob, _ = run(["enc", lvl], d)
    ts = {}
    for la in ("e00", "e01", "e05", "e09"):
        v = []
        for _ in range(11):
            rc, o, dt = run(["dec", la], blob, {"DECODE_SIZE": str(size + 1024)})
            assert rc == 0 and o == d, (size, fam, la, rc)
            v.append(dt)
        ts[la] = min(v) / 1e6
    mx = max(ts.values()); mn = min(ts.values())
    print(f" {fam}-{size//1024}K blob={len(blob)}B " + " ".join(f"{k}={v:.2f}" for k, v in ts.items()) + f" skew={mx/mn:.2f}")

print("== C: L0 multiblock (zeros e00) ==")
for size in (32768, 50000, 62880, 62881, 65535):
    d = b"\x00" * size
    _, b, _ = run(["enc", "e00"], d)
    te = [run(["enc", "e00"], d)[2] for _ in range(11)]
    td = [run(["dec", "e00"], b, {"DECODE_SIZE": str(size + 1024)})[2] for _ in range(11)]
    rc, o, _ = run(["dec", "e00"], b, {"DECODE_SIZE": str(size + 1024)})
    print(f" n={size} blob={len(b)}B tag={b[0]:02x} roundtrip={'OK' if o == d else 'BAD'} "
          f"enc_min={min(te)/1e6:.2f}ms dec_min={min(td)/1e6:.2f}ms dec_rate={size/(min(td)/1e9)/1e6:.0f}MB/s")
