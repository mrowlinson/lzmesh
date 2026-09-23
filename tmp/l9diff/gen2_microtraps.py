#!/usr/bin/env python3
"""gen2_microtraps.py — dense small sweep + parameterized copy/shift micro-traps."""
import os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "corpus2"
os.makedirs(OUT, exist_ok=True)

def w(name, data: bytes):
    with open(os.path.join(OUT, name), "wb") as f:
        f.write(data)

def textlike(n, seed):
    r = random.Random(seed)
    vocab = [bytes([r.randrange(97, 123) for _ in range(r.randrange(2, 9))]) for _ in range(300)]
    out = bytearray()
    while len(out) < n:
        out += vocab[r.randrange(len(vocab))] + b" "
    return bytes(out[:n])

# A. dense small sweep 450..1150 step 25 x 4 seeds
for n in range(450, 1175, 25):
    for s in range(4):
        w(f"dense_{n}_s{s}.bin", textlike(n, 31000 + s * 100000 + n))

# B. micro-traps: PREFIX + SRC + GAP + QUERY(copy of SRC, 1-byte shifted variants)
# Few matches -> few tokens -> RAW tokens hopefully.
def micro(seed, srclen, gap, qmode, tail=120):
    r = random.Random(seed)
    pre = bytes(r.randrange(65, 91) for _ in range(180))
    src = bytes(r.randrange(65, 91) for _ in range(srclen))
    gapb = bytes(r.randrange(97, 110) for _ in range(gap))
    if qmode == "exact":
        q = src
    elif qmode == "skip1":
        q = src[1:] + bytes([r.randrange(65, 91)])
    elif qmode == "pre1":
        q = bytes([r.randrange(48, 58)]) + src
    elif qmode == "mut1":
        q = bytearray(src); q[0] ^= 0x20; q = bytes(q)
    elif qmode == "mutmid":
        q = bytearray(src); q[len(q)//2] ^= 0x20; q = bytes(q)
    else:
        raise ValueError
    tailb = bytes(r.randrange(65, 91) for _ in range(tail))
    return pre + src + gapb + q + tailb

tid = 0
for srclen in (30, 60, 120, 250):
    for gap in (20, 100, 400):
        for qm in ("exact", "skip1", "pre1", "mut1", "mutmid"):
            for s in range(3):
                w(f"micro_{srclen}_{gap}_{qm}_s{s}.bin", micro(77000 + tid * 13 + s, srclen, gap, qm))
                tid += 1

# C. near-vs-far controlled: same match len at near dist vs far dist; near copy exact, far copy longer?
def nearfar(seed, seglen, neardist, fardist):
    r = random.Random(seed)
    seg = bytes(r.randrange(65, 91) for _ in range(seglen))
    # layout: [far src][filler][near src][gap=neardist-seglen][query=seg]
    # fardist measured query_start - far_start
    filler_len = fardist - neardist - seglen
    if filler_len < 50:
        filler_len = 50
    far = seg
    fill = bytes(r.randrange(97, 110) for _ in range(filler_len))
    near = seg
    gap_len = neardist - seglen
    if gap_len < 10:
        gap_len = 10
    gap = bytes(r.randrange(97, 110) for _ in range(gap_len))
    pre = bytes(r.randrange(65, 91) for _ in range(200))
    return pre + far + fill + near + gap + seg + bytes(r.randrange(65, 91) for _ in range(80))

for seglen in (25, 60, 150):
    for (nd, fd) in ((120, 2000), (300, 9000), (600, 20000)):
        for s in range(2):
            w(f"nf_{seglen}_{nd}_{fd}_s{s}.bin", nearfar(88000 + seglen + nd + s, seglen, nd, fd))

# D. periodic-with-defect: long period then phase choice at defect
def perdef(seed, per, n, ndef):
    r = random.Random(seed)
    pat = bytes(r.randrange(65, 91) for _ in range(per))
    buf = bytearray((pat * (n // per + 1))[:n])
    for i in range(ndef):
        pos = r.randrange(n // 2, n - 10)
        buf[pos] ^= 0x20
    return bytes(buf)

for per in (9, 13, 32, 70):
    for ndef in (1, 3):
        for s in range(2):
            w(f"perdef_{per}_{ndef}_s{s}.bin", perdef(99000 + per * 7 + s, per, 1200, ndef))

print("DONE")
