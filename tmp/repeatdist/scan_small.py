#!/usr/bin/env python3
import subprocess, os, sys, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse, u16
ENC=D+"/enc"
from gencyc import gen_cycle

def test_small(name, dist_set, n, cl=30, sep=5):
    data=gen_cycle(dist_set,n,cl,sep,seed=hash(name)&0xffffffff)
    inp=f"{D}/_c_{name}.bin"; out=f"{D}/_c_{name}.lz"
    open(inp,"wb").write(data)
    p=subprocess.run([ENC,inp,out,"0xE05"],capture_output=True,text=True)
    print(f"{name} n={n} inlen={len(data)} {p.stdout.strip()}")
    if not os.path.exists(out) or os.path.getsize(out)==0: return
    r=parse(out,verbose=False); b=r["bytes"]
    for (blk,typ,pos,tot,info) in r["blocks"]:
        if typ!="COMP": continue
        print(f"  blk{blk} tkn={info['tkn']} lnc={info['lnc']} litc={info['litc']} disc={info['disc']} modes={info['modes'][:4]} br={info['br']} bs={info['bs']} ib={info['ib']} lanes={info['lanes']}")
        fb=pos+info["fo"]; br=b[pos+9:pos+info["bo"]]; bs=b[pos+info["bo"]:pos+info["fo"]]
        print(f"    br={br.hex(' ')}")
        print(f"    bs={bs.hex(' ')}")
        print(f"    footer={b[fb:fb+10].hex(' ')}")
        # byte-region walk with Huffman=0 consume
        fl=u16(b,fb); modes=[(fl>>(3*i))&7 for i in range(4)]; counts=[u16(b,fb+6),u16(b,fb+2),u16(b,fb+4),u16(b,fb+8)]
        cur=0; names=["lit","tok","len","dist"]
        for i in range(4):
            m=modes[i]; c=counts[i]
            if m==0: seg=br[cur:cur+c]; cur+=c
            elif m==1:
                seg=br[cur:cur+1] if c>0 else b""
                if c>0: cur+=1
            else: seg=b"<HUFF>"
            print(f"    {names[i]} m={m} c={c} seg={seg.hex(' ') if isinstance(seg,bytes) else seg}")
        print(f"    cur={cur} brlen={len(br)}")

if __name__=="__main__":
    S8=[57,65,73,81,89,97,105,113]
    for n in [2,3,4,5,6,8]:
        test_small(f"sm{n}",S8,n,30,5)
