# wE.py - Wave E black-box + state (15 cells; lldb b5 = 16th).
import g3

g3.setlog("WAVE_E_LOG.md")
E = 0xE05

# E1.1: E01 on near24 layout
body = bytearray(g3.rnd(24 * 1024 + 4096, 777))
for i in range(24):
    nd = g3.rnd(32, 5000 + i)
    body[64 + i * 40:64 + i * 40 + 32] = nd
    body[4096 + i * 1024:4096 + i * 1024 + 32] = nd
g3.cell(0xE01, bytes(body), "e1-near24-E01")
open("cells/e1-near24.bin", "wb").write(bytes(body))

# E1.3: state words E01 + E00
g3.cell(0xE01, bytes(body), "e1-state-E01", mode="state")
g3.cell(0xE00, bytes(body), "e1-state-E00", mode="state")

# E2: multi-gap take/decoy @D2K + fillers
def e2(gaps, tag):
    segs = gaps + 1
    L = 20
    body = bytearray(g3.rnd(12288, 5150))
    for i in range(10):
        nd = g3.rnd(64, 53000 + i)
        body[64 + i * 72:64 + i * 72 + 64] = nd
        body[4096 + i * 700:4096 + i * 700 + 64] = nd
    tot = segs * L + gaps
    nd = g3.rnd(tot, 59000 + gaps)
    body[1000:1000 + tot] = nd
    q = bytearray(nd)
    for g in range(gaps):
        q[(g + 1) * L + g] ^= 0xFF
    body[3000:3000 + tot] = bytes(q)
    take = bytes(body)
    kb = bytearray(take)
    kb[3000:3000 + tot] = g3.rnd(tot, 59111)
    g3.cell(E, take, f"e2-take-{tag}")
    g3.cell(E, bytes(kb), f"e2-kill-{tag}")

e2(3, "3gap")
e2(1, "1gap")

# E3: mod periods
for p in (8, 64):
    seed = g3.rnd(p, 999)
    g3.cell(E, (seed * 200)[: 200 * p], f"e3-per{p}")

# E4: eviction gaps. head@64, query@Q=64+G, fillers after (D2048 pairs).
for G in (100000, 1000000):
    Q = 64 + G
    n = Q + 5592
    body = bytearray(g3.rnd(n, 4242))
    gnd = g3.rnd(32, 54000)
    body[64:96] = gnd
    body[Q:Q + 32] = gnd
    for i in range(10):
        nd = g3.rnd(64, 53000 + i)
        hp = Q + 1024 + i * 140
        body[hp:hp + 64] = nd
        body[hp + 2048:hp + 2112] = nd
    g3.cell(E, bytes(body), f"e4-G{G}")

# E5: ACGT @E01/E09
import random
r = random.Random(1234); ACGT = b"ACGT"
acgt = bytes(ACGT[r.randrange(4)] for _ in range(4096))
g3.cell(0xE01, acgt, "e5-acgt-E01")
g3.cell(0xE09, acgt, "e5-acgt-E09")

# E6: exact-cost-tie D300+D400 (sb5) L64 + fillers
body = bytearray(g3.rnd(12288, 5150))
for i in range(10):
    nd = g3.rnd(64, 53000 + i)
    body[64 + i * 72:64 + i * 72 + 64] = nd
    body[4096 + i * 700:4096 + i * 700 + 64] = nd
nd = g3.rnd(64, 55000)
body[4700:4764] = nd   # D300
body[4600:4664] = nd   # D400
body[5000:5064] = nd
take = bytes(body)
kb = bytearray(take)
kb[5000:5064] = g3.rnd(64, 55111)
kb[4700:4764] = g3.rnd(64, 55222)
kb[4600:4664] = g3.rnd(64, 55333)
g3.cell(E, take, "e6-tie-both")
g3.cell(E, bytes(kb), "e6-tie-killboth")

g3.emit("WAVE-E-BB-DONE")
