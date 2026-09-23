#!/usr/bin/env python3
"""R5e: full b1/s1 diff; random-data multi; S2 TEST2; corpus sizes."""
import subprocess, struct, sys, os
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR,"tests/battery"))
from battery import corpus_for_seed
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def alpha(n,k=2,off=0):
    return bytes(((i+off)%k for i in range(n)))
def parseblocks(blob):
    i=0;kinds=[]
    while i<len(blob):
        x=blob[i]
        if x==0xFF:kinds.append("END");i+=1;break
        if x==1:ds,bo,fo=struct.unpack_from("<IHH",blob,i+1);kinds.append(f"C{ds}/{fo}");i+=fo+10
        elif x==0:kinds.append(f"R{struct.unpack_from('<I',blob,i+1)[0]}");i+=5+struct.unpack_from("<I",blob,i+1)[0]
        else:kinds.append(f"?{x}");break
    return kinds
# full diff b1 vs s1
d=alpha(17000)
rc,o=enc("oracle_probe",0xe00,d)
b1=o[2098:2098+118]
rc,s1=enc("oracle_probe",0xe00,d[16385:])
s1b=s1[:-1]
diffs=[i for i in range(min(len(b1),len(s1b))) if b1[i]!=s1b[i]]
print(f"b1/s1 lens {len(b1)}/{len(s1b)} ndiff={len(diffs)} at={diffs[:20]}")
for i in diffs[:10]:
    print(f"  off {i}: b1={b1[i]:02x} s1={s1b[i]:02x} ctx-b1={b1[max(0,i-3):i+4].hex()} ctx-s1={s1b[max(0,i-3):i+4].hex()}")
# random multi
import random
r=random.Random(7); rnd=bytes(r.randrange(256) for _ in range(20000))
rc,oo=enc("oracle_probe",0xe00,rnd)
print("random20k:",parseblocks(oo),len(oo))
r2=random.Random(8); rnd2=bytes(r2.randrange(256) for _ in range(70000))
rc,oo=enc("oracle_probe",0xe00,rnd2)
print("random70k:",parseblocks(oo),len(oo))
# S2 TEST2
for n in (111609,111610,111617):
    rc,oo=enc("oracle_probe",0xe00,alpha(n))
    print(f"n={n}:",parseblocks(oo))
# corpus sizes
sizes=set()
for seed in (0,1,2):
    for iid,dd in corpus_for_seed(seed,"full"):
        sizes.add(len(dd))
print("corpus sizes sorted:",sorted(sizes))
