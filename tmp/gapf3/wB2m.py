# wB2m.py - cap bands on dense carrier (3 cells). FIXED: 60 head needles
# contiguous @64..3904; queries @4096+i*1024 while fitting; prefixes identical.
import g3

g3.setlog("WAVE_B_LOG.md")
E = 0xE05
for n in (30720, 61440, 122880):
    body = bytearray(g3.rnd(n, 6000))
    for i in range(60):
        nd = g3.rnd(64, 61000 + i)
        body[64 + i * 64:64 + (i + 1) * 64] = nd
        p = 4096 + i * 1024
        if p + 64 <= n:
            body[p:p + 64] = nd
    g3.cell(E, bytes(body), f"b2m-{n}")
g3.emit("WAVE-B2M-DONE")
