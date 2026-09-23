#!/usr/bin/env python3
"""gen3 — p vs p+1 equal-gain tie. M0 len9 D44(s2) vs M1 len10 D25(s2). Gains equal."""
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

a0=0x60; O=bytes(range(0x70,0x78)); b8=0x80; b9=0x81; X=0x90; Y=0x91; c=0xA0
Fa=bytes([0xB0+i for i in range(10)])
Fb=bytes([0xC0+i for i in range(10)])
Fc=bytes([0xD0+i for i in range(13)])
# layout: X + Fa(10) + [a0,O,X](10) + Fb(10) + [O,b8,b9,Y](11) + Fc(13) + [a0,O,b8,b9,c](12)
inp=b"X"+Fa+bytes([a0])+O+bytes([X])+Fb+O+bytes([b8,b9,Y])+Fc+bytes([a0])+O+bytes([b8,b9,c])
q0=1+10; q1=q0+10+10; p=q1+11+13
print(f"q0={q0} q1={q1} p={p} n={len(inp)} D0={p-q0} D1={p+1-q1}")
print(f"M0=[{a0:02x},O] len9 D{p-q0} M1=[O,{b8:02x},{b9:02x}] len10 D{p+1-q1}")
o=show("lazy_tie", inp)
# controls: M1 longer by 2 (should take M1 lazy): extend b9? Add d after c matching Y? No, M1 cap is Y vs c.
# Make M1 len11: need input[p+11]=c to match input[q1+10]=Y? But then M1 extends, M0 unaffected (M0 cap X vs b8).
# Set c=Y (0x91): M1 = O,b8,b9,c(11 bytes? input[p+1..p+11]=O,b8,b9,c, prior O,b8,b9,Y=c. 11 match, then END vs ...? Input ends after c. M1 len11.
# M0 still 9 (X vs b8).
inp_long=b"X"+Fa+bytes([a0])+O+bytes([X])+Fb+O+bytes([b8,b9,Y])+Fc+bytes([a0])+O+bytes([b8,b9,Y])
print(f"--- M1=11 control (c=Y) ---")
show("lazy_M1long", inp_long)
# M0 longer (should take M0): make X=b8 so M0 extends? M0 = a0,O,b8? input[p+9]=b8 vs input[q0+9]=X=b8 match! Then M0 byte10: input[p+10]=b9 vs input[q0+10]=Fb[0]=0xC0. Distinct -> M0 len10. M1 len10. Tie 10 vs 10 (M0 wins? costs? D0 s2, D1 s2, same. Gains: M0=10-C, M1=10-C-1=9-C. M0 better by 1. Should take M0.)
inp_M0long=b"X"+Fa+bytes([a0])+O+bytes([b8])+Fb+O+bytes([b8,b9,Y])+Fc+bytes([a0])+O+bytes([b8,b9,c])
print(f"--- M0=10 M1=10 control (X=b8): M0 strictly better, expect M0 ---")
show("lazy_M0long", inp_M0long)
