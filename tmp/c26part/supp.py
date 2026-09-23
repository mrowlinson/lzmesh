#!/usr/bin/env python3
"""c26part supplement: overshoot determinism, multi-block trunc, raw trunc, dec N+8."""
import os, subprocess

H = os.path.dirname(os.path.abspath(__file__))
C26 = os.path.join(H, "c26")
LOG = os.path.join(H, "logs")

def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p.stdout.strip()

def call(mode, algo, dstcap, srcpath, tag):
    outp = os.path.join(LOG, tag + ".bin")
    so = run([C26, mode, hex(algo), str(dstcap), srcpath, outp])
    kv = dict(t.split("=", 1) for t in so.split() if "=" in t)
    raw = open(outp, "rb").read() if dstcap else b""
    return {"ret": int(kv["ret"]), "dirty": int(kv["dirty"]), "raw": raw}

out = open(os.path.join(LOG, "SUPP_RAW.log"), "w")
def emit(s): out.write(s + "\n"); out.flush()

# S1: overshoot determinism — i01/i02 F+8 x3 runs each algo
for algo in (0xE05, 0xE01):
    for name, F in (("i01_1B", 7), ("i02_2B", 8)):
        srcp = os.path.join(H, "inputs", name + ".bin")
        for trial in range(3):
            r = call("enc", algo, F + 8, srcp, f"S1_{algo:x}_{name}_t{trial}")
            emit(f"S1 enc algo={algo:#x} {name} dst={F+8} t{trial} ret={r['ret']} dirty={r['dirty']} tail={r['raw'][F:].hex()}")
# S1b: full FIT-file tails (dstcap=srclen+64) — how far past ret do writes go?
for algo in (0xE05, 0xE01):
    for name, F, dc in (("i01_1B", 7, 65), ("i02_2B", 8, 66)):
        raw = open(os.path.join(LOG, f"fit_{algo:x}_{name}.bin"), "rb").read()
        assert len(raw) == dc
        beyond = raw[F:]
        ndirty = sum(1 for b in beyond if b != 0xCC)
        emit(f"S1b FIT algo={algo:#x} {name} dstcap={dc} ret={F} beyond_len={len(beyond)} beyond_dirty={ndirty} beyond_hex={beyond.hex()}")

# S2: multi-block truncated decode — i11 E05 stream, dst=N=100000
N = 100000
F11 = 50139
full11 = open(os.path.join(LOG, "fit_e05_i11_mix100k.bin"), "rb").read()[:F11]
orig11 = open(os.path.join(H, "inputs", "i11_mix100k.bin"), "rb").read()
# block walk (tag00->5+u32, tag01->u16(+7)+10, ff->end) to find boundary cuts
def walk(b):
    pos, blks = 0, []
    while True:
        t = b[pos]
        if t == 0xFF:
            blks.append((pos, 1)); break
        if t == 0x00:
            import struct; ds = struct.unpack_from("<I", b, pos + 1)[0]; blks.append((pos, 5 + ds)); pos += 5 + ds
        elif t == 0x01:
            import struct; fo = struct.unpack_from("<H", b, pos + 7)[0]; blks.append((pos, fo + 10)); pos += fo + 10
        else: raise ValueError(f"badtag {t:#x} @{pos}")
    return blks
blks = walk(full11)
emit(f"S2 i11 blocks={len(blks)} " + " ".join(f"@{p}+{l}" for p, l in blks))
cuts = [1, 2]
for p, l in blks[1:]:
    cuts.append(F11 - p)          # cut exactly at block start (drop block + all after)
    if l > 20: cuts.append(F11 - p - 10)  # cut 10B inside block
cuts = sorted(set(c for c in cuts if 0 < c < F11))
for T in cuts:
    tp = os.path.join(LOG, f"S2_cut{T}.bin")
    open(tp, "wb").write(full11[:F11 - T])
    r = call("dec", 0xE05, N, tp, f"S2_T{T}")
    pre = 0
    for a, b in zip(r["raw"][:r["ret"]], orig11):
        if a == b: pre += 1
        else: break
    emit(f"S2 T={T} kept={F11-T} dst=N ret={r['ret']} dirty={r['dirty']} prefix_ok={pre}")

# S3: raw-stream truncation — i09 E05 stream (single raw 4102B), dst=N=4096
N9, F9 = 4096, 4102
full9 = open(os.path.join(LOG, "fit_e05_i09_rand4096.bin"), "rb").read()[:F9]
orig9 = open(os.path.join(H, "inputs", "i09_rand4096.bin"), "rb").read()
for T in (1, 2, 3, 7, 100, F9 - 1):
    tp = os.path.join(LOG, f"S3_cut{T}.bin")
    open(tp, "wb").write(full9[:F9 - T])
    r = call("dec", 0xE05, N9, tp, f"S3_T{T}")
    pre = 0
    for a, b in zip(r["raw"][:r["ret"]], orig9):
        if a == b: pre += 1
        else: break
    emit(f"S3 T={T} kept={F9-T} dst=N ret={r['ret']} dirty={r['dirty']} prefix_ok={pre} head={r['raw'][:8].hex() if r['ret'] else ''}")

# S4: decode overshoot past N — full streams, dst=N+8
for name, Nn, Fn in (("i06_run1000", 1000, 27), ("i10_text5000", 5000, 116), ("i09_rand4096", 4096, 4102)):
    full = open(os.path.join(LOG, f"fit_e05_{name}.bin"), "rb").read()[:Fn]
    fp = os.path.join(LOG, f"S4_{name}_full.bin"); open(fp, "wb").write(full)
    r = call("dec", 0xE05, Nn + 8, fp, f"S4_{name}")
    tail = r["raw"][Nn:]
    emit(f"S4 {name} dst=N+8 ret={r['ret']} dirty={r['dirty']} tail8={tail.hex()}")

# S5: F-1 prefix fidelity — every grid A/B F-1 cell bytes == true prefix?
import glob
nfail = 0
for algo in (0xE05, 0xE01):
    for name, F in [("i00_empty",1),("i01_1B",7),("i02_2B",8),("i03_run21",27),("i04_run22",23),
                     ("i05_run100",23),("i06_run1000",27),("i07_A4096",27),("i08_AB4096",29),
                     ("i09_rand4096",4102),("i10_text5000",FIT10:=None) if False else ("i10_text5000",0),
                     ("i11_mix100k",0)]:
        pass
# (do it cleanly: read FIT from log instead)
fits = {}
for line in open(os.path.join(LOG, "ALL_RAW.log")):
    if line.startswith("FIT "):
        p = line.split()
        fits[(p[1].split("=")[1], p[2])] = int(p[4].split("=")[1])
for (alg, name), F in sorted(fits.items()):
    pre = f"A" if alg == "0xe05" else "B"
    if F - 1 < 0: continue
    cell = open(os.path.join(LOG, f"{pre}_{name}_d{F-1}.bin"), "rb").read()
    true = open(os.path.join(LOG, f"fit_{int(alg,16):x}_{name}.bin"), "rb").read()[:F]
    ok = cell[:F-1] == true[:F-1]
    nfail += (not ok)
    emit(f"S5 {alg} {name} F={F} F-1-prefix-match={ok}")
emit(f"S5 total_fail={nfail}")
out.close()
print("supp done")
