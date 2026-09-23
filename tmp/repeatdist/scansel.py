#!/usr/bin/env python3
import subprocess, os, sys, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse
ENC=D+"/enc"
def enc_parse(data, sel):
    inp=f"{D}/_b.bin"; out=f"{D}/_b.lz"
    open(inp,"wb").write(data)
    subprocess.run([ENC,inp,out,hex(sel)],capture_output=True)
    if not os.path.exists(out) or os.path.getsize(out)==0: return None
    return parse(out,verbose=False)

def scan_sel():
    for sel in [0xE00,0xE01,0xE05,0xE09]:
        print(f"\n=== sel {hex(sel)} ===")
        for t in range(50):
            rnd=random.Random(t*104729+7)
            a=rnd.choice([2,4,8,16])
            n=8000
            data=bytes(rnd.randrange(a) for _ in range(n))
            r=enc_parse(data,sel)
            if not r: continue
            for (blk,typ,pos,tot,info) in r["blocks"]:
                if typ!="COMP": continue
                m=info["modes"]
                if m[3]==1:
                    print(f"t={t} a={a} blk{blk} tkn={info['tkn']} disc={info['disc']} modes={m[:4]} br={info['br']} bs={info['bs']}")
                    # show all, even disc1, to see frequency
                    break
            else:
                continue

if __name__=="__main__":
    scan_sel()
