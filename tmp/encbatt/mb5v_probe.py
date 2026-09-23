#!/usr/bin/env python3
"""R5v: verify FIX-D + FIX-E byte-identity sweep."""
import subprocess, random
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def alpha(n,k=2,off=0):
    return bytes(((i+off)%k for i in range(n)))
def sparse(n,seed=1):
    r=random.Random(seed);return bytes(0 if r.random()<0.9 else r.randrange(1,256) for _ in range(n))
def rnd(n,seed):
    r=random.Random(seed);return bytes(r.randrange(256) for _ in range(n))
fails=0;tot=0
def chk(name,d,sel=0xe00):
    global fails,tot
    tot+=1
    rc1,o=enc("oracle_probe",sel,d);rc2,p=enc("port_cli",sel,d)
    ok = (o==p)
    if not ok:
        fails+=1
        print(f"DIFF {name} n={len(d)} ol={len(o)} pl={len(p)} oh={o[:12].hex()} ph={p[:12].hex()}")
    return ok
# alpha sweep incl boundaries
for n in (16393,16394,16398,16400,16418,16425,17000,20000,32768,32778,32786,49153,49160,49161,49162,49170,50000,65535,65536,70000,100000,111609,111610,111617,174057,174058,200000,262144):
    chk(f"alpha{n}",alpha(n))
for k in (3,4,5,10,64,256):
    for n in (16400,20000,50000,100000):
        chk(f"alpha-k{k}-{n}",alpha(n,k))
for n in (16400,16418,16428,17000,20000,50000,100000,262144):
    chk(f"sparse{n}",sparse(n))
    chk(f"sparse{n}s2",sparse(n,seed=2))
for n in (17000,20000,70000):
    chk(f"rnd{n}",rnd(n,7))
# runs incl T5
for n in (16393,16394,16400,20000,65535,65536,65537,70000,100000,114688,114689,150000,200000,262144,300000):
    chk(f"run{n}",b"\x41"*n)
# mixed
chk("A",alpha(16385)+rnd(3615,1)); chk("B",rnd(16385,2)+alpha(3615))
chk("C",alpha(16385)+rnd(40,3)); chk("D",rnd(16385,4)+alpha(40))
chk("E",alpha(16385)+rnd(32768,5)+alpha(10847))
chk("F",bytes(0 if i%7 else 1 for i in range(16385))+rnd(3615,6))
chk("G",bytes([5])*16385+alpha(3615)); chk("H",alpha(16385)+bytes([5])*3615)
chk("D47",rnd(16385,4)+alpha(47,off=1)); chk("D46",rnd(16385,4)+alpha(46,off=1))
# periodics L0 multi
for p in (2,3,7,9,12,32):
    base=bytes(range(1,p+1))
    chk(f"per{p}-20k",(base*((20000//p)+1))[:20000])
    chk(f"per{p}-100k",(base*((100000//p)+1))[:100000])
print(f"== {tot-fails}/{tot} IDENT ==")
