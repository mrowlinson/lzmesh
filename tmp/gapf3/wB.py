# wB.py - Wave B black-box (12 cells: B1 skip combs + B2 cap bands).
import g3

g3.setlog("WAVE_B_LOG.md")
E = 0xE05

# B1: head 4xL32 needles @64+i*40; body random 3KB; matches end-to-start gap k
for k in (1, 2, 4, 8, 16, 32):
    body = bytearray(g3.rnd(3072, 5150 + k))
    pos = 256
    for i in range(4):
        nd = g3.rnd(32, 52000 + i)
        body[64 + i * 40:64 + i * 40 + 32] = nd
        body[pos:pos + 32] = nd
        pos += 32 + k
    g3.cell(E, bytes(body), f"b1-k{k}")

# B2: periodic-64 (8B seed repeated... use 64B period) vs random, n=10K/30K/100K
per = g3.rnd(64, 999)
for n in (10240, 30720, 102400):
    g3.cell(E, (per * (n // 64 + 1))[:n], f"b2-per-{n}")
    g3.cell(E, g3.rnd(n, 1000 + n), f"b2-rnd-{n}")

g3.emit("WAVE-B-BB-DONE")
