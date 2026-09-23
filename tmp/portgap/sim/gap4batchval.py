#!/usr/bin/env python3
# gap4batchval: batch_oracle vs one-shot wrapper agreement on same root.
# usage: gap4batchval.py <26|27|tvos> [nops]  (default 2000; 26 default 500)
# exit 0 iff 100% agree on (status, bytes) for every op.
import os, random, struct, subprocess, sys, concurrent.futures
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap4batch import BatchOracle, R26, R27, RTV, BIN_SIM, BIN_TVOS
ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
CFG = {"26": (R26, BIN_SIM, f"{ROOT}/tmp/portgap/sim/sim_oracle_26.sh"),
       "27": (R27, BIN_SIM, f"{ROOT}/tmp/portgap/sim/sim_oracle_27.sh"),
       "tvos": (RTV, BIN_TVOS, f"{ROOT}/tmp/portgap/sim/sim_oracle_tvos.sh")}
build = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else (500 if build == "26" else 2000)
root, binary, wrap = CFG[build]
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
    env = dict(os.environ, DECODE_SIZE=str(dec_size)) if op == "dec" else None
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=120, env=env)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
rng = random.Random(777)
sizes = [0, 1, 2, 7, 8, 9, 13, 21, 22, 31, 32, 33, 63, 64, 65, 100, 127, 128,
         129, 255, 256, 257, 511, 512, 513, 1000, 1024, 1025, 2048, 4096, 5000]
pats = ["run", "period", "alphabet", "random", "textlike", "sparse"]
sels = [0xe00, 0xe01, 0xe05, 0xe09]
# phase 1: enc ops via batch (fast) to get blobs; then dec ops on blobs+mutants
bo = BatchOracle(root, binary)
enc_ops = []
for i in range(N // 2):
    sels_i = sels[i % 4]
    raw = gen_input(rng, sizes[i % len(sizes)], pats[(i // 4) % len(pats)])
    enc_ops.append((sels_i, raw))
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
print(f"build={build} enc={len(enc_ops)} dec={len(dec_ops)} batch_nops={bo.nops}", flush=True)
# phase 2: one-shot everything in parallel, compare vs batch results
# NOTE: +1024 slack on dec ops for BOTH sides (battery/DECODE_SIZE semantics;
# Apple refusal is slack-sensitive on some mutants — exact-vs-slack differ).
ops = [("enc", s, r, 0) for s, r in enc_ops] + [( "dec", s, b, ol + 1024) for s, b, ol, _ in dec_ops]
def one(i):
    op, sel, data, ol = ops[i]
    return one_run(op, sel, data, ol)
ones = [None] * len(ops)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for i, res in enumerate(ex.map(one, range(len(ops)))):
        ones[i] = res
# phase 3: batch the same ops (fresh client), compare
bo2 = BatchOracle(root, binary)
bad = 0
for i, (op, sel, data, ol) in enumerate(ops):
    b = bo2.run(op, sel, data, ol)
    o = ones[i]
    if o[0] in ("timeout", "crash"):
        print(f"ONESHOT-{o[0]} op#{i} {op} {hex(sel)} len={len(data)}")
        bad += 1
    elif (b[0], b[1]) != (o[0], o[1]):
        print(f"MISMATCH op#{i} {op} {hex(sel)} len={len(data)} batch={b[0]}/{len(b[1])} one={o[0]}/{len(o[1])}")
        bad += 1
        if bad > 10: break
bo.close(); bo2.close()
print(f"build={build} compared={len(ops)} mismatches={bad} -> {'AGREE-100%' if bad == 0 else 'DIVERGE'}")
sys.exit(0 if bad == 0 else 1)
