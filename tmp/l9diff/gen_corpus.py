#!/usr/bin/env python3
"""gen_corpus.py — own trap/corpus generator for L9-vs-L5 hunt. Deterministic (seeded)."""
import os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "corpus"
os.makedirs(OUT, exist_ok=True)

def w(name, data: bytes):
    p = os.path.join(OUT, name)
    with open(p, "wb") as f:
        f.write(data)
    print(f"{name} {len(data)}")

R = random.Random(1337)

# 1. runs / zeros
w("run_A_4k.bin", b"A" * 4096)
w("zeros_64k.bin", b"\x00" * 65536)

# 2. periodic
for per in (3, 4, 8, 16, 64, 256):
    pat = bytes((i * 37 + 11) % 256 for i in range(per))
    w(f"periodic_p{per}_16k.bin", (pat * (16384 // per + 1))[:16384])

# 3. text-like
words = b"the quick brown fox jumps over the lazy dog packet encode block token match distance ".split(b" ")
txt = b" ".join(words[i % len(words)] for i in range(6000))
w("text_40k.bin", (txt * 3)[:40000])

# 4. random alphabets
for a in (2, 4, 16, 256):
    w(f"rand_alpha{a}_16k.bin", bytes(R.randrange(a) for _ in range(16384)))

# 5. high-entropy mix: random + embedded repeats every ~1K
base = bytearray(R.randrange(256) for _ in range(32768))
chunk = bytes(R.randrange(256) for _ in range(200))
for off in range(0, 32768, 1500):
    base[off:off+200] = chunk
w("himix_32k.bin", bytes(base))

# 6. near-vs-far: match available at dist ~100 and dist ~50000
seg = bytes(R.randrange(256) for _ in range(500))
buf = bytearray(R.randrange(256) for _ in range(60000))
buf[1000:1500] = seg          # far copy
buf[59000:59500] = seg        # near copy (dist ~500 from use)
buf[59500:60000] = seg[:500]  # use site: near dist 500, far dist 58500
w("nearfar_60k.bin", bytes(buf))

# 7. p-vs-p+1 trap family: at p a medium match, at p+1 a longer match.
# Build: unique filler, then body X at dist D1 from p, body Y-long at dist D2 from p+1.
def trap_p1(seed, len_p, len_p1, dist_p, dist_p1, tail=64):
    r = random.Random(seed)
    body_p = bytes(r.randrange(256) for _ in range(len_p))
    body_p1 = bytes(r.randrange(256) for _ in range(len_p1))
    # layout: [src_p][gap][src_p1][gap2][p: body_p ... ][p+1 site...]
    # simpler: place sources, then query region = X + Y where X's prefix matches src_p, Y matches src_p1
    filler = lambda n: bytes(r.randrange(256) for _ in range(n))
    src_p = body_p
    src_p1 = body_p1
    # query: byte Q0 then body_p1 (so p starts with Q0+..., p+1 starts with body_p1)
    q0 = bytes([r.randrange(256)])
    # ensure p itself matches src_p for len_p: query[p:p+len_p] must equal src_p.
    # construct query = src_p (len_p bytes) but with query[1:1+len_p1]==src_p1 -> need src_p[1:]==src_p1 prefix overlap.
    # easiest: choose src_p1 first, then src_p = Q0 + src_p1[:len_p-1] + extra? then p-match len limited.
    # Instead: craft directly: query[0]=Q0; query[1:]=src_p1; and src_p = query[0:len_p].
    query = q0 + src_p1 + filler(tail)
    src_p = query[:len_p]
    parts = [filler(3000), src_p, filler(dist_p - len(src_p) - 3000 if dist_p - len(src_p) - 3000 > 0 else 100)]
    # place src_p1 at dist_p1 before query start+1
    # current len L0; query starts at L0 + gap + len(src_p1); want (query_start+1)-(src_p1_start)=dist_p1
    # -> gap+len(src_p1)-1... solve gap = dist_p1+1-len(src_p1)... must be >=50
    L0 = sum(len(x) for x in parts)
    gap2 = dist_p1 + 1 - len_p1
    if gap2 < 50:
        gap2 = 50  # distorts dist_p1; record actual
    parts += [filler(200), src_p1, filler(gap2 - 200), query]
    data = b"".join(parts)
    qstart = len(data) - len(query)
    actual_dp = qstart - 3000
    actual_dp1 = (qstart + 1) - (qstart - gap2)
    return data, actual_dp, actual_dp1

tid = 0
for (lp, lp1, dp, dp1) in [(12, 60, 2000, 500), (12, 200, 4000, 300),
                            (20, 100, 1000, 100), (9, 50, 500, 60),
                            (30, 300, 8000, 2000), (12, 60, 30000, 500)]:
    data, adp, adp1 = trap_p1(9000 + tid, lp, lp1, dp, dp1)
    w(f"trap_p1_{lp}_{lp1}_{dp}_{dp1}.bin", data)
    tid += 1

# 8. size ladder (text-like compressible) incl hash-step boundaries
def textlike(n, seed):
    r = random.Random(seed)
    vocab = [bytes([r.randrange(97, 123) for _ in range(r.randrange(2, 9))]) for _ in range(300)]
    out = bytearray()
    while len(out) < n:
        out += vocab[r.randrange(len(vocab))] + b" "
    return bytes(out[:n])

for n in (4096, 8191, 8192, 8193, 16383, 16384, 16385, 32767, 32768, 32769,
          65535, 65536, 65537, 131072, 262144, 524288, 1048576, 2097152):
    w(f"ladder_{n}.bin", textlike(n, 5000 + n % 777))

# 9. small sizes for RAW-token reads (10..1500 bytes, structured)
for n in (22, 30, 50, 100, 200, 500, 1000, 1500):
    w(f"small_text_{n}.bin", textlike(n, 7000 + n))
# small p-vs-p+1 with tiny distances (<=8 => suffix_bits=0, fully readable w/o lanes)
def tiny_trap(seed):
    r = random.Random(seed)
    # distance-1..8 matches only: build from short-period pattern + perturbation
    pat = bytes(r.randrange(65, 90) for _ in range(7))
    buf = bytearray((pat * 40)[:260])
    # perturb: at p region create choice: literal vs rep match
    buf[100:110] = bytes(r.randrange(97, 110) for _ in range(10))
    buf[200:210] = bytes(buf[100:110])  # exact repeat at dist 100 (suffix>0, hmm)
    return bytes(buf)
w("tiny_rep.bin", tiny_trap(42))

print("DONE")
