# wC2.py - Wave C followups (12 cells).
import g3

g3.setlog("WAVE_C_LOG.md")
E = 0xE05

# C1b: L5 99q spacing sweep + shift+1 (take-inputs only, d-count primary)
for s in (112, 224, 448):
    body = bytearray(g3.rnd(99 * s + 4096, 4242))
    for i in range(100):
        nd = g3.rnd(5, 796000 + i)
        body[64 + i * 5:64 + (i + 1) * 5] = nd
        if i > 0:
            p = 2048 + (i - 1) * s
            body[p:p + 5] = nd
    g3.cell(E, bytes(body), f"c1b-s{s}")
body = bytearray(g3.rnd(99 * 112 + 4096, 4242))
for i in range(100):
    nd = g3.rnd(5, 796000 + i)
    body[64 + i * 5:64 + (i + 1) * 5] = nd
    if i > 0:
        p = 2049 + (i - 1) * 112
        body[p:p + 5] = nd
g3.cell(E, bytes(body), "c1b-shift1")

# C2b: bisect flip
for n in (16850, 16875, 16900, 16915):
    full = bytearray(g3.rnd(16926, 6000))
    for i in range(60):
        nd = g3.rnd(64, 61000 + i)
        full[64 + i * 64:64 + (i + 1) * 64] = nd
        p = 4096 + i * 1024
        if p + 64 <= 16926:
            full[p:p + 64] = nd
    g3.cell(E, bytes(full[:n]), f"c2b-n{n}")

# C6b: L32 single + 10 fillers, D64-nonabut vs D112
def c6b(headpos, qpos, tag):
    body = bytearray(g3.rnd(12288, 5150))
    for i in range(10):
        nd = g3.rnd(64, 53000 + i)
        body[64 + i * 72:64 + i * 72 + 64] = nd
        body[4096 + i * 700:4096 + i * 700 + 64] = nd
    gnd = g3.rnd(32, 54000)
    body[headpos:headpos + 32] = gnd
    body[qpos:qpos + 32] = gnd
    take = bytes(body)
    kb = bytearray(take)
    kb[qpos:qpos + 32] = g3.rnd(32, 54111)
    g3.cell(E, take, f"c6b-take-{tag}")
    g3.cell(E, bytes(kb), f"c6b-kill-{tag}")

c6b(1024, 1088, "D64")
c6b(1024, 1136, "D112")

g3.emit("WAVE-C2-DONE")
