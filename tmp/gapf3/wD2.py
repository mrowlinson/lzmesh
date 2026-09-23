# wD2.py - Wave D followups (10 cells).
import g3, random

g3.setlog("WAVE_D_LOG.md")
E = 0xE05

# D2b: sparser chain
needle = g3.rnd(64, 31337)
for s in (4096, 8192, 16384):
    n = 40960
    body = bytearray(g3.rnd(n, 6000 + s))
    p = 2048
    while p + 64 <= n:
        body[p:p + 64] = needle
        p += s
    g3.cell(E, bytes(body), f"d2b-s{s}")

# D2c: distinct needles @s128/s256, heads @64 bank (contiguous 64B)
for s in (128, 256):
    n = 40960
    body = bytearray(g3.rnd(n, 6100 + s))
    i = 0
    p = 4096
    while p + 64 <= n and 64 + (i + 1) * 64 <= 4096:
        nd = g3.rnd(64, 62000 + s * 10 + i)
        body[64 + i * 64:64 + (i + 1) * 64] = nd
        body[p:p + 64] = nd
        i += 1
        p += s
    g3.cell(E, bytes(body), f"d2c-s{s}-n{i}")

# D3b: A63 seed variance
for seed in (1, 2, 3):
    r = random.Random(seed)
    g3.cell(E, bytes(r.randrange(63) for _ in range(8192)), f"d3b-A63-s{seed}")

# D5b: k=9,10
def d5b(k):
    body = bytearray(g3.rnd(12288, 5150))
    hp = 256
    for i in range(k):
        L = 64 + i
        nd = g3.rnd(L, 57000 + i)
        body[hp:hp + L] = nd
        hp += L
        p = 5000 + i * 256
        body[p:p + L] = nd
    g3.cell(E, bytes(body), f"d5b-k{k}")

d5b(9)
d5b(10)

g3.emit("WAVE-D2-DONE")
