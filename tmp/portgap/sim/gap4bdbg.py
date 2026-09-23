#!/usr/bin/env python3
# gap4bdbg: replay first batch-vs-oneshot mismatch in isolation.
import os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap4batch import BatchOracle, R27, BIN_SIM
wrap = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/sim_oracle_27.sh"
def gen_input(rng, size, pattern):
    if size == 0: return b""
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
    if pattern == "random": return bytes(rng.randrange(256) for _ in range(size))
    if pattern == "textlike":
        w = ["the", "mesh", "block", "token", "stream", "Apple", "codec", "seed", "bytes"]
        o = bytearray()
        while len(o) < size: o += rng.choice(w).encode() + b" "
        return bytes(o[:size])
    if pattern == "sparse":
        b = bytearray(size)
        for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
        return bytes(b)
def one_run(op, sel, data, dec_size=0):
    cmd = [wrap, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", p.stderr[:200])
rng = random.Random(777)
sizes = [0, 1, 2, 7, 8, 9, 13, 21, 22, 31, 32, 33, 63, 64, 65, 100, 127, 128,
         129, 255, 256, 257, 511, 512, 513, 1000, 1024, 1025, 2048, 4096, 5000]
pats = ["run", "period", "alphabet", "random", "textlike", "sparse"]
sels = [0xe00, 0xe01, 0xe05, 0xe09]
N = 2000
bo = BatchOracle(R27, BIN_SIM)
enc_ops = []
for i in range(N // 2):
    enc_ops.append((sels[i % 4], gen_input(rng, sizes[i % len(sizes)], pats[(i // 4) % len(pats)])))
blobs = []
for sel, raw in enc_ops:
    st, blob = bo.run("enc", sel, raw)
    blobs.append((sel, raw, st, blob))
dec_ops = []
for sel, raw, st, blob in blobs:
    if st == "ok" and len(blob) > 0:
        dec_ops.append((sel, blob, len(raw), "clean"))
        mb = bytearray(blob)
        mb[rng.randrange(len(blob))] ^= (1 << rng.randrange(8))
        dec_ops.append((sel, bytes(mb), len(raw), "mut"))
        if len(blob) > 2:
            dec_ops.append((sel, blob[:rng.randrange(len(blob))], len(raw), "trunc"))
ops = [("enc", s, r, 0) for s, r in enc_ops] + [("dec", s, b, ol) for s, b, ol, _ in dec_ops]
# find first mismatch with FRESH batch client, sequential one-shot
bo2 = BatchOracle(R27, BIN_SIM)
first = None
for i, (op, sel, data, ol) in enumerate(ops):
    b = bo2.run(op, sel, data, ol)
    o = one_run(op, sel, data, ol)
    if (b[0], b[1]) != (o[0], o[1]):
        print(f"FIRST-MISMATCH op#{i} {op} {hex(sel)} inlen={len(data)} decsize={ol} batch={b[0]}/{len(b[1])} one={o[0]}/{len(o[1])}")
        first = (op, sel, data, ol)
        break
if first:
    op, sel, data, ol = first
    print(f"blob={data.hex()}")
    for t in range(3):
        b = bo2.run(op, sel, data, ol)
        print(f"  batch try{t}: {b[0]} {b[1].hex() if b[0]=='ok' else ''}")
    for t in range(3):
        o = one_run(op, sel, data, ol)
        print(f"  one try{t}: {o[0]} {o[1].hex() if o[0]=='ok' else ''}")
    # also try one-shot with EXACT dec_size (no +1024)
    cmd = [wrap, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(ol if ol else 1))
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, timeout=120, env=env)
    print(f"  one exact-decsize={ol if ol else 1}: rc={p.returncode} out={p.stdout.hex() if p.returncode==0 else ''}")
bo.close(); bo2.close()
