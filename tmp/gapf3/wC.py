# wC.py - Wave C black-box (16 cells) + index parser.
import g3, subprocess, struct

g3.setlog("WAVE_C_LOG.md")
E = 0xE05

# C1: 100 distinct L5 far-field
body = bytearray(g3.rnd(99 * 112 + 8192, 4242))
for i in range(100):
    nd = g3.rnd(5, 796000 + i)
    body[64 + i * 5:64 + (i + 1) * 5] = nd
    if i > 0:
        p = 2048 + (i - 1) * 112
        body[p:p + 5] = nd
take = bytes(body)
kb = bytearray(take)
for i in range(99):
    kb[2048 + i * 112:2048 + i * 112 + 5] = g3.rnd(5, 797000 + i)
g3.cell(E, take, "c1-take100")
g3.cell(E, bytes(kb), "c1-kill100")
for half, rng in (("h1", range(0, 50)), ("h2", range(50, 99))):
    hb = bytearray(take)
    for i in rng:
        hb[2048 + i * 112:2048 + i * 112 + 5] = g3.rnd(5, 797000 + i)
    g3.cell(E, bytes(hb), f"c1-half-{half}")

# C2: B2m-carrier prefix, n around ds1=16826
for n in (16726, 16825, 16827, 16926):
    full = bytearray(g3.rnd(16926, 6000))
    for i in range(60):
        nd = g3.rnd(64, 61000 + i)
        full[64 + i * 64:64 + (i + 1) * 64] = nd
        p = 4096 + i * 1024
        if p + 64 <= 16926:
            full[p:p + 64] = nd
    g3.cell(E, bytes(full[:n]), f"c2-n{n}")

# C3: index geometry on 3 carriers
import random
r = random.Random(1234); ACGT = b"ACGT"
acgt = bytes(ACGT[r.randrange(4)] for _ in range(4096))
g3.cell(E, acgt, "c3-acgt")
g3.cell(E, g3.rnd(256, 99) + b"Q" * 3840, "c3-qrun")
g3.cell(E, acgt[:2048] + b"Q" * 2048, "c3-mixed")

def index_parse(tag):
    b = open(f"cells/{tag}.lz", "rb").read()
    # first C block geometry
    pos = 0
    assert b[0] == 1
    ds = struct.unpack_from("<I", b, 1)[0]
    bo = struct.unpack_from("<H", b, 5)[0]
    fo = struct.unpack_from("<H", b, 7)[0]
    region = fo - bo
    if region == 0:
        g3.emit(f"INDEX {tag} region=0 empty-bs")
        return
    ib = b[pos + fo - 1] >> 3
    isize = max(4, (7 * ib + 12) // 8)
    payload = region - isize
    g3.emit(f"INDEX {tag} region={region} ib={ib} isize={isize} payload={payload}")
    if 1 <= ib <= 23 and payload > 0:
        lanes = []
        for i in range(7):
            bit = i * ib
            w = struct.unpack_from("<I", b, pos + bo + payload + bit // 8)[0]
            lanes.append((w >> (bit % 8)) & ((1 << ib) - 1))
        lanes.append(payload - sum(lanes))
        import math
        pred = math.floor(math.log2(max(lanes))) + 1 if max(lanes) > 0 else -1
        g3.emit(f"INDEX {tag} lanes={lanes} maxlane={max(lanes)} ib_pred={pred} match={int(pred == ib)}")

for t in ("c3-acgt", "c3-qrun", "c3-mixed"):
    index_parse(t)

# C4.1: A2m-near clone
body = bytearray(g3.rnd(24 * 1024 + 4096, 777))
for i in range(24):
    nd = g3.rnd(32, 5000 + i)
    body[64 + i * 40:64 + i * 40 + 32] = nd
    body[4096 + i * 1024:4096 + i * 1024 + 32] = nd
g3.cell(E, bytes(body), "c4-near24")

# C5: selector scans x2 inputs
for tag, data in (("c5-dense", bytes(body)), ("c5-rnd", g3.rnd(4096, 31337))):
    ib = f"cells/{tag}.bin"
    open(ib, "wb").write(data)
    rr = subprocess.run(["./gapf3_probe", "scan", "0xE00", "0xE0F", ib],
                        capture_output=True, text=True, timeout=300)
    ok = 0
    for line in rr.stdout.strip().split("\n"):
        g3.emit(f"SCAN {tag} {line}")
        p = dict(t.split("=") for t in line.split())
        if int(p.get("enc", "0")) > 0:
            ok += 1
    g3.emit(f"SCAN {tag} nonzero={ok}")

# C6: d64-gap1 + 10 fillers
body = bytearray(g3.rnd(12288, 5150))
for i in range(10):
    nd = g3.rnd(64, 53000 + i)
    body[64 + i * 72:64 + i * 72 + 64] = nd
    body[4096 + i * 700:4096 + i * 700 + 64] = nd
gnd = g3.rnd(64, 54000)
body[1024:1088] = gnd
q = 1088
body[q:q + 32] = gnd[0:32]
body[q + 32] = gnd[32] ^ 0xFF
body[q + 33:q + 64] = gnd[33:64]
take = bytes(body)
kb = bytearray(take)
kb[q:q + 64] = g3.rnd(64, 54111)
g3.cell(E, take, "c6-take-gap1")
g3.cell(E, bytes(kb), "c6-kill-gap1")

g3.emit("WAVE-C-BB-DONE")
