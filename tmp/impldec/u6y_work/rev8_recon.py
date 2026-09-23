#!/usr/bin/env python3
"""u6y REV-8 recon: rebuild the 8 round9 REVERSE_ASYM mutants from pool
native streams + decfuzz_r9 recipe (op=OPS[m%18], seed=input|sel|m).
Verify stream_sha + mut_sha vs .metas, then lane-decode (expect 8/8 refuse).
All inputs = fuzzdec-round artifacts (redrive-authorized own-rig outputs).
Usage: rev8_recon.py <workdir>
"""
import base64, glob, hashlib, json, os, random, subprocess, sys
W = sys.argv[1]
FZ = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"
OPS = ["append_garbage", "bit1", "bit3", "byte1", "byte4", "dup_concat",
       "empty", "ff_fill", "head_cut", "onebyte", "prepend_garbage",
       "splice_del", "splice_ins", "swap2", "trunc1", "truncN",
       "trunc_half", "zeros"]

def seed_rng(input_id, sel, idx):
    h = hashlib.sha256(("%s|%s|%d" % (input_id, sel, idx)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

def mutate(op, rng, stream):
    n = len(stream)
    if op == "bit1" or op == "bit3":
        b = bytearray(stream)
        for pos in rng.sample(range(n * 8), min(n * 8, 1 if op == "bit1" else 3)):
            b[pos // 8] ^= (1 << (pos % 8))
        return bytes(b)
    if op == "byte1" or op == "byte4":
        b = bytearray(stream)
        for i in rng.sample(range(n), min(n, 1 if op == "byte1" else 4)):
            b[i] = rng.randrange(256)
        return bytes(b)
    if op == "swap2":
        b = bytearray(stream)
        i = rng.randrange(n - 1)
        b[i], b[i + 1] = b[i + 1], b[i]
        return bytes(b)
    raise ValueError("rev8-unexpected-op " + op)

def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]

# pool streams
pool = {}
for jf in glob.glob(FZ + "/shard0*.pool.jsonl"):
    with open(jf) as f:
        for line in f:
            r = json.loads(line)
            pool[(r["input"], r["selector"])] = base64.b64decode(r["stream_b64"])
print(f"pool rows: {len(pool)}")

r8 = [l.split()[1] for l in open(
    "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u6x_redrive/a8rev8.txt")]
VD = os.path.join(W, "vec-rev8")
os.makedirs(VD, exist_ok=True)
ok = 0
bins = []
for vpath in r8:
    meta = json.load(open(vpath + ".meta"))
    key = (meta["input"], meta["selector"])
    stream = pool[key]
    assert sha16(stream) == meta["stream_sha"], ("stream mismatch", key)
    m = meta["mut_idx"]
    assert OPS[m % 18] == meta["mut"], ("op mismatch", m, meta["mut"])
    mut = mutate(meta["mut"], seed_rng(meta["input"], meta["selector"], m), stream)
    assert len(mut) == meta["mut_len"] and sha16(mut) == meta["mut_sha"], ("MUT MISMATCH", vpath)
    name = os.path.basename(vpath)
    open(os.path.join(VD, name), "wb").write(mut)
    bins.append(os.path.join(VD, name))
    ok += 1
    print(f"  recon-ok {name} {meta['mut']} m={m} {len(mut)}B")
print(f"REV8-RECON: {ok}/8 sha-verified")
for x in os.listdir(os.path.join(W, "out")):
    if x.startswith("r8."):
        os.remove(os.path.join(W, "out", x))
p = subprocess.run([os.path.join(W, "redrive_y"), "70000", os.path.join(W, "out", "r8")] + bins,
                   capture_output=True, text=True, timeout=300)
ref = 0
for line in p.stdout.splitlines():
    t = line.split()
    v = int(t[0])
    ref += (v == 0)
    print(f"  lane ret={v} {os.path.basename(t[1])}" + ("" if v == 0 else " *** REOPENED"))
print(f"REV-8 lane: {ref}/{len(bins)} refused")
