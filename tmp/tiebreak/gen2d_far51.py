#!/usr/bin/env python3
"""gen2d — far-much-longer (far 51 vs near 25). If near still wins, far never considered."""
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

P=bytes(range(0x50,0x50+25))
F1=bytes([0xF1])
base=b"X"+P+F1+P+P
# S = F1 + P + [0xC0]: far = 25+1+25=51, near=25
S=bytes([0xF1])+P+bytes([0xC0])
print(f"S len={len(S)} far expect 51 near 25")
show("tie25_far51", base+S)
# also L=12 variant same-cost s1: L=12 f1=1 f2=0? D_near=12 D_far=25? 2*12+1=25 s2 (diff cost). Use L=11: D11,23 both s1.
P11=bytes(range(0x60,0x60+11))
base11=b"Y"+P11+bytes([0xE1])+P11+P11
print(f"L11: D12=12 D_near=11 D_far=23")
show("tie11_base", base11)
