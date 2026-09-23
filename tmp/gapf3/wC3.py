# wC3.py - Wave C followups-2 (9 black-box cells).
import g3

g3.setlog("WAVE_C_LOG.md")
E = 0xE05

# C1c: 10 fillers + 2 L5 queries @2048/2160: both/only1/only2
def c1c(keep1, keep2, tag):
    body = bytearray(g3.rnd(12288, 5150))
    for i in range(10):
        nd = g3.rnd(64, 53000 + i)
        body[64 + i * 72:64 + i * 72 + 64] = nd
        body[4096 + i * 700:4096 + i * 700 + 64] = nd
    n1 = g3.rnd(5, 796001); n2 = g3.rnd(5, 796002)
    body[900:905] = n1; body[910:915] = n2
    body[2048:2053] = n1 if keep1 else g3.rnd(5, 111)
    body[2160:2165] = n2 if keep2 else g3.rnd(5, 222)
    g3.cell(E, bytes(body), f"c1c-{tag}")

c1c(True, True, "both")
c1c(True, False, "only1")
c1c(False, True, "only2")

# C2c: bisect flip
for n in (16835, 16842):
    full = bytearray(g3.rnd(16926, 6000))
    for i in range(60):
        nd = g3.rnd(64, 61000 + i)
        full[64 + i * 64:64 + (i + 1) * 64] = nd
        p = 4096 + i * 1024
        if p + 64 <= 16926:
            full[p:p + 64] = nd
    g3.cell(E, bytes(full[:n]), f"c2c-n{n}")

# C6c: single L32 + 10 fillers @pos5000, D64 vs D4000
def c6c(headpos, tag):
    body = bytearray(g3.rnd(12288, 5150))
    for i in range(10):
        nd = g3.rnd(64, 53000 + i)
        body[64 + i * 72:64 + i * 72 + 64] = nd
        body[4096 + i * 700:4096 + i * 700 + 64] = nd
    gnd = g3.rnd(32, 54000)
    body[headpos:headpos + 32] = gnd
    body[5000:5032] = gnd
    take = bytes(body)
    kb = bytearray(take)
    kb[5000:5032] = g3.rnd(32, 54111)
    g3.cell(E, take, f"c6c-take-{tag}")
    g3.cell(E, bytes(kb), f"c6c-kill-{tag}")

c6c(4936, "D64")
c6c(1000, "D4000")

g3.emit("WAVE-C3-DONE")
