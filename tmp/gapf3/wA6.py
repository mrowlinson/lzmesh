# wA6.py - dense near-field threshold (4 cells).
import g3

g3.setlog("WAVE_A_LOG.md")
E = 0xE05
for L in (6, 9):
    body = bytearray(g3.rnd(399 * 112 + 8192, 4242))
    nd = g3.rnd(L, 777001)
    body[64:64 + L] = nd
    for i in range(399):
        p = 4096 + i * 112
        body[p:p + L] = nd
    take = bytes(body)
    kb = bytearray(take)
    for i in range(399):
        p = 4096 + i * 112
        kb[p:p + L] = g3.rnd(L, 778000 + i)
    g3.cell(E, take, f"a3q-take-L{L}")
    g3.cell(E, bytes(kb), f"a3q-kill-L{L}")
g3.emit("WAVE-A6-DONE")
