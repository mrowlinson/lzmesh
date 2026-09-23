# wC4.py - C closeout black-box (2 cells).
import g3

g3.setlog("WAVE_C_LOG.md")
E = 0xE05
body = bytearray(g3.rnd(12288, 5150))
for i in range(10):
    nd = g3.rnd(64, 53000 + i)
    body[64 + i * 72:64 + i * 72 + 64] = nd
    body[4096 + i * 700:4096 + i * 700 + 64] = nd
gnd = g3.rnd(64, 54000)
body[4936:5000] = gnd
q = 5000
body[q:q + 32] = gnd[0:32]
body[q + 32] = gnd[32] ^ 0xFF
body[q + 33:q + 64] = gnd[33:64]
take = bytes(body)
kb = bytearray(take)
kb[q:q + 64] = g3.rnd(64, 54111)
g3.cell(E, take, "c6d-take-gap1")
g3.cell(E, bytes(kb), "c6d-kill-gap1")
g3.emit("WAVE-C4-DONE")
