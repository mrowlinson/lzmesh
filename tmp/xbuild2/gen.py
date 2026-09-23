#!/usr/bin/env python3
"""Own deterministic input generator for xbuild2. No sibling reads. Seeds fixed below."""
import random, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs")
os.makedirs(OUT, exist_ok=True)

def w(name, data: bytes):
    p = os.path.join(OUT, name)
    open(p, "wb").write(data)
    print(f"{name} {len(data)}")

PANGRAM = b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! "

# census spot 1: 100B text (XBUILD c_text100 definition, allowed doc)
t = (b"Pack my box with five dozen liquor jugs! " * 3)[:100]
w("text100.bin", t)

# mixed family: 4K chunks cycling text/zeros/rand/period (own recipe)
def mixed(nbytes, seed=0x20160916):
    out = bytearray()
    ci = 0
    while len(out) < nbytes:
        kind = ci % 4
        need = min(4096, nbytes - len(out))
        if kind == 0:
            blk = (PANGRAM * ((need // len(PANGRAM)) + 1))[:need]
        elif kind == 1:
            blk = bytes(need)
        elif kind == 2:
            rng = random.Random(seed + ci)
            blk = bytes(rng.randrange(256) for _ in range(need))
        else:
            blk = bytes((i & 0xFF) for i in range(need))
        out += blk
        ci += 1
    return bytes(out)

for n, nm in [(1024, "mixed1K"), (8192, "mixed8K"), (16384, "mixed16K"),
              (65536, "mixed64K"), (262144, "mixed256K"), (1048576, "mixed1M"),
              (8388608, "mixed8M")]:
    w(f"{nm}.bin", mixed(n))

WORDS = ("the quick brown fox jumps over lazy dog pack box five dozen liquor jugs "
         "apple banana cherry date elder fig grape honey iron joker kite lemon mango "
         "north ocean pear quince river stone tree umber violet water xray yellow zebra "
         "encode decode block token match literal distance scratch buffer stream header "
         "footer lane huffman lz77 lazy parser window hash table level selector build").split()

def textwords(nbytes, seed):
    rng = random.Random(seed)
    out = bytearray()
    while len(out) < nbytes:
        out += WORDS[rng.randrange(len(WORDS))].encode() + b" "
    return bytes(out[:nbytes])

w("textwords64K.bin", textwords(65536, 101))
w("textwords256K.bin", textwords(262144, 102))

CTOK = ["int ", "char ", "void ", "size_t ", "if(", "){ ", "} ", "for(", "; ", "= ",
        "return ", "memcpy(", "malloc(", "struct ", "const ", "static ", "while(",
        "else ", "break; ", "+\n", "{\n", "}\n", "0x", "buf", "len", "pos", "tmp"]

def code(nbytes, seed):
    rng = random.Random(seed)
    out = bytearray()
    while len(out) < nbytes:
        t = rng.choice(CTOK)
        if rng.random() < 0.3:
            t += f"id{rng.randrange(10000):04d}"
        if rng.random() < 0.2:
            t += str(rng.randrange(1000))
        out += t.encode()
    return bytes(out[:nbytes])

w("code64K.bin", code(65536, 201))
w("code256K.bin", code(262144, 202))

def sparse(nbytes, seed):
    rng = random.Random(seed)
    b = bytearray(nbytes)
    off = 0
    while off < nbytes:
        if rng.random() < 0.5:
            ln = min(16, nbytes - off)
            for i in range(ln):
                b[off + i] = rng.randrange(1, 256)
        off += 1024
    return bytes(b)

w("sparse256K.bin", sparse(262144, 301))
w("sparse1M.bin", sparse(1048576, 302))

def alpha(nbytes, nalpha, seed):
    rng = random.Random(seed)
    base = 0x41
    return bytes(base + rng.randrange(nalpha) for _ in range(nbytes))

for n in (2, 4, 8, 16, 32):
    w(f"alpha{n}_64K.bin", alpha(65536, n, 400 + n))

# smoke: A*100 (XBUILD smoke anchor)
w("A100.bin", b"A" * 100)
print("done")
