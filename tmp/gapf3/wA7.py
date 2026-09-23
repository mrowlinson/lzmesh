# wA7.py - dense far-field threshold (4 cells). FIXED layout: head copies
# contiguous @64 (400xL), queries @8192+j*112, D 8K..49K, no overlap.
import g3

g3.setlog("WAVE_A_LOG.md")
E = 0xE05
for L in (6, 9):
    body = bytearray(g3.rnd(399 * 112 + 12288, 4242))
    for i in range(400):
        nd = g3.rnd(L, 790000 + L * 1000 + i)
        body[64 + i * L:64 + (i + 1) * L] = nd
        if i > 0:
            p = 8192 + (i - 1) * 112
            body[p:p + L] = nd
    take = bytes(body)
    kb = bytearray(take)
    for i in range(399):
        p = 8192 + i * 112
        kb[p:p + L] = g3.rnd(L, 791000 + L * 1000 + i)
    g3.cell(E, take, f"a3r-take-L{L}")
    g3.cell(E, bytes(kb), f"a3r-kill-L{L}")
g3.emit("WAVE-A7-DONE")
