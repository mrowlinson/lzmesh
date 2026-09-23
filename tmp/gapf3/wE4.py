# wE4.py - eviction N=40 (4 cells). FIXED: filler head-bank AFTER all queries.
import g3

g3.setlog("WAVE_E_LOG.md")
E = 0xE05

for G in (100000, 1000000):
    H = [64 + i * 3072 for i in range(40)]
    Q = [h + G for h in H]
    QEND = max(Q) + 64
    n = QEND + 8192
    body = bytearray(g3.rnd(n, 4242))
    for i in range(40):
        nd = g3.rnd(64, 54000 + i)
        body[H[i]:H[i] + 64] = nd
        body[Q[i]:Q[i] + 64] = nd
    excl = H + Q
    i = 0
    p = 4096
    nf = 0
    while p + 64 <= n:
        hp = p - 1024
        if hp >= 2048 and all(abs(p - e) >= 128 and abs(hp - e) >= 128 for e in excl):
            nd = g3.rnd(64, 53100 + i)
            body[hp:hp + 64] = nd
            body[p:p + 64] = nd
            nf += 1
        i += 1
        p += 2048
    take = bytes(body)
    kb = bytearray(take)
    for q in Q:
        kb[q:q + 64] = g3.rnd(64, 54111 + q % 100000)
    g3.cell(E, take, f"e4d-take-G{G}-nf{nf}")
    g3.cell(E, bytes(kb), f"e4d-kill-G{G}-nf{nf}")

g3.emit("WAVE-E4-DONE")
