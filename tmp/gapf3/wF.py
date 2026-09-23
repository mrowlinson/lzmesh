# wF.py - Wave F black-box (27 cells).
import g3

g3.setlog("WAVE_F_LOG.md")
E = 0xE05

# F1: L9 scans
body = bytearray(g3.rnd(24 * 1024 + 4096, 777))
for i in range(24):
    nd = g3.rnd(32, 5000 + i)
    body[64 + i * 40:64 + i * 40 + 32] = nd
    body[4096 + i * 1024:4096 + i * 1024 + 32] = nd
g3.cell(0xE09, bytes(body), "f1-near24-E09")
l5 = bytearray(g3.rnd(399 * 112 + 12288, 4242))
for i in range(400):
    nd = g3.rnd(5, 794000 + 5 * 1000 + i)
    l5[64 + i * 5:64 + (i + 1) * 5] = nd
    if i > 0:
        p = 8192 + (i - 1) * 112
        l5[p:p + 5] = nd
g3.cell(0xE09, bytes(l5), "f1-L5-E09")
g3.cell(E, bytes(body), "f1-near24-E05b")

# F4: D00 edges
g3.cell(E, b"A", "f4-1B")
g3.cell(E, b"", "f4-empty")

# F5: octet alignments (L16, one query per mod-8 class, distinct, D~4K)
ob = bytearray(g3.rnd(8192, 4242))
for i in range(10):
    nd = g3.rnd(64, 53000 + i)
    ob[64 + i * 72:64 + i * 72 + 64] = nd
    ob[4096 + i * 300:4096 + i * 300 + 64] = nd
for a in range(8):
    nd = g3.rnd(16, 60000 + a)
    ob[3000 + a * 24:3000 + a * 24 + 16] = nd
    p = 7000 + a * 65
    assert p % 8 == a
    ob[p:p + 16] = nd
take = bytes(ob)
kb = bytearray(take)
for a in range(8):
    p = 7000 + a * 65
    kb[p:p + 16] = g3.rnd(16, 60100 + a)
g3.cell(E, take, "f5-oct-take")
g3.cell(E, bytes(kb), "f5-oct-kill")

# F6: Q grids
for L, nm in ((7, "q1a-L7"),):
    bb = bytearray(g3.rnd(399 * 112 + 12288, 4242))
    for i in range(400):
        nd = g3.rnd(L, 794000 + L * 1000 + i)
        bb[64 + i * L:64 + (i + 1) * L] = nd
        if i > 0:
            p = 8192 + (i - 1) * 112
            bb[p:p + L] = nd
    tk = bytes(bb)
    kk = bytearray(tk)
    for i in range(399):
        kk[8192 + i * 112:8192 + i * 112 + L] = g3.rnd(L, 795000 + L * 1000 + i)
    g3.cell(E, tk, f"f6-{nm}-take")
    g3.cell(E, bytes(kk), f"f6-{nm}-kill")
# Q1b plus2rep: L32 take @5000 (head @3000) + rep-query @5034 (head @3034)
qb = bytearray(g3.rnd(12288, 5150))
for i in range(10):
    nd = g3.rnd(64, 53000 + i)
    qb[64 + i * 72:64 + i * 72 + 64] = nd
    qb[4096 + i * 700:4096 + i * 700 + 64] = nd
n1 = g3.rnd(32, 61000); n2 = g3.rnd(32, 61001)
qb[3000:3032] = n1
qb[5000:5032] = n1
qb[3034:3066] = n2
qb[5034:5066] = n2
tk = bytes(qb)
kk = bytearray(tk)
kk[5034:5066] = g3.rnd(32, 61111)
g3.cell(E, tk, "f6-q1b-take")
g3.cell(E, bytes(kk), "f6-q1b-kill")
# Q2 L10 single + fillers (d-count)
lb = bytearray(g3.rnd(12288, 5150))
for i in range(10):
    nd = g3.rnd(64, 53000 + i)
    lb[64 + i * 72:64 + i * 72 + 64] = nd
    lb[4096 + i * 700:4096 + i * 700 + 64] = nd
nl = g3.rnd(10, 62000)
lb[1000:1010] = nl
lb[5000:5010] = nl
g3.cell(E, bytes(lb), "f6-q2-L10")
# COLD reencode
g3.cell(E, bytes(body), "f6-cold-near24")

# F7 localizer: 8q L32
loc = bytearray(g3.rnd(8 * 1024 + 8192, 777))
for i in range(8):
    nd = g3.rnd(32, 5000 + i)
    loc[64 + i * 40:64 + i * 40 + 32] = nd
    loc[4096 + i * 1024:4096 + i * 1024 + 32] = nd
tk = bytes(loc)
kk = bytearray(tk)
for i in range(8):
    kk[4096 + i * 1024:4096 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
g3.cell(E, tk, "f7-take8")
g3.cell(E, bytes(kk), "f7-kill8")
for i in range(8):
    sk = bytearray(tk)
    sk[4096 + i * 1024:4096 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
    g3.cell(E, bytes(sk), f"f7-ko{i}")

# take-trigger: L9 single + fillers @4 levels
for A in (0xE00, 0xE01, 0xE05, 0xE09):
    tb = bytearray(g3.rnd(12288, 5150))
    for i in range(10):
        nd = g3.rnd(64, 53000 + i)
        tb[64 + i * 72:64 + i * 72 + 64] = nd
        tb[4096 + i * 700:4096 + i * 700 + 64] = nd
    nn = g3.rnd(9, 63000)
    tb[1000:1009] = nn
    tb[5000:5009] = nn
    g3.cell(A, bytes(tb), f"f7-trig-{A:#x}")

g3.emit("WAVE-F-BB-DONE")
