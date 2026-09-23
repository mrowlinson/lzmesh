# wA.py - Wave A: finder census core (22 cells).
import g3

g3.setlog("WAVE_A_LOG.md")
E = 0xE05

# A1 head-miss x seeds: H=rnd(256,s); body=rnd(4000,s+1) with body[2000:2200]=H[8:208]
for s in (11, 22, 33, 44):
    H = g3.rnd(256, s); body = bytearray(g3.rnd(4000, s + 1))
    body[2000:2200] = H[8:208]
    take = bytes(H) + bytes(body)
    kill = g3.kill1(take, 256 + 2000 + 100)
    g3.cell(E, take, f"a1-take-s{s}")
    g3.cell(E, kill, f"a1-kill-s{s}")

# A2 lottery: 24 planted L=32 matches, near band (spacing 1K, D~1-24K) vs far (D~4M)
for band, gap, base in (("near", 1024, 0), ("far", 170000, 0)):
    body = bytearray(g3.rnd(24 * gap + 4096, 777))
    needles = [g3.rnd(32, 5000 + i) for i in range(24)]
    for i, nd in enumerate(needles):
        headpos = 64 + i * 40
        body[headpos:headpos + 32] = nd
        qpos = 4096 + i * gap
        body[qpos:qpos + 32] = nd
    take = bytes(body)
    kb = bytearray(take)
    for i in range(24):
        kb[4096 + i * gap + 16] ^= 0xFF
    g3.cell(E, take, f"a2-take-{band}")
    g3.cell(E, bytes(kb), f"a2-kill-{band}")

# A3 short-query: fixed body, plant L bytes of head copy at same pos, L sweep
H = g3.rnd(256, 99); B0 = g3.rnd(4000, 100)
for L in (4, 6, 8, 9, 12, 16):
    body = bytearray(B0)
    body[2000:2000 + L] = H[8:8 + L]
    g3.cell(E, bytes(H) + bytes(body), f"a3-L{L}")

# A4 N>64: 80 identical 64B needles spaced 512B in rnd body
needle = g3.rnd(64, 31337); body = bytearray(g3.rnd(80 * 512 + 1024, 555))
for i in range(80):
    p = 512 + i * 512
    body[p:p + 64] = needle
take = bytes(body)
kb = bytearray(take)
for i in range(80):
    kb[512 + i * 512 + 32] ^= 0xFF
g3.cell(E, take, "a4-take80")
g3.cell(E, bytes(kb), "a4-kill80")

# A5 dist-values: L=64 at D=8 and D=16M
H = g3.rnd(128, 7)
g3.cell(E, bytes(H) + bytes(H[0:64]) + g3.rnd(3000, 8), "a5-D8")
big = bytearray(g3.rnd(16777216 + 512, 9))
big[16777216:16777216 + 64] = big[0:64]
g3.cell(E, bytes(big), "a5-D16M")

g3.emit("WAVE-A-DONE")
