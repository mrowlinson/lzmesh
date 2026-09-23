# wE2.py - E followups bb (3 cells).
import g3

g3.setlog("WAVE_E_LOG.md")
E = 0xE05

# E1b: E00 state on qrun
g3.cell(0xE00, g3.rnd(256, 99) + b"Q" * 3840, "e1b-state-E00-qrun")

# E4b: query + 24 varied-D fillers clustered after noise gap G.
# Readout: cluster-block d=25 (take) / d=24 (miss).
for G in (100000, 1000000):
    Q = 64 + G
    n = Q + 7450
    body = bytearray(g3.rnd(n, 4242))
    gnd = g3.rnd(32, 54000)
    body[64:96] = gnd
    body[Q:Q + 32] = gnd
    for i in range(24):
        nd = g3.rnd(64, 53000 + i)
        hp = Q + 1024 + i * 64
        body[hp:hp + 64] = nd
        qp = Q + 4096 + i * 140
        body[qp:qp + 64] = nd
    g3.cell(E, bytes(body), f"e4b-G{G}")

g3.emit("WAVE-E2-DONE")
