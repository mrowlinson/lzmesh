#!/usr/bin/env python3
"""gen4 — min-match threshold vs distance. L=5..9 at D=12(s1) and D=40(s2)."""
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"
def test(L, dist):
    F1len=dist-L
    assert F1len>=0, f"L={L} D={dist}"
    P=bytes([0x50+i for i in range(L)])
    F0=bytes([0xA0+i for i in range(10)])
    F1=bytes([0xB0+i for i in range(F1len)])
    S=bytes([0xC0,0xC1])
    # ensure caps: S[0] != F1[0]
    assert S[0]!=F1[0]
    # ensure P[0] != F1[0]? for M12 cap? M12 not relevant (first P no prior). Second P match length L capped by S vs F1. Good.
    # also need P internal unique, F0/F1/S distinct from P (high bytes vs 0x50.., ok for L<=16)
    pre=b"A"*100
    data=pre+F0+P+F1+P+S
    name=f"minL{L}D{dist}"
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"1","0"],capture_output=True,text=True)
    print(f"===== L={L} D={dist} F1len={F1len} n={len(data)} =====")
    for line in r.stdout.splitlines():
        if any(k in line for k in ["ENCODED","WALK result","COMP blk","flags=","counts:","tok[","t[","len[","dis[","d[","REPLAY","END @","DECODED","RAW @"]):
            print(line)
    print()

for L in [5,6,7,8,9,10]:
    test(L,12)
for L in [7,8,9,10]:
    test(L,40)
