#!/usr/bin/env python3
"""gen.py — own corpora for S5.4.d probing. Writes only into this dir (corp/)."""
import os, random, struct
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corp")
os.makedirs(OUT, exist_ok=True)
def w(name, data: bytes):
    p = os.path.join(OUT, name)
    open(p,'wb').write(data)
    print(f"{name}: {len(data)}")

random.seed(0x5d4)

# 1. degenerates
w("empty.bin", b"")
w("one-A.bin", b"A")
w("run21.bin", b"A"*21)
w("run22.bin", b"A"*22)

# 2. runs
w("run-1K.bin", b"A"*1024)
w("run-64K.bin", b"Z"*65536)
w("run-1M.bin", b"Q"*1000000)

# 3. alphabet-limited random (fresh RNG, own data)
for a,n in [(2,200000),(4,200000),(16,200000),(64,200000),(256,200000)]:
    w(f"alpha{a}-200K.bin", bytes(random.randrange(a) for _ in range(n)))

# 4. periods
for per,n in [(3,200000),(4,200000),(8,200000),(16,200000),(64,200000),(257,200000)]:
    pat = bytes((i*37+11)&0xFF for i in range(per))
    w(f"period{per}-200K.bin", (pat*((n//per)+1))[:n])

# 5. text-ish: word salad from own word list
words = ["the","quick","brown","fox","mesh","block","token","distance","huffman","encoder","decoder","scratch","buffer","apple","stream","match","literal","length","window","budget","split","raw","lane","bit","byte","offset","footer","header"]
txt = []
while sum(len(x)+1 for x in txt) < 500000:
    txt.append(random.choice(words))
w("text-500K.bin", (" ".join(txt)).encode()[:500000])

# 6. structured json-ish
rows=[]
for i in range(20000):
    rows.append('{"id":%d,"name":"user%d","token":%d,"dist":%d}' % (i, i%997, (i*31)%256, (i*17)%4096))
w("json-~700K.bin", ("\n".join(rows)).encode())

# 7. code-ish
lines=[]
for i in range(15000):
    lines.append("func block%d(x int, y []byte) error { if x==%d { return encode(y, %d) } }" % (i%500, i, i%64))
w("code-~1M.bin", ("\n".join(lines)).encode())

# 8. large mixed to force many blocks
w("large-alpha16-4M.bin", bytes(random.randrange(16) for _ in range(4000000)))
w("large-text-2M.bin", ((" ".join(txt)*8).encode())[:2000000])

# 9. match-dense: repeated 12-byte chunks with mutations (many tokens, many distances)
base = [bytes(random.randrange(256) for _ in range(12)) for _ in range(4000)]
buf = bytearray()
for i in range(30000):
    c = base[random.randrange(len(base))]
    if random.random()<0.1:
        c = bytes((b^0x55)&0xFF for b in c)
    buf += c
w("matchdense-360K.bin", bytes(buf))

# 10. distance-variety: copies from sliding positions (deterministic pattern)
buf2 = bytearray(bytes(random.randrange(256) for _ in range(65536)))
for k in range(40):
    off = (k*7919) % (len(buf2)-8192)
    buf2 += buf2[off:off+8192]
w("distvar-~400K.bin", bytes(buf2))

# 11. incompressible
w("random-200K.bin", bytes(random.randrange(256) for _ in range(200000)))
w("random-1M.bin", bytes(random.randrange(256) for _ in range(1000000)))

# 12. alternating compressible/incompressible segments (mixed blocks)
seg = b""
for i in range(20):
    seg += b"AB"*8000  # compressible
    seg += bytes(random.randrange(256) for _ in range(8000))  # incompressible
w("mixed-320K.bin", seg)

# 13. long-length escapes: long literal runs between sparse matches
buf3 = bytearray()
for i in range(500):
    buf3 += bytes([(i*13)&0xFF])*900  # long runs -> length escapes
    buf3 += b"MAGICMARKER"+struct.pack("<I", i)
w("longrun-~460K.bin", bytes(buf3))

print("done", OUT)
