# wD.py - Wave D (20 cells).
import g3, random

g3.setlog("WAVE_D_LOG.md")
E = 0xE05

# D1: two-head selection + fillers
def d1(keep_near, keep_far, tag):
    body = bytearray(g3.rnd(12288, 5150))
    for i in range(10):
        nd = g3.rnd(64, 53000 + i)
        body[64 + i * 72:64 + i * 72 + 64] = nd
        body[4096 + i * 700:4096 + i * 700 + 64] = nd
    nd = g3.rnd(64, 55000)
    body[4500:4564] = nd if keep_near else g3.rnd(64, 55111)
    body[1000:1064] = nd if keep_far else g3.rnd(64, 55222)
    body[5000:5064] = nd
    g3.cell(E, bytes(body), f"d1-{tag}")

d1(True, True, "both")
d1(False, True, "killnear")
d1(True, False, "killfar")
d1(False, False, "killboth")

# D2: chained L64 @spacing s (rep-chain), n=40K
needle = g3.rnd(64, 31337)
for s in (128, 256, 512, 1024, 2048):
    n = 40960
    body = bytearray(g3.rnd(n, 6000 + s))
    p = 2048
    while p + 64 <= n:
        body[p:p + 64] = needle
        p += s
    g3.cell(E, bytes(body), f"d2-s{s}")

# D3: alphabet edges + levels
for A in (55, 63, 71):
    r = random.Random(2000 + A)
    g3.cell(E, bytes(r.randrange(A) for _ in range(8192)), f"d3-A{A}")
r = random.Random(2063)
a63 = bytes(r.randrange(63) for _ in range(8192))
g3.cell(0xE00, a63, "d3-A63-E00")
g3.cell(0xE09, a63, "d3-A63-E09")

# D4: straddle needle @ds1=16826 boundary (B2m-carrier) + early needle
def d4(keep, tag):
    full = bytearray(g3.rnd(30000, 6000))
    for i in range(60):
        nd = g3.rnd(64, 61000 + i)
        full[64 + i * 64:64 + (i + 1) * 64] = nd
        p = 4096 + i * 1024
        if p + 64 <= 30000:
            full[p:p + 64] = nd
    st = g3.rnd(164, 56000)
    full[3904:4068] = st
    if keep:
        full[16750:16914] = st  # straddles 16826
    else:
        full[16750:16914] = g3.rnd(164, 56111)
    g3.cell(E, bytes(full), f"d4-{tag}")

d4(True, "take")
d4(False, "kill")

# D5: k varied-L queries → tok-mode
def d5(k, tag):
    body = bytearray(g3.rnd(12288, 5150))
    hp = 256
    for i in range(k):
        L = 64 + i
        nd = g3.rnd(L, 57000 + i)
        body[hp:hp + L] = nd
        hp += L
        p = 5000 + i * 256
        body[p:p + L] = nd
    g3.cell(E, bytes(body), f"d5-k{k}")

d5(8, "k8")
d5(12, "k12")

# D6: L200 needle take+kill @E01
body = bytearray(g3.rnd(12288, 5150))
for i in range(10):
    nd = g3.rnd(64, 53000 + i)
    body[64 + i * 72:64 + i * 72 + 64] = nd
    body[4096 + i * 700:4096 + i * 700 + 64] = nd
nd = g3.rnd(200, 58000)
body[1000:1200] = nd
body[5000:5200] = nd
take = bytes(body)
kb = bytearray(take)
kb[5000:5200] = g3.rnd(200, 58111)
g3.cell(0xE01, take, "d6-take-E01")
g3.cell(0xE01, bytes(kb), "d6-kill-E01")

g3.emit("WAVE-D-DONE")
