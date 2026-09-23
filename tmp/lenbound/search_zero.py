#!/usr/bin/env python3
"""search for Apple blocks with length_count==0 (no escapes)."""
import subprocess, struct, os, sys
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def try_pattern(name, data):
    open(f"srch_{name}.bin","wb").write(data)
    r=subprocess.run(["./enc_any",f"srch_{name}.bin",f"srch_{name}.lz"],
                     capture_output=True,text=True)
    if r.returncode!=0:
        print(f"{name} encode fail {r.stderr.strip()}"); return
    b=open(f"srch_{name}.lz","rb").read()
    # walk first block only
    if b[0]==0x00:
        print(f"{name} RAW ds={u32(b,1)} total={len(b)}"); return
    if b[0]!=0x01:
        print(f"{name} tag {b[0]:02x}??"); return
    ds=u32(b,1); bso=u16(b,5); fso=u16(b,7)
    flags=u16(b,fso); tok=u16(b,fso+2); lenc=u16(b,fso+4); litc=u16(b,fso+6); distc=u16(b,fso+8)
    ml=flags&7; mt=(flags>>3)&7; mn=(flags>>6)&7; md=(flags>>9)&7
    print(f"{name} COMP ds={ds} bso={bso} fso={fso} flags=0x{flags:04x} m={ml},{mt},{mn},{md} tok={tok} len={lenc} lit={litc} dist={distc} total={len(b)} hex={' '.join(f'{x:02x}' for x in b[:32])}...")

# various small patterns that might give short matches without escapes
pats={}
pats["ab22"]=(b"AB"*11)  # 22 bytes alternating
pats["ab44"]=(b"AB"*22)
pats["abc30"]=(b"ABC"*10)
pats["a22b2"]=(b"A"*22+b"B"*2)
pats["ababa40"]=(b"ABABA"*8)
pats["rep8"]=(b"ABCDEFGH"*4)  # 32 bytes, period 8
pats["rep4"]=(b"ABCD"*10)  # 40
pats["lit30"]=(bytes(range(30)))  # 30 distinct literals
pats["lit50"]=(bytes([(i*7)%256 for i in range(50)]))
pats["a30b30"]=(b"A"*30+b"B"*30)
pats["shortmatch"]=(b"XYZ"*5+b"XYZ"*5)  # 30 bytes, match len?
for k,v in pats.items():
    try_pattern(k,v)
