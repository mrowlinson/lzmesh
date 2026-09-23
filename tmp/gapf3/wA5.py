# wA5.py - threshold via take-rate (8 cells).
import g3

g3.setlog("WAVE_A_LOG.md")
E = 0xE05
for L in (6, 8, 9, 12):
    body = bytearray(g3.rnd(40960 + 4096, 31337))
    for i in range(40):
        nd = g3.rnd(L, 65000 + L * 100 + i)
        body[64 + i * 48:64 + i * 48 + L] = nd
        body[4096 + i * 1024:4096 + i * 1024 + L] = nd
    take = bytes(body)
    kb = bytearray(take)
    for i in range(40):
        kb[4096 + i * 1024:4096 + i * 1024 + L] = g3.rnd(L, 75000 + L * 100 + i)
    g3.cell(E, take, f"a3p-take-L{L}")
    g3.cell(E, bytes(kb), f"a3p-kill-L{L}")
g3.emit("WAVE-A5-DONE")
