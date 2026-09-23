#!/usr/bin/env python3
"""forge.py R4 — worst-case forges (RAW/REPEAT only, no Huffman needed).
F1 min2 27B->16777216 (S3.13: modes 0x0009 lit1/tok1/len5/dst0, tok 0x07,
   len ff f6 ff ff 00; lit byte brute-forced vs sha e6c907c2).
F2 T62912 22B->125825 ACCEPT (S4.2 ceiling max; tok REPEAT 0x40 x62912).
F3 T62913 22B->refuse (just over ceiling; fast-reject?).
F4 multi-RAW: NB x RAW(DS) + END (block-setup scaling).
Times each on r4 (min of reps) + verifies bytes/shape.
"""
import hashlib, os, struct, subprocess, sys, time
CLI = "bin/port_cli"
def run(args, data, env=None):
    e = dict(os.environ); e.pop("DECODE_SIZE", None)
    if env: e.update(env)
    t0 = time.perf_counter_ns()
    p = subprocess.run([CLI] + args, input=data, capture_output=True, env=e)
    return p.returncode, p.stdout, time.perf_counter_ns() - t0

def comp_block(ds, bo, fo, region, modes, tokc, lenc, litc, distc):
    h = b"\x01" + struct.pack("<IHH", ds, bo, fo)
    f = struct.pack("<HHHHH", modes, tokc, lenc, litc, distc)
    assert len(h) == 9 and len(f) == 10 and len(region) == bo - 9
    return h + region + f

# F1 min2
f1 = comp_block(16777216, 16, 16, b"\x00" + b"\x07" + bytes([0xFF, 0xF6, 0xFF, 0xFF, 0x00]),
                0x0009, 1, 5, 1, 0) + b"\xff"
print(f"F1 len={len(f1)} (want 27)")
open("w/f1.bin", "wb").write(f1)
for L in (0x00, 0x41, 0x23, 0xFF):
    g = bytearray(f1); g[9] = L
    rc, o, dt = run(["dec", "e05"], bytes(g), {"DECODE_SIZE": str(16777216 + 1024)})
    h = hashlib.sha256(o).hexdigest()[:8] if rc == 0 else "-"
    print(f"  L={L:#04x} rc={rc} out={len(o)} sha8={h} pin={'HIT' if h == 'e6c907c2' else ''} t={dt/1e6:.1f}ms")
    if rc == 0 and len(o) == 16777216 and L == 0x00:
        open("w/f1L00.out", "wb").write(o[:64])
# full L brute force vs sha if needed
rc, o, _ = run(["dec", "e05"], f1, {"DECODE_SIZE": str(16777216 + 1024)})
if rc != 0 or hashlib.sha256(o).hexdigest()[:8] != "e6c907c2":
    print("  L00 not pin; scanning 0..255 for sha e6c907c2...")
    for L in range(256):
        g = bytearray(f1); g[9] = L
        rc, o, _ = run(["dec", "e05"], bytes(g), {"DECODE_SIZE": str(16777216 + 1024)})
        if rc == 0 and len(o) == 16777216 and hashlib.sha256(o).hexdigest()[:8] == "e6c907c2":
            print(f"  PIN L={L:#04x}"); open("w/f1pin.bin", "wb").write(bytes(g)); break
    else: print("  NO sha pin in 0..255 (shape may still decode; see rc above)")

# F2/F3 T-cells (try tok 0x40, fallback 0x00)
for T, want in ((62912, "ACCEPT"), (62913, "REFUSE")):
    ds = 2 * T + 1
    for tok in (0x40, 0x00):
        b = comp_block(ds, 11, 11, b"\x41" + bytes([tok]), 0x0009, T, 0, 1, 0) + b"\xff"
        rc, o, dt = run(["dec", "e05"], b, {"DECODE_SIZE": str(ds + 1024)})
        ok = (rc == 0 and len(o) == ds and o == b"\x41" * ds)
        print(f"F{'2' if T == 62912 else '3'} T={T} tok={tok:#04x} len={len(b)} rc={rc} out={len(o)} "
              f"allA={ok} want={want} t={dt/1e6:.2f}ms")

# F4 multi-RAW
for nb, dsb in ((100, 1000), (1000, 1000), (4000, 250)):
    blob = b"".join(b"\x00" + struct.pack("<I", dsb) + bytes([(i * 7 + 3) & 0xFF]) * dsb for i in range(nb)) + b"\xff"
    rc, o, dt = run(["dec", "e05"], blob, {"DECODE_SIZE": str(nb * dsb + 1024)})
    ts = sorted(run(["dec", "e05"], blob, {"DECODE_SIZE": str(nb * dsb + 1024)})[2] for _ in range(7))
    print(f"F4 blocks={nb} ds={dsb} total={nb*dsb} blob={len(blob)} rc={rc} out={len(o)} "
          f"min={ts[0]/1e6:.2f}ms rate={nb*dsb/(ts[0]/1e9)/1e6:.0f}MB/s perblock={(ts[0]/1e9)/nb*1e6:.1f}us")
print("done")
