#!/usr/bin/env python3
import subprocess, os, sys
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse
ENC=D+"/enc"
def one(data, tag, sel=0xE05):
    inp=f"{D}/_p_{tag}.bin"; out=f"{D}/_p_{tag}.lz"
    open(inp,"wb").write(data)
    p=subprocess.run([ENC,inp,out,hex(sel)],capture_output=True,text=True)
    encsz=os.path.getsize(out) if os.path.exists(out) else 0
    if encsz==0: print(f"{tag} sel={hex(sel)} FAIL {p.stdout.strip()}"); return None
    r=parse(out,verbose=False)
    # summarize first comp block
    for (blk,typ,pos,tot,info) in r["blocks"]:
        if typ=="COMP":
            m=info["modes"]; print(f"{tag} enc={encsz} dec={info['decoded_size']} flags=0x{info['flags']:04x} tkn={info['tkn']} lnc={info['lnc']} litc={info['litc']} disc={info['disc']} modes={m[:4]} br={info['br']} bs={info['bs']} ib={info['ib']} ok={r['ok']}")
            return r
    print(f"{tag} enc={encsz} NOCOMP ok={r['ok']}")
    return r

if __name__=="__main__":
    for per in [2,3,4,5,6,7,8,9,10,12,15,16,17,20,24,25,32,33,40,48,57,64]:
        pat=bytes(65+((i*7)%26) for i in range(per))
        one(pat*3000, f"per{per}x3k")
