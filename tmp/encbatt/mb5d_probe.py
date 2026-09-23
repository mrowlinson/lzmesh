#!/usr/bin/env python3
"""R5d: later-block COMP shape vs single; tail-COMP-33 parse; sched bounds."""
import subprocess, struct
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def alpha(n,k=2,off=0):
    return bytes(((i+off)%k for i in range(n)))
def parse(b,tag):
    ds,bo,fo=struct.unpack_from("<IHH",b,1)
    modes,tc,lc,litc,dc=struct.unpack_from("<HHHHH",b,fo)
    print(f"{tag}: ds={ds} bo={bo} fo={fo} blklen={fo+10} tot={len(b)} modes=0x{modes:04x} tc={tc} lc={lc} litc={litc} dc={dc}")
    return ds,bo,fo,modes,tc,lc,litc,dc
def fdiff(a,b):
    for i in range(min(len(a),len(b))):
        if a[i]!=b[i]: return i
    return min(len(a),len(b)) if len(a)!=len(b) else -1
# later block vs single, n=17000 tail=615
d=alpha(17000)
rc,o=enc("oracle_probe",0xe00,d)
b1=o[2098:2098+118]
rc,s1=enc("oracle_probe",0xe00,d[16385:])
parse(b1,"b1"); parse(s1[:-1],"s1")
print("firstdiff(b1,s1[-END]):",fdiff(b1,s1[:-1]))
print("b1[:24]:",b1[:24].hex(),"...")
print("s1[:24]:",s1[:24].hex(),"...")
# tail-33 COMP parse
d2=alpha(16418)
rc,o2=enc("oracle_probe",0xe00,d2)
t33=o2[2098:2098+42]
parse(t33,"t33")
# sparse + textlike tails: cutoff same?
import random
def sparse(n,seed=1):
    r=random.Random(seed);return bytes(0 if r.random()<0.9 else r.randrange(1,256) for _ in range(n))
print("== sparse tails ==")
for t in (9,32,33,43,100):
    n=16385+t;dd=sparse(n)
    rc,oo=enc("oracle_probe",0xe00,dd)
    i=0;kinds=[]
    while i<len(oo):
        x=oo[i]
        if x==0xFF:kinds.append("END");break
        if x==1:ds,bo,fo=struct.unpack_from("<IHH",oo,i+1);kinds.append(f"C{ds}");i+=fo+10
        elif x==0:kinds.append(f"R{struct.unpack_from('<I',oo,i+1)[0]}");i+=5+struct.unpack_from("<I",oo,i+1)[0]
        else:kinds.append(f"?{x}");break
    print(f"sparse tail={t} {kinds} lens={len(oo)}")
# sched upper bound: runs huge
print("== run sched upper ==")
for n in (114688,114689,150000,200000,300000):
    dd=b"\x41"*n
    rc,oo=enc("oracle_probe",0xe00,dd)
    i=0;kinds=[]
    while i<len(oo):
        x=oo[i]
        if x==0xFF:kinds.append("END");break
        if x==1:ds,bo,fo=struct.unpack_from("<IHH",oo,i+1);kinds.append(f"C{ds}");i+=fo+10
        elif x==0:kinds.append(f"R{struct.unpack_from('<I',oo,i+1)[0]}");i+=5+struct.unpack_from("<I",oo,i+1)[0]
        else:kinds.append(f"?{x}");break
    print(f"run n={n} {kinds} lens={len(oo)}")
