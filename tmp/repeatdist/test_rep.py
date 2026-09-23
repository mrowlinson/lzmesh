#!/usr/bin/env python3
import subprocess, os, sys, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse, u16
ENC=D+"/enc"
from gencyc import gen_cycle

def enc_file(data, name, sel=0xE05):
    inp=f"{D}/_x_{name}.bin"; out=f"{D}/_x_{name}.lz"
    open(inp,"wb").write(data)
    subprocess.run([ENC,inp,out,hex(sel)],capture_output=True)
    return out

# 1. same-distance repeated: all D=57
for n in [4,8]:
    data=gen_cycle([57]*8, n, 30, 5, seed=100+n)
    out=enc_file(data, f"samedist{n}")
    r=parse(out,verbose=False); b=r["bytes"]
    print(f"\n=== samedist n={n} ===")
    for (blk,typ,pos,tot,info) in r["blocks"]:
        if typ!="COMP": continue
        print(f"tkn={info['tkn']} lnc={info['lnc']} litc={info['litc']} disc={info['disc']} modes={info['modes'][:4]} br={info['br']} bs={info['bs']}")
        fb=pos+info["fo"]; br=b[pos+9:pos+info["bo"]]; bs=b[pos+info["bo"]:pos+info["fo"]]
        fl=u16(b,fb); modes=[(fl>>(3*i))&7 for i in range(4)]; counts=[u16(b,fb+6),u16(b,fb+2),u16(b,fb+4),u16(b,fb+8)]
        cur=0
        for i,nm in enumerate(["lit","tok","len","dist"]):
            m=modes[i]; c=counts[i]
            if m==0: seg=br[cur:cur+c]; cur+=c
            elif m==1:
                seg=br[cur:cur+1] if c>0 else b""
                if c>0: cur+=1
            else: seg=b"<H>"
            if len(seg)>32: seg=seg[:32]+b"..."
            print(f"  {nm} m={m} c={c} seg={seg.hex(' ') if isinstance(seg,bytes) else seg}")
        print(f"  bs={bs.hex(' ')}")

# 2. large REPEAT tokens/lengths hunt: try many fc-like? try pure periodic with terminator coinciding? brute: vary copy_len/sep to make terminator same?
# Also scan random for mode_tokens==1 large
print("\n=== hunt large REPEAT tok/len ===")
for t in range(100):
    rnd=random.Random(5000+t)
    # structured: repeat 30+5 with same D to get many same tokens? use same D
    data=gen_cycle([57], 30, 30, 5, seed=6000+t)
    out=enc_file(data, "hunt")
    r=parse(out,verbose=False)
    for (blk,typ,pos,tot,info) in r["blocks"]:
        if typ!="COMP": continue
        m=info["modes"]
        if (m[1]==1 and info["tkn"]>5) or (m[2]==1 and info["lnc"]>5):
            print(f"t={t} tkn={info['tkn']} lnc={info['lnc']} disc={info['disc']} modes={m[:4]}")
            break
print("hunt done")
