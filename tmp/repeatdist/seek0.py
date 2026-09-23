#!/usr/bin/env python3
import subprocess, os, sys, random, itertools
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse
ENC=D+"/enc"
def encp(data, sel=0xE05):
    open(f"{D}/_z.bin","wb").write(data)
    subprocess.run([ENC,f"{D}/_z.bin",f"{D}/_z.lz",hex(sel)],capture_output=True)
    import os
    if os.path.getsize(f"{D}/_z.lz")==0: return None
    return parse(f"{D}/_z.lz",verbose=False)

print("=== seek lnc0/litc0/disc0/tok small ===")
# small inputs brute
for n in range(3,60):
    for pat in [b"A"*n, b"AB"*(n//2)+b"A"*(n%2), bytes(range(n)), bytes([65+(i%3) for i in range(n)])]:
        r=encp(pat)
        if not r: continue
        for (blk,typ,pos,tot,info) in r["blocks"]:
            if typ!="COMP": continue
            if info["lnc"]==0 or info["litc"]==0 or info["disc"]==0:
                print(f"n={n} pat={pat[:12]}... tkn={info['tkn']} lnc={info['lnc']} litc={info['litc']} disc={info['disc']} modes={info['modes'][:4]} enc={info['br']+info['bs']+19}")
                # limit
                if n>30: break
        #else: continue
        #break
    #if n>10: break

# multiblock seek: large inputs
print("\n=== multiblock ===")
for sz in [100000,300000,1000000]:
    rnd=random.Random(sz)
    data=bytes(rnd.randrange(256) for _ in range(sz))
    r=encp(data)
    ncomp=sum(1 for b in r["blocks"] if b[1]=="COMP")
    nraw=sum(1 for b in r["blocks"] if b[1]=="RAW")
    print(f"sz={sz} comp={ncomp} raw={nraw} ok={r['ok']}")
    for (blk,typ,pos,tot,info) in r["blocks"][:5]:
        if typ=="COMP":
            print(f"  blk{blk} dec={info['decoded_size']} tkn={info['tkn']} lnc={info['lnc']} litc={info['litc']} disc={info['disc']} modes={info['modes'][:4]}")
