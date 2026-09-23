#!/usr/bin/env python3
"""R5f: mixed compressibility multi-block structure."""
import subprocess, struct, random
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def alpha(n,k=2,off=0):
    return bytes(((i+off)%k for i in range(n)))
def rnd(n,seed):
    r=random.Random(seed);return bytes(r.randrange(256) for _ in range(n))
def kinds(blob):
    i=0;k=[]
    while i<len(blob):
        x=blob[i]
        if x==0xFF:k.append("END");i+=1;break
        if x==1:ds,bo,fo=struct.unpack_from("<IHH",blob,i+1);k.append(f"C{ds}/{fo}");i+=fo+10
        elif x==0:k.append(f"R{struct.unpack_from('<I',blob,i+1)[0]}");i+=5+struct.unpack_from("<I",blob,i+1)[0]
        else:k.append(f"?{x}");break
    return k
def show(name,d):
    rc,o=enc("oracle_probe",0xe00,d)
    print(f"{name} n={len(d)} ol={len(o)} {kinds(o)}")
show("A alpha-head+rnd-tail3k", alpha(16385)+rnd(3615,1))
show("B rnd-head+alpha-tail3k", rnd(16385,2)+alpha(3615))
show("C alpha-head+rnd-tail40", alpha(16385)+rnd(40,3))
show("D rnd-head+alpha-tail40", rnd(16385,4)+alpha(40))
show("E alpha+ rnd32k+alpha10k", alpha(16385)+rnd(32768,5)+alpha(10847))
show("F sparse-head+rnd-tail", bytes(0 if i%7 else 1 for i in range(16385))+rnd(3615,6))
show("G per1-head+alpha-tail", bytes([5])*16385+alpha(3615))
show("H alpha-head+per1-tail", alpha(16385)+bytes([5])*3615)
