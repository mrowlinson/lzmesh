# wD3.py - D closeout (3 cells).
import g3

g3.setlog("WAVE_D_LOG.md")
E = 0xE05

# D3c: L3 odd-shifted dense far-field
body = bytearray(g3.rnd(399 * 112 + 12288, 4242))
for i in range(400):
    nd = g3.rnd(3, 794000 + 3 * 1000 + i)
    body[64 + i * 3:64 + (i + 1) * 3] = nd
    if i > 0:
        p = 8193 + (i - 1) * 112
        body[p:p + 3] = nd
take = bytes(body)
kb = bytearray(take)
for i in range(399):
    p = 8193 + i * 112
    kb[p:p + 3] = g3.rnd(3, 795000 + 3 * 1000 + i)
g3.cell(E, take, "d3c-take-L3odd")
g3.cell(E, bytes(kb), "d3c-kill-L3odd")

# D5c: k=11
body = bytearray(g3.rnd(12288, 5150))
hp = 256
for i in range(11):
    L = 64 + i
    nd = g3.rnd(L, 57000 + i)
    body[hp:hp + L] = nd
    hp += L
    p = 5000 + i * 256
    body[p:p + L] = nd
g3.cell(E, bytes(body), "d5c-k11")

g3.emit("WAVE-D3-DONE")
