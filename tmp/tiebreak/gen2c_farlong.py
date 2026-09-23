#!/usr/bin/env python3
"""gen2c — far-longer / near-longer controls for L=25 tie."""
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"
def show(name, data):
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"1","0"],capture_output=True,text=True)
    print(f"===== {name} n={len(data)} =====")
    for line in r.stdout.splitlines():
        if any(k in line for k in ["ENCODED","WALK result","COMP blk","flags=","counts:","bitstream","lit[","tok[","t[","len[","dis[","d[","REPLAY","byte-cursor","END @","DECODED","RAW @"]):
            print(line)
    print()
    return r.stdout

P=bytes(range(0x50,0x50+25))
F1=bytes([0xF1])
base=b"X"+P+F1+P+P
# far-longer: S=[F1,0xC0]: far 26, near 25
S_far=bytes([0xF1,0xC0])
show("tie25_farlong", base+S_far)
# near-longer: S=[P0,0xC0]: near 26, far 25
S_near=bytes([0x50,0xC0])
show("tie25_nearlong", base+S_near)
# sanity: S=[0xC0,0xC0] both 25 (tie + trailing)
S_tie=bytes([0xC0,0xC1])
show("tie25_trail2", base+S_tie)
