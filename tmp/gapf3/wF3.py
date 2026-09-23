# wF3.py - hash-vs-position (3 cells).
import g3

g3.setlog("WAVE_F_LOG.md")
E = 0xE05

needles = [g3.rnd(32, 5000 + i) for i in range(8)]
needles[0], needles[5] = needles[5], needles[0]
loc = bytearray(g3.rnd(8 * 1024 + 8192, 777))
for i in range(8):
    loc[64 + i * 40:64 + i * 40 + 32] = needles[i]
    loc[4096 + i * 1024:4096 + i * 1024 + 32] = needles[i]
tk = bytes(loc)
g3.cell(E, tk, "f7c-swaptake")
for i in (0, 5):
    sk = bytearray(tk)
    sk[4096 + i * 1024:4096 + i * 1024 + 32] = g3.rnd(32, 9000 + i)
    g3.cell(E, bytes(sk), f"f7c-swapko{i}")

g3.emit("WAVE-F3-DONE")
