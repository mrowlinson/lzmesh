#!/usr/bin/env python3
"""gen4b — threshold vs distance: L=5,6 D40; L=6,7,8 D200,1000."""
import subprocess, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"
def test(L, dist, seed=1):
    F1len=dist-L
    P=bytes([0x50+i%32 for i in range(L)])
    F0=bytes([0xA0+i for i in range(10)])
    rnd=random.Random(seed)
    # F1: random, avoid 0x50..0x6F range to keep P unique? Use 0x80..0xFF random
    F1=bytes([rnd.randrange(0x80,0x100) for _ in range(F1len)])
    # ensure S[0]!=F1[0] and P caps: S0=0xC0, if F1[0]==0xC0 use 0xC1? F1 random, check
    S0=0xC0 if F1[0]!=0xC0 else 0xC1
    S=bytes([S0,0xC2])
    # ensure P not in F1 (8-gram)? quick check: P bytes 0x50.., F1 0x80.., disjoint ranges, safe.
    pre=b"A"*100
    data=pre+F0+P+F1+P+S
    name=f"minL{L}D{dist}"
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"1","0"],capture_output=True,text=True)
    # parse summary: tok/dis counts + t1 match_len
    out=r.stdout
    print(f"===== L={L} D={dist} n={len(data)} =====")
    for line in out.splitlines():
        if any(k in line for k in ["ENCODED","WALK result","COMP blk","counts:","t[","d[","REPLAY","END @","RAW @","blk"]):
            # limit lit hex (long)
            if line.strip().startswith("lit["): print(line[:120]+"...")
            else: print(line)
    print()

test(5,40); test(6,40)
test(6,200); test(7,200); test(8,200)
test(6,1000); test(7,1000); test(8,1000)
