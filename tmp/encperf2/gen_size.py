#!/usr/bin/env python3
"""gen_size.py — size-sweep masters: 1M per family, prefixes give 10 sizes.
Usage: gen_size.py
Writes inputs/sz_<fam>_1M.bin masters + inputs/sz_<fam>_<k>.bin prefixes.
fams: a8 (alpha8 seed 1008), tw (textwords seed 2003), a256 (alpha256 seed 1256),
      mix (mix 256 chunks seed 5100, same as anchor), a64 (alpha64 seed 1064), code (seed 3003).
sizes: 1K 2K 4K 8K 16K 32K 64K 128K 256K 1M (bytes exact).
Prefixes of same master = same distribution across sizes.
"""
import random, os

HERE = os.path.dirname(os.path.abspath(__file__))
IN = f"{HERE}/inputs"
M = 1048576
SIZES = [1024, 2048, 4096, 8192, 16384, 32768, 65536, 131072, 262144, 1048576]
TAGS = ["1K", "2K", "4K", "8K", "16K", "32K", "64K", "128K", "256K", "1M"]

WORDS = """time people way day man thing woman life child world school state family student group country problem hand part place over such again few case most week company where system each right program hear question during work play government run small number off always move like night live point believe hold today bring happen without before large all million must under water side feet car end Ambas world house picture try again animal point mother earth learn plant cover song measure state product morning week letter late above ever such make thing see him two look more day could come made may part over sound water been call oil sit now find long down day did get come made may part""".split()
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

def m_alpha(N, seed):
    r = random.Random(seed)
    return bytes(r.randrange(N) for _ in range(M))

def m_textwords(seed):
    r = random.Random(seed)
    out = bytearray()
    while len(out) < M:
        out += WORDS[r.randrange(len(WORDS))].encode() + b" "
    return bytes(out[:M])

def m_code(seed):
    r = random.Random(seed)
    out = []
    n = 0
    while n < M:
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
        out.append(s); n += len(s) + 1
    data = ("\n".join(out) + "\n").encode()
    return (data + b"// pad\n" * (M // 7 + 1))[:M]

def m_mix(seed=5100):
    out = bytearray()
    pt = bytes((i * 7 + 3) & 0xFF for i in range(64))
    for i in range(256):
        k = i % 4
        if k == 0:
            rep = (PANGRAM * (4096 // len(PANGRAM) + 1))[:4096]
            out += rep
        elif k == 1:
            out += bytes(4096)
        elif k == 2:
            rr = random.Random(seed + i)
            out += bytes(rr.randrange(256) for _ in range(4096))
        else:
            out += pt * 64
    return bytes(out)

MASTERS = {
    "a8": lambda: m_alpha(8, 1008),
    "tw": lambda: m_textwords(2003),
    "a256": lambda: m_alpha(256, 1256),
    "mix": lambda: m_mix(5100),
    "a64": lambda: m_alpha(64, 1064),
    "code": lambda: m_code(3003),
}

for fam, fn in MASTERS.items():
    data = fn()
    assert len(data) == M, (fam, len(data))
    open(f"{IN}/sz_{fam}_1M.bin", "wb").write(data)
    for tag, sz in zip(TAGS[:-1], SIZES[:-1]):
        open(f"{IN}/sz_{fam}_{tag}.bin", "wb").write(data[:sz])
    print(f"fam {fam}: master + 9 prefixes", flush=True)
print("done")
