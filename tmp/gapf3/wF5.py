# wF5.py - rhythm-vs-zone (2 cells).
import g3

g3.setlog("WAVE_F_LOG.md")
E = 0xE05

loc = bytearray(g3.rnd(8 * 1024 + 8192 + 512, 777))
for i in range(8):
    nd = g3.rnd(32, 5000 + i)
    loc[64 + i * 40:64 + i * 40 + 32] = nd
    loc[4608 + i * 1024:4608 + i * 1024 + 32] = nd
tk = bytes(loc)
for i in (6, 7):
    sk = bytearray(tk)
    sk[4608 + i * 1024:4608 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
    g3.cell(E, bytes(sk), f"f7e-shiftko{i}")

g3.emit("WAVE-F5-DONE")
