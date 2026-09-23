#!/usr/bin/env python3
"""gen1 — distance sym mapping (S3.11) verification. Period p => distance p."""
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"
def enc_dump(name, data):
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"1","0"],capture_output=True,text=True)
    # print only COMP block summary + dis syms + bitstream
    out=r.stdout
    print(f"===== {name} n={len(data)} =====")
    for line in out.splitlines():
        if any(k in line for k in ["ENCODED","WALK result","COMP blk","flags=","counts:","bitstream","dis[","d[","tok[","t[0]","REPLAY","t[","literal","byte-cursor","END @","DECODED"]):
            print(line)
    print()
    return out

# periods 1..8: expect sb=0, sym=p-1, bitstream EMPTY
for p in [1,2,3,4,5,6,7,8]:
    pat = bytes([(0x41+i)%256 for i in range(p)])  # A,B,C...
    enc_dump(f"period{p}", pat*12)  # 12 reps, n=12p

# periods 9..24: expect sb=1, bitstream NONEMPTY (suffix 1 bit per distance)
for p in [9,10,12,16,20,24]:
    pat = bytes([0x41+(i%26) for i in range(p)])
    # ensure pat internally unique-ish; repeat
    enc_dump(f"period{p}", pat*8)
