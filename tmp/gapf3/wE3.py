# wE3.py - eviction-clean (4 cells).
import g3

g3.setlog("WAVE_E_LOG.md")
E = 0xE05

for G in (100000, 1000000):
    Q = 64 + G
    n = Q + 8192
    body = bytearray(g3.rnd(n, 4242))
    gnd = g3.rnd(64, 54000)
    body[64:128] = gnd
    body[Q:Q + 64] = gnd
    i = 0
    p = 4096
    while p + 64 <= n:
        nd = g3.rnd(64, 53100 + i)
        body[128 + i * 64:128 + (i + 1) * 64] = nd
        body[p:p + 64] = nd
        i += 1
        p += 2048
    take = bytes(body)
    kb = bytearray(take)
    kb[Q:Q + 64] = g3.rnd(64, 54111)
    g3.cell(E, take, f"e4c-take-G{G}-nf{i}")
    g3.cell(E, bytes(kb), f"e4c-kill-G{G}-nf{i}")

g3.emit("WAVE-E3-DONE")
