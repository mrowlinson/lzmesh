# wF4.py - absolute-vs-relative (3 cells).
import g3

g3.setlog("WAVE_F_LOG.md")
E = 0xE05

loc = bytearray(g3.rnd(8 * 1024 + 8192 + 512, 777))
for i in range(8):
    nd = g3.rnd(32, 5000 + i)
    loc[64 + i * 40:64 + i * 40 + 32] = nd
    loc[4608 + i * 1024:4608 + i * 1024 + 32] = nd
tk = bytes(loc)
g3.cell(E, tk, "f7d-shifttake")
for i in (4, 5):
    sk = bytearray(tk)
    sk[4608 + i * 1024:4608 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
    g3.cell(E, bytes(sk), f"f7d-shiftko{i}")

g3.emit("WAVE-F4-DONE")
