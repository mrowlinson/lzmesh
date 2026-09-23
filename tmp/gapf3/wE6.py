# wE6.py - L5-shutoff probes (4 cells).
import g3

g3.setlog("WAVE_E_LOG.md")
E = 0xE05

# E4f: 140 L5 queries @2048 (block1-sized input)
body = bytearray(g3.rnd(140 * 112 + 4096, 4242))
for i in range(140):
    nd = g3.rnd(5, 796000 + i)
    body[64 + i * 5:64 + (i + 1) * 5] = nd
    p = 2048 + i * 112
    body[p:p + 5] = nd
take = bytes(body)
kb = bytearray(take)
for i in range(140):
    kb[2048 + i * 112:2048 + i * 112 + 5] = g3.rnd(5, 797000 + i)
g3.cell(E, take, "e4f-take140")
g3.cell(E, bytes(kb), "e4f-kill140")

# E4f2: A9-L5's block-2 queries (i=74..222) FRESH: same needles, head-bank
# @64, queries @2112+i*112 (fresh parse state, same bytes-at-queries).
body = bytearray(g3.rnd(2112 + 149 * 112 + 1024, 4242))
for i in range(400):
    nd = g3.rnd(5, 794000 + 5 * 1000 + i)
    body[64 + i * 5:64 + (i + 1) * 5] = nd
for k, i in enumerate(range(74, 223)):
    nd = g3.rnd(5, 794000 + 5 * 1000 + i)
    p = 2112 + k * 112
    body[p:p + 5] = nd
take = bytes(body)
kb = bytearray(take)
for k, i in enumerate(range(74, 223)):
    kb[2112 + k * 112:2112 + k * 112 + 5] = g3.rnd(5, 795000 + 5 * 1000 + i)
g3.cell(E, take, "e4f2-fresh149")
g3.cell(E, bytes(kb), "e4f2-fresh149kill")

g3.emit("WAVE-E6-DONE")
