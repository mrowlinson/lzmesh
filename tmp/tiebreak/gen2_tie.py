#!/usr/bin/env python3
"""gen2 — two-match exact tie: P+F1+P+P with L=9,f1=1,f2=0. D_near=9(sym08), D_far=19(sym0A)."""
import subprocess, struct, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"

def enc_bytes(name, data):
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"1","0"],capture_output=True,text=True)
    return r.stdout

def show(name, data):
    out=enc_bytes(name,data)
    print(f"===== {name} n={len(data)} =====")
    for line in out.splitlines():
        if any(k in line for k in ["ENCODED","WALK result","COMP blk","flags=","counts:","bitstream","by/default","lit[","tok[","t[","len[","dis[","d[","REPLAY","byte-cursor","END @","DECODED","RAW @","blk"]):
            print(line)
    print()
    return out

random.seed(42)
# P: 9 distinct bytes, P[0]=0x50
P=bytes([0x50,0x51,0x52,0x53,0x54,0x55,0x56,0x57,0x58])
F1=bytes([0xF1])  # != P[0]
# F0: 20 unique random bytes, avoid 0x50..0x58,0xF1 in 8-grams? just random high bytes
F0=bytes([0xA0+i for i in range(20)])
# F3: 20 bytes, F3[0] distinct from P[0](0x50) and F1[0](0xF1)
F3=bytes([0xC0]+[0xC1+i for i in range(19)])

# base tie: X + F0 + P + F1 + P + P + F3
base=b"X"+F0+P+F1+P+P+F3
print(f"base layout: X(1)+F0(20)+P(9)+F1(1)+P(9)+P(9)+F3(20) = {len(base)}")
print(f"  p1={1+20} p2={1+20+9+1} p3={1+20+9+1+9}")
print(f"  D12={9+1} D_near={9+0} D_far={2*9+1+0}")
print(f"  P={P.hex(' ')} F1={F1.hex()} F3[0]={F3[0]:02x} P0={P[0]:02x}")
show("tie_base", base)

# control far-longer: F3[0]==F1[0](0xF1) so far extends, !=P[0] so near stops
F3_far=bytes([0xF1]+[0xC1+i for i in range(19)])
# but need far to extend by known amount: after P1+F1 comes P2. Far match: P3+F3 vs P1+F1+P2...
# input[p3..]=P+F3_far, input[p1..]=P+F1+P+... Byte9: F3[0]=F1[0] match! Byte10: F3[1]=0xC1 vs P2[0]=0x50. Distinct -> far length 10, near 9.
show("tie_farlong", b"X"+F0+P+F1+P+P+F3_far)

# control near-longer: F3[0]==P[0](0x50) so near extends, !=F1[0]
# Near: P3+F3 vs P2+P3+F3. Byte9: F3[0]=P[0] match! Byte10: F3[1]=0xC1 vs P3[1]=0x51. Distinct -> near 10, far 9 (F3[0]=0x50 vs F1[0]=0xF1 distinct).
F3_near=bytes([0x50]+[0xC1+i for i in range(19)])
show("tie_nearlong", b"X"+F0+P+F1+P+P+F3_near)

# determinism: same base 5x in-process + 3x cross-process
print("--- determinism in-process x5 ---")
out=enc_bytes("tie_base", base)  # re-run
r=subprocess.run([TIE,f"{D}/v_tie_base.bin","0","5"],capture_output=True,text=True)
print(r.stdout)
print("--- determinism cross-process: 3 runs, compare ENC bytes ---")
encs=[]
for i in range(3):
    rr=subprocess.run([TIE,f"{D}/v_tie_base.bin","0","0"],capture_output=True,text=True)
    for line in rr.stdout.splitlines():
        if line.startswith("ENC bytes:") or line.startswith("ENC head64:"):
            encs.append(line)
            print(f"run{i}: {line[:120]}")
print(f"cross-process identical: {len(set(encs))==1} ({len(encs)} runs)")
