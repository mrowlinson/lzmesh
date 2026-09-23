#!/usr/bin/env python3
import subprocess, os, sys, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse
ENC=D+"/enc"
def enc_parse(data):
    inp=f"{D}/_b.bin"; out=f"{D}/_b.lz"
    open(inp,"wb").write(data)
    subprocess.run([ENC,inp,out,"0xE05"],capture_output=True)
    if not os.path.exists(out) or os.path.getsize(out)==0: return None
    return parse(out,verbose=False)

def scan_random(trials=200):
    import random
    hits=[]
    for t in range(trials):
        rnd=random.Random(t*7919+11)
        # mix: alphabet size, length, structure
        a=rnd.choice([2,4,8,16,256])
        n=rnd.choice([500,2000,8000,20000,50000])
        if a==256:
            data=bytes(rnd.randrange(256) for _ in range(n))
        else:
            data=bytes(rnd.randrange(a) for _ in range(n))
        r=enc_parse(data)
        if not r: continue
        for (blk,typ,pos,tot,info) in r["blocks"]:
            if typ!="COMP": continue
            m=info["modes"]
            if m[3]==1 and info["disc"]>1:
                print(f"HIT t={t} a={a} n={n} blk{blk} dec={info['decoded_size']} tkn={info['tkn']} disc={info['disc']} modes={m[:4]} br={info['br']} bs={info['bs']}")
                hits.append((t,a,n,info))
                # save case
                open(f"{D}/hit_{t}_{a}_{n}.bin","wb").write(data)
                # also dump
                b=r["bytes"]; br=b[pos+9:pos+info["bo"]]; bs=b[pos+info["bo"]:pos+info["fo"]]
                print(f"  br={br[:32].hex(' ')}... bs={bs.hex(' ')}")
    print(f"done {trials} hits={len(hits)}")

if __name__=="__main__":
    scan_random(int(sys.argv[1]) if len(sys.argv)>1 else 200)
