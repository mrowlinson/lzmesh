# wF2.py - lottery-mechanism closer (4 cells).
import g3

g3.setlog("WAVE_F_LOG.md")
E = 0xE05

loc = bytearray(g3.rnd(8 * 1024 + 8192, 9999))
for i in range(8):
    nd = g3.rnd(32, 5000 + i)
    loc[64 + i * 40:64 + i * 40 + 32] = nd
    loc[4096 + i * 1024:4096 + i * 1024 + 32] = nd
tk = bytes(loc)
kk = bytearray(tk)
for i in range(8):
    kk[4096 + i * 1024:4096 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
g3.cell(E, tk, "f7b-take8r")
g3.cell(E, bytes(kk), "f7b-kill8r")
for i in (5, 6):
    sk = bytearray(tk)
    sk[4096 + i * 1024:4096 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
    g3.cell(E, bytes(sk), f"f7b-ko{i}r")

g3.emit("WAVE-F2-DONE")
