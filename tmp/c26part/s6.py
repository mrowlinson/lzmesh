#!/usr/bin/env python3
"""c26part S6: block table, true prefix runs on staged cells, boundary bisection."""
import os, struct, subprocess

H = os.path.dirname(os.path.abspath(__file__))
C26 = os.path.join(H, "c26")
LOG = os.path.join(H, "logs")

def call(mode, algo, dstcap, srcpath, tag):
    outp = os.path.join(LOG, tag + ".bin")
    p = subprocess.run([C26, mode, hex(algo), str(dstcap), srcpath, outp],
                       capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    kv = dict(t.split("=", 1) for t in p.stdout.strip().split() if "=" in t)
    raw = open(outp, "rb").read() if dstcap else b""
    return {"ret": int(kv["ret"]), "dirty": int(kv["dirty"]), "raw": raw}

out = open(os.path.join(LOG, "S6_RAW.log"), "w")
def emit(s): out.write(s + "\n"); out.flush()

def walk(b):
    pos, blks = 0, []
    while True:
        t = b[pos]
        if t == 0xFF:
            blks.append({"pos": pos, "tag": t, "len": 1, "ds": 0}); break
        if t == 0x00:
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            blks.append({"pos": pos, "tag": t, "len": 5 + ds, "ds": ds}); pos += 5 + ds
        elif t == 0x01:
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            fo = struct.unpack_from("<H", b, pos + 7)[0]
            bo = struct.unpack_from("<H", b, pos + 5)[0]
            blks.append({"pos": pos, "tag": t, "len": fo + 10, "ds": ds, "bo": bo, "fo": fo})
            pos += fo + 10
        else: raise ValueError(f"badtag {t:#x} @{pos}")
    return blks

F11, N = 50139, 100000
full11 = open(os.path.join(LOG, "fit_e05_i11_mix100k.bin"), "rb").read()[:F11]
orig11 = open(os.path.join(H, "inputs", "i11_mix100k.bin"), "rb").read()
blks = walk(full11)
for i, b in enumerate(blks):
    emit(f"S6 blocks11 blk{i} pos={b['pos']} tag={b['tag']:#x} len={b['len']} ds={b['ds']}" +
         (f" bo={b['bo']} fo={b['fo']}" if b["tag"] == 1 else ""))
emit(f"S6 sum_ds={sum(b['ds'] for b in blks)} N={N}")

def prefix_run(raw, orig):
    k = 0
    for a, b in zip(raw, orig):
        if a == b: k += 1
        else: break
    return k

# true prefix runs on stored S2/S3 ret0 outputs
for tag, T, orig in [("S2_T2", 2, orig11), ("S2_T960", 960, orig11), ("S2_T970", 970, orig11),
                     ("S2_T33733", 33733, orig11), ("S2_T33743", 33743, orig11)]:
    raw = open(os.path.join(LOG, tag + ".bin"), "rb").read()
    emit(f"S6 prefix {tag} run={prefix_run(raw, orig11)} dirty={sum(1 for x in raw if x != 0xCC)}")
orig9 = open(os.path.join(H, "inputs", "i09_rand4096.bin"), "rb").read()
for T in (2, 3, 7, 100):
    raw = open(os.path.join(LOG, f"S3_T{T}.bin"), "rb").read()
    emit(f"S6 prefix S3_T{T} run={prefix_run(raw, orig9)} dirty={sum(1 for x in raw if x != 0xCC)}")
# grid C staged? (all dirty0 — confirm one file)
raw = open(os.path.join(LOG, "C_i06_run1000_T1.bin"), "rb").read()
emit(f"S6 prefix C_i06_T1 run={prefix_run(raw, open(os.path.join(H,'inputs','i06_run1000.bin'),'rb').read())} len={len(raw)}")

# bisection: kept = 16396+j (into block2) and 49169+j (into block3), j=1..12; dst=N
for kept in [16396 + j for j in range(1, 13)] + [49169 + j for j in range(1, 13)]:
    tp = os.path.join(LOG, f"S6_kept{kept}.bin")
    open(tp, "wb").write(full11[:kept])
    r = call("dec", 0xE05, N, tp, f"S6_k{kept}")
    emit(f"S6 kept={kept} ret={r['ret']} dirty={r['dirty']} run={prefix_run(r['raw'], orig11)}")
out.close()
print("s6 done")
