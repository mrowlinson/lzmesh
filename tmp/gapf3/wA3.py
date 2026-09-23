# wA3.py - short-query nano-followup + low-entropy far-distance (13 cells).
import g3, random

g3.setlog("WAVE_A_LOG.md")
E, E0 = 0xE05, 0xE00

# ACGT carrier: head 256 ACGT-rnd + body 4000 ACGT-rnd; plant L 0xFF bytes @2000
r = random.Random(1234)
ACGT = b"ACGT"
H = bytes(ACGT[r.randrange(4)] for _ in range(256))
B0 = bytes(ACGT[r.randrange(4)] for _ in range(4000))
Hb = bytearray(H)
Hb[8:24] = b"\xff" * 16
H = bytes(Hb)
for L in (4, 6, 8, 9, 12, 16):
    body = bytearray(B0)
    body[2000:2000 + L] = b"\xff" * L
    g3.cell(E, H + bytes(body), f"a3n-L{L}")

# E00 marginals on Q-carrier
Hq = g3.rnd(256, 99)
for L in (4, 16):
    body = bytearray(b"Q" * 4000)
    body[2000:2000 + L] = Hq[8:8 + L]
    g3.cell(E0, bytes(Hq) + bytes(body), f"ae00-L{L}")

# Q-carrier E05 L=1,2,3
for L in (1, 2, 3):
    body = bytearray(b"Q" * 4000)
    body[2000:2000 + L] = Hq[8:8 + L]
    g3.cell(E, bytes(Hq) + bytes(body), f"aq-L{L}")

# A5n: 16M Q-carrier, 100 planted L500 random needles, D 160K..16M
G, N, L = 160000, 100, 500
body = bytearray(b"Q" * (N * G + 65536))
for i in range(N):
    nd = g3.rnd(L, 62000 + i)
    body[256 + i * (L + 16):256 + i * (L + 16) + L] = nd
    body[65536 + i * G:65536 + i * G + L] = nd
take = bytes(body)
kb = bytearray(take)
for i in range(N):
    kb[65536 + i * G:65536 + i * G + L] = b"Q" * L
g3.cell(E, take, "a5n-take-farQ")
g3.cell(E, bytes(kb), "a5n-kill-farQ")

g3.emit("WAVE-A3-DONE")
