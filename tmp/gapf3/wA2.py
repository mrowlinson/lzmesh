# wA2.py - Wave A make-up (19 cells).
import g3

g3.setlog("WAVE_A_LOG.md")
E = 0xE05

# A1m: seed11 take + FULL kill (re-randomize whole planted 200B)
H = g3.rnd(256, 11); body = bytearray(g3.rnd(4000, 12))
body[2000:2200] = H[8:208]
take = bytes(H) + bytes(body)
kb = bytearray(take)
kb[256 + 2000:256 + 2200] = g3.rnd(200, 4242)
g3.cell(E, take, "a1m-take")
g3.cell(E, bytes(kb), "a1m-fullkill")

# A2m-near: same geometry as a2-near + full kill + half kills
body = bytearray(g3.rnd(24 * 1024 + 4096, 777))
needles = [g3.rnd(32, 5000 + i) for i in range(24)]
for i, nd in enumerate(needles):
    body[64 + i * 40:64 + i * 40 + 32] = nd
    body[4096 + i * 1024:4096 + i * 1024 + 32] = nd
take = bytes(body)
kb = bytearray(take)
for i in range(24):
    kb[4096 + i * 1024:4096 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
g3.cell(E, take, "a2m-take-near")
g3.cell(E, bytes(kb), "a2m-fullkill-near")
for half, rng in (("h1", range(0, 12)), ("h2", range(12, 24))):
    hb = bytearray(take)
    for i in rng:
        hb[4096 + i * 1024:4096 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
    g3.cell(E, bytes(hb), f"a2m-halfkill-{half}")

# A2m-far: 200x L200 dense, spacing 20K, D 20K..4M
G, N, L = 20000, 200, 200
body = bytearray(g3.rnd(N * G + 8192, 31337))
for i in range(N):
    nd = g3.rnd(L, 60000 + i)
    body[128 + i * (L + 8):128 + i * (L + 8) + L] = nd
    body[8192 + i * G:8192 + i * G + L] = nd
take = bytes(body)
kb = bytearray(take)
for i in range(N):
    kb[8192 + i * G:8192 + i * G + L] = g3.rnd(L, 70000 + i)
g3.cell(E, take, "a2m-take-far")
g3.cell(E, bytes(kb), "a2m-fullkill-far")

# A3m: Q-run carrier, plant L bytes at 2000, + all-Q baseline
H = g3.rnd(256, 99)
base = bytes(H) + b"Q" * 4000
g3.cell(E, base, "a3m-base")
for L in (4, 6, 8, 9, 12, 16):
    body = bytearray(b"Q" * 4000)
    body[2000:2000 + L] = H[8:8 + L]
    g3.cell(E, bytes(H) + bytes(body), f"a3m-L{L}")

# A4m: 80x64B take + full kill
needle = g3.rnd(64, 31337); body = bytearray(g3.rnd(80 * 512 + 1024, 555))
for i in range(80):
    body[512 + i * 512:512 + i * 512 + 64] = needle
take = bytes(body)
kb = bytearray(take)
for i in range(80):
    kb[512 + i * 512:512 + i * 512 + 64] = g3.rnd(64, 80000 + i)
g3.cell(E, take, "a4m-take80")
g3.cell(E, bytes(kb), "a4m-fullkill80")

# A5m: 100x L500, spacing 160K, D 160K..16M
G, N, L = 160000, 100, 500
body = bytearray(g3.rnd(N * G + 65536, 2718))
for i in range(N):
    nd = g3.rnd(L, 61000 + i)
    body[256 + i * (L + 16):256 + i * (L + 16) + L] = nd
    body[65536 + i * G:65536 + i * G + L] = nd
take = bytes(body)
kb = bytearray(take)
for i in range(N):
    kb[65536 + i * G:65536 + i * G + L] = g3.rnd(L, 71000 + i)
g3.cell(E, take, "a5m-take-far")
g3.cell(E, bytes(kb), "a5m-fullkill-far")

g3.emit("WAVE-A2-DONE")
