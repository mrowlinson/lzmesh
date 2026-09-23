#!/usr/bin/env python3
"""R5b: HUF tail RAW/COMP cutoff + block independence + S1 absorb."""
import subprocess, struct
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def blocks(blob):
    out=[];i=0;n=len(blob)
    while i<n:
        t=blob[i]
        if t==0xFF: out.append(("END",i));i+=1;break
        if t==0x01:
            ds,bo,fo=struct.unpack_from("<IHH",blob,i+1);bl=fo+10;out.append(("COMP",i,bl,ds,bo,fo));i+=bl
        elif t==0x00:
            ds=struct.unpack_from("<I",blob,i+1)[0];bl=5+ds;out.append(("RAW",i,bl,ds));i+=bl
        else: out.append(("UNK",i,t));break
    return out
def alpha(n,k=2,off=0):
    return bytes(((i+off)%k for i in range(n)))
# 1. tail cutoff: n=16385+t for t in 9..40 step + spot
print("== tail cutoff ==")
for t in (9,13,15,16,17,20,24,28,29,30,31,32,33,40,43,44,60,100,615):
    n=16385+t
    rc,o=enc("oracle_probe",0xe00,alpha(n))
    bs=blocks(o)
    kinds=[(b[0],b[3] if len(b)>3 else None) for b in bs]
    print(f"n={n} tail={t} len={len(o)} {kinds}")
