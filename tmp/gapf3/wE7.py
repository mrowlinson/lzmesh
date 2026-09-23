# wE7.py - fresh149 with fillers (2 cells).
import g3

g3.setlog("WAVE_E_LOG.md")
E = 0xE05

body = bytearray(g3.rnd(2112 + 149 * 112 + 8192, 4242))
for i in range(400):
    nd = g3.rnd(5, 794000 + 5 * 1000 + i)
    body[64 + i * 5:64 + (i + 1) * 5] = nd
Q = []
for k, i in enumerate(range(74, 223)):
    nd = g3.rnd(5, 794000 + 5 * 1000 + i)
    p = 2112 + k * 112
    body[p:p + 5] = nd
    Q.append(p)
# 20 fillers after query field (D1024-local pairs, clear of Q)
base = max(Q) + 512
for i in range(20):
    nd = g3.rnd(64, 53100 + i)
    body[base + i * 140:base + i * 140 + 64] = nd
    body[base + i * 140 + 1024:base + i * 140 + 1088] = nd
take = bytes(body)
kb = bytearray(take)
for k, i in enumerate(range(74, 223)):
    kb[Q[k]:Q[k] + 5] = g3.rnd(5, 795000 + 5 * 1000 + i)
g3.cell(E, take, "e4f2b-take")
g3.cell(E, bytes(kb), "e4f2b-kill")

g3.emit("WAVE-E7-DONE")
