#!/usr/bin/env python3
"""gen2.py — targeted cap probes. Own synthetic data, writes corp2/ in this dir."""
import os, random, struct
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corp2")
os.makedirs(OUT, exist_ok=True)
def w(name, data: bytes):
    p = os.path.join(OUT, name)
    open(p, 'wb').write(data)
    print(f"{name}: {len(data)}")
random.seed(0x11cc)

C300 = bytes(random.randrange(256) for _ in range(300))
C40 = bytes(random.randrange(256) for _ in range(40))

# A. length-cap probes: many 5-byte length encodings per token (300B matches)
b = bytearray()
for i in range(6000):
    b += struct.pack('<I', i)  # unique 4B separator -> 4-lit run + escape
    b += C300                  # 300B match -> 5 length bytes
w("lencap-300x6k.bin", bytes(b))   # ~1.82MB

b = bytearray()
for i in range(8000):
    b += bytes([(i * 7 + 3) & 0xFF])  # 1B separator
    b += C300
w("lencap-300x8k-1B.bin", bytes(b))  # ~2.4MB

# A3. double-escape probe: 10-lit runs + 40B matches (2 len bytes/token, low lit cost... lit=10/token)
D10 = [bytes(random.randrange(256) for _ in range(10)) for _ in range(256)]
b = bytearray()
for i in range(12000):
    b += D10[i % 256]
    b += C40
w("lencap-40x12k.bin", bytes(b))  # 600KB

# B. bigger code-like for more tok-cap hits
lines = []
for i in range(40000):
    lines.append("func block%d(x int, y []byte) error { if x==%d { return encode(y, %d) } }" % (i % 500, i, i % 64))
w("codebig-~3M.bin", ("\n".join(lines)).encode())

rows = []
for i in range(60000):
    rows.append('{"id":%d,"name":"user%d","token":%d,"dist":%d}' % (i, i % 997, (i * 31) % 256, (i * 17) % 4096))
w("jsonbig-~3M.bin", ("\n".join(rows)).encode())

# C. overshoot attempt: mostly-incompressible with periodic big-match anchors
# (forces large literal runs punctuated by huge matches near budget end)
big = bytes(random.randrange(256) for _ in range(5000))
b = bytearray()
for i in range(300):
    b += bytes(random.randrange(256) for _ in range(1500))
    b += big  # 5KB match each ~6.5KB
w("anchor-~2M.bin", bytes(b))

# D. rep-heavy: single distance reused, zero literals (tok~len ratio test)
rep = bytes(random.randrange(256) for _ in range(64))
b = bytearray(rep)
for i in range(20000):
    b += rep  # pure 64B-period -> giant matches, few tokens
w("rep64-~1M.bin", bytes(b))
print("done", OUT)
