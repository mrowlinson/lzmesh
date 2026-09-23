# wA9.py - gate-shape probe (4 cells).
import g3

g3.setlog("WAVE_A_LOG.md")
E = 0xE05
for L in (3, 5):
    body = bytearray(g3.rnd(399 * 112 + 12288, 4242))
    for i in range(400):
        nd = g3.rnd(L, 794000 + L * 1000 + i)
        body[64 + i * L:64 + (i + 1) * L] = nd
        if i > 0:
            p = 8192 + (i - 1) * 112
            body[p:p + L] = nd
    take = bytes(body)
    kb = bytearray(take)
    for i in range(399):
        p = 8192 + i * 112
        kb[p:p + L] = g3.rnd(L, 795000 + L * 1000 + i)
    g3.cell(E, take, f"a3t-take-L{L}")
    g3.cell(E, bytes(kb), f"a3t-kill-L{L}")
g3.emit("WAVE-A9-DONE")
