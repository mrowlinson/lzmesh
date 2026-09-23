#!/usr/bin/env python3
"""R5g: D-sweep flip point (global TIER-2 boundary pin)."""
import subprocess, struct, random
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def alpha(n,k=2,off=0):
    return bytes(((i+off)%k for i in range(n)))
def rnd(n,seed):
    r=random.Random(seed);return bytes(r.randrange(256) for _ in range(n))
head=rnd(16385,4)
for t in (40,43,44,45,46,47,48,49,50,52,55,60,70,80,100):
    d=head+alpha(t,off=1)
    rc,o=enc("oracle_probe",0xe00,d)
    i=0;k=[]
    while i<len(o):
        x=o[i]
        if x==0xFF:k.append("END");i+=1;break
        if x==1:ds,bo,fo=struct.unpack_from("<IHH",o,i+1);k.append(f"C{ds}/{fo}");i+=fo+10
        elif x==0:k.append(f"R{struct.unpack_from('<I',o,i+1)[0]}");i+=5+struct.unpack_from("<I",o,i+1)[0]
        else:k.append(f"?{x}");break
    print(f"t={t} n={len(d)} ol={len(o)} {k}")
