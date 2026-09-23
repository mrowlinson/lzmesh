#!/usr/bin/env python3
"""gen_anchor.py — own deterministic input families (no sibling reads; all content embedded here).
Usage: gen_anchor.py <outdir>
Writes anchor candidates + family sweeps. Seeds fixed, noted per file.
Families:
- alphaN_64K: N-symbol alphabet, bytes random.randrange(N), seed=1000+N. N in 2,4,8,16,32,64,128,256.
- textwords64K/256K: own 224-word list, random choice seed=2001/2002, space-joined, truncated to size.
- code64K/256K: own code-line templates, seed=3001/3002.
- sparse256K/1M: rand base seed=4001 + planted repeats (every 8K copy 128B from pos-4K...): sparse matches.
- mix_1M: 4K chunks cycling text(pangram)/zeros/rand(seed5100+i)/period64, 256 chunks.
- zeros64K, rand4K(seed1), text64K (pangram repeat).
- periodP_256K for P in 1,2,4,8,16,64,256 (byte i = i%P mapped via seed-fixed table).
- crowdK_256K for K in 1,2,4,8,16,64,256,1024,4096 (K distinct 8B words round-robin, seed 6000+K).
All sizes exact bytes.
"""
import random, sys, os

WORDS = """time people way day man thing woman life child world school state family student group country problem hand part place over such again few case most week company where system each right program hear question during work play government run small number off always move like night live point believe hold today bring happen without before large all million must under water side feet car end Ambas world house picture try again animal point mother earth learn plant cover song measure state product morning week letter late above ever such make thing see him two look more day could come made may part over sound water been call oil sit now find long down day did get come made may part""".split()
# pad to 224 with compounds (deterministic, embedded)
while len(WORDS) < 224:
    WORDS.append(WORDS[len(WORDS) % 97] + str(len(WORDS)))
WORDS = WORDS[:224]

CODE_TOKS = ["if","else","for","while","return","int","char","void","static","const","struct","size_t","uint8_t","len","pos","buf","out","count","flags","token","match","dist","table","block","offset","error","null","true","false","break","continue","switch","case","default","sizeof","memcpy","encode","decode","huffman","literal","distance"]
CODE_TMPL = [
    "if ({a} {op} {b}) {{ {c} = {d}; }}",
    "for ({i} = 0; {i} < {n}; {i}++) {{ {buf}[{i}] = ({t})({a} + {b}); }}",
    "{t} {fn}({t} {a}, {t} {b}) {{ return {a} {op} {b} ? {c} : {d}; }}",
    "while ({a} != {b}) {{ {c} += table[{a} & 0xff]; {a}++; }}",
    "static const {t} {name}[{n}] = {{{vals}}};",
    "{c} = ({a} >> {s}) & 0x{mask:x}; if ({c}) {{ {d} = recent[{c} & 3]; }}",
    "/* {cmt} */ {t} {a} = {b};",
    "#define {M} ({v})",
]

PANGRAM = b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! "

def w_alpha(path, n, N, seed):
    r = random.Random(seed)
    open(path, "wb").write(bytes(r.randrange(N) for _ in range(n)))

def w_textwords(path, n, seed):
    r = random.Random(seed)
    out = bytearray()
    while len(out) < n:
        w = WORDS[r.randrange(len(WORDS))]
        out += w.encode() + b" "
    open(path, "wb").write(bytes(out[:n]))

def w_code(path, n, seed):
    r = random.Random(seed)
    out = []
    while sum(len(x) + 1 for x in out) < n:
        t = r.choice(CODE_TMPL)
        s = t.format(a=r.choice(CODE_TOKS), b=r.choice(CODE_TOKS), c=r.choice(CODE_TOKS),
                     d=r.choice(CODE_TOKS), i=r.choice(["i","j","k","p","q"]),
                     n=r.randrange(4, 256), buf=r.choice(["buf","out","lit","tok","tmp"]),
                     t=r.choice(["int","uint32_t","size_t","uint8_t"]), op=r.choice(["==","!=","<",">","+","-"]),
                     fn="f%d" % r.randrange(99), name="k%d" % r.randrange(99),
                     vals=",".join(str(r.randrange(256)) for _ in range(r.randrange(2, 8))),
                     s=r.randrange(1, 8), mask=r.choice([7, 15, 31, 255]),
                     cmt=r.choice(["parse token", "emit match", "check budget", "update recent", "refill lane"]),
                     M="M_" + r.choice(CODE_TOKS).upper(), v=r.randrange(256))
        out.append(s)
    data = ("\n".join(out) + "\n").encode()
    if len(data) < n:
        data += b"// pad\n" * ((n - len(data)) // 7 + 1)
    open(path, "wb").write(data[:n])

def w_sparse(path, n, seed):
    r = random.Random(seed)
    b = bytearray(r.randrange(256) for _ in range(n))
    # plant sparse repeats: every 8192, copy 128B from 4096 back (if room)
    for base in range(8192, n - 128, 8192):
        src = base - 4096
        b[base:base + 128] = b[src:src + 128]
    open(path, "wb").write(bytes(b))

def w_mix(path, nchunks=256, seed=5100):
    out = bytearray()
    per = [0, 1, 2, 3]  # text, zeros, rand, period64
    pt = bytes((i * 7 + 3) & 0xFF for i in range(64))
    for i in range(nchunks):
        k = per[i % 4]
        if k == 0:
            while len(out) % 4096 != 0 or len(out) // 4096 != i:
                # fill chunk i with pangram repeat
                need = 4096 - (len(out) - i * 4096)
                rep = (PANGRAM * (need // len(PANGRAM) + 1))[:need]
                out += rep
                break
        elif k == 1:
            out += bytes(4096)
        elif k == 2:
            rr = random.Random(seed + i)
            out += bytes(rr.randrange(256) for _ in range(4096))
        else:
            out += (pt * (4096 // 64))
    open(path, "wb").write(bytes(out))

def w_period(path, n, P, seed=7000):
    r = random.Random(seed + P)
    tab = bytes(r.randrange(256) for _ in range(max(P, 1)))
    open(path, "wb").write(bytes(tab[i % P] for i in range(n)))

def w_crowd(path, n, K, seed=6000):
    r = random.Random(seed + K)
    words = [bytes(r.randrange(256) for _ in range(8)) for _ in range(K)]
    out = bytearray()
    i = 0
    while len(out) < n:
        w = words[i % K]
        out += w
        i += 1
    open(path, "wb").write(bytes(out[:n]))

def main():
    d = sys.argv[1]
    os.makedirs(d, exist_ok=True)
    S = 65536
    for N in (2, 4, 8, 16, 32, 64, 128, 256):
        w_alpha(f"{d}/alpha{N}_64K.bin", S, N, 1000 + N)
    w_textwords(f"{d}/textwords64K.bin", S, 2001)
    w_textwords(f"{d}/textwords256K.bin", 262144, 2002)
    w_code(f"{d}/code64K.bin", S, 3001)
    w_code(f"{d}/code256K.bin", 262144, 3002)
    w_sparse(f"{d}/sparse256K.bin", 262144, 4001)
    w_sparse(f"{d}/sparse1M.bin", 1048576, 4002)
    w_mix(f"{d}/mix_1M.bin")
    open(f"{d}/zeros64K.bin", "wb").write(bytes(S))
    rr = random.Random(1)
    open(f"{d}/rand4K.bin", "wb").write(bytes(rr.randrange(256) for _ in range(4096)))
    open(f"{d}/text64K.bin", "wb").write((PANGRAM * (S // len(PANGRAM) + 1))[:S])
    for P in (1, 2, 4, 8, 16, 64, 256):
        w_period(f"{d}/periodP{P}_256K.bin", 262144, P)
    for K in (1, 2, 4, 8, 16, 64, 256, 1024, 4096):
        w_crowd(f"{d}/crowdK{K}_256K.bin", 262144, K)
    print("wrote anchors to", d)

if __name__ == "__main__":
    main()
