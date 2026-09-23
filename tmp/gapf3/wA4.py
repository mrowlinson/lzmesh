# wA4.py - isolated threshold on skewed carrier (6 cells).
import g3, random

g3.setlog("WAVE_A_LOG.md")
E = 0xE05
r = random.Random(777)
def skew(n):
    return bytes((b"Q"[0] if r.random() < 0.5 else b"ACGT"[r.randrange(4)]) for _ in range(n))
H = bytearray(skew(256)); H[8:24] = b"\xff" * 16; H = bytes(H)
B0 = skew(4000)
for L in (4, 6, 8, 9, 12, 16):
    body = bytearray(B0)
    body[2000:2000 + L] = b"\xff" * L
    g3.cell(E, H + bytes(body), f"a3o-L{L}")
g3.emit("WAVE-A4-DONE")
