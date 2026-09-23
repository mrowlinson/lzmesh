# wE8.py - fresh149 distributed fillers (2 cells).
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
p = 4096
fi = 0
n = len(body)
while p + 64 <= n:
    hp = p - 1024
    if hp >= 2300 and all(abs(p - e) >= 128 and abs(hp - e) >= 128 for e in Q):
        nd = g3.rnd(64, 53100 + fi)
        body[hp:hp + 64] = nd
        body[p:p + 64] = nd
        fi += 1
    p += 2048
take = bytes(body)
kb = bytearray(take)
for k, i in enumerate(range(74, 223)):
    kb[Q[k]:Q[k] + 5] = g3.rnd(5, 795000 + 5 * 1000 + i)
g3.cell(E, take, f"e4f2c-take-nf{fi}")
g3.cell(E, bytes(kb), f"e4f2c-kill-nf{fi}")
g3.emit("WAVE-E8-DONE")
