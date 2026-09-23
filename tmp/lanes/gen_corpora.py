#!/usr/bin/env python3
"""Generate corpora to force HUFFMAN-mode substreams. All outputs in cwd."""
import random, os

random.seed(0xC10A4)

def w(name, data):
    open(name,'wb').write(data)
    print(f"{name}: {len(data)} bytes")

# 1. english-like text, 200KB
words = ("the quick brown fox jumps over the lazy dog and then runs back through the forest "
         "while the river flows beneath the old wooden bridge near the village square where children play ").split()
txt = (" ".join(random.choice(words) for _ in range(40000))).encode()
w("c_english200k.bin", txt)

# 2. english repeated to 1MB (multi-block?)
txt1m = (txt * 6)[:1000000]
w("c_english1m.bin", txt1m)

# 3. skewed: 60% 'e', rest uniform a-z, 200KB
sk = bytes(random.choices(b"eeeeeeeeeeeeaaaaaaaaaabbbbccdddd", k=200000))
# simpler: 60% e
sk2 = bytearray()
for _ in range(200000):
    r=random.random()
    if r<0.6: sk2.append(ord('e'))
    else: sk2.append(random.randint(97,122))
w("c_skew200k.bin", bytes(sk2))

# 4. alphabet sweeps with repetition structure (words over small alphabet), 100KB each
for a in (2,4,8,16,32,64,128,256):
    # structured: random runs of 3-20 of same symbol? no, need varied but compressible:
    # use markov: repeat previous with p=0.7 else random symbol -> compressible, varied
    alpha = bytes(range(256))[:a] if a<=256 else bytes(range(256))
    # for a<256 use byte values 0..a-1 shifted to printable to avoid zeros? keep raw 0..a-1 plus offset
    out = bytearray()
    cur = random.randrange(a)
    for _ in range(100000):
        if random.random()<0.7:
            out.append(alpha[cur])
        else:
            cur = random.randrange(a)
            out.append(alpha[cur])
    w(f"c_alpha{a:03d}_100k.bin", bytes(out))

# 5. periodic patterns
for p in (3,4,8,16,64):
    pat = bytes((i*37+11)%256 for i in range(p))
    w(f"c_period{p:02d}_100k.bin", (pat* (100000//p+1))[:100000])

# 6. json-like, 200KB
import string
keys=["name","id","value","type","count","enabled","path","data"]
rows=[]
for i in range(6000):
    rows.append('{"name":"item%d","id":%d,"value":"%s","type":"%s","count":%d,"enabled":%s}' % (
        i%500, i, ''.join(random.choices(string.ascii_lowercase,k=12)),
        random.choice(["a","b","c","dd","eee"]), random.randint(0,9999),
        random.choice(["true","false"])))
w("c_json200k.bin", ("\n".join(rows)).encode())

# 7. code-like: python source repeated with variation, 200KB
snippet="""def process_record(rec, opts=None):
    if rec is None: return None
    total = sum(x.value for x in rec.items if x.enabled)
    for i, item in enumerate(rec.items):
        item.score = (total + i*3.7) / (1.0 + item.weight)
    return sorted(rec.items, key=lambda z: z.score, reverse=True)
"""
w("c_code200k.bin", (snippet*1200).encode()[:200000])

# 8. binary skewed: 4 symbols with p=(0.5,0.25,0.125,0.125), 100KB
syms=[0x00,0xFF,0x42,0x7A]; probs=[0.5,0.25,0.125,0.125]
out=bytearray(random.choices(syms,probs,k=100000))
w("c_bin4_100k.bin", bytes(out))

# 9. lorem ipsum 500KB
lorem=("Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. "*8000).encode()
w("c_lorem500k.bin", lorem[:500000])

# 10. uniform-ish text over 16 symbols (expect ~4-bit codes), 100KB
alpha16=b"abcdefghijklmnop"
w("c_uni16_100k.bin", bytes(random.choice(alpha16) for _ in range(100000)))

# 11. AB alternating 100KB
w("c_ab100k.bin", b"AB"*50000)

# 12. random bytes 100KB (expect RAW fallback / incompressible)
w("c_rand100k.bin", bytes(random.getrandbits(8) for _ in range(100000)))
