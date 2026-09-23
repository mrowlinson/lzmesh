#!/usr/bin/env python3
"""R5w: FIX-D2 verify + k64/textlike diagnosis."""
import subprocess, random
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def alpha(n,k=2,off=0):
    return bytes(((i+off)%k for i in range(n)))
def rnd(n,seed):
    r=random.Random(seed);return bytes(r.randrange(256) for _ in range(n))
fails=0;tot=0
def chk(name,d,sel=0xe00):
    global fails,tot
    tot+=1
    rc1,o=enc("oracle_probe",sel,d);rc2,p=enc("port_cli",sel,d)
    if o!=p:
        fails+=1
        print(f"DIFF {name} n={len(d)} ol={len(o)} pl={len(p)}")
        return False
    return True
chk("G",bytes([5])*16385+alpha(3615)); chk("H",alpha(16385)+bytes([5])*3615)
chk("G2-runmid",alpha(16385)+bytes([7])*32768+alpha(10847))
chk("G3-runtail9",alpha(16385)+bytes([7])*9)
chk("G4-runtail13",alpha(16385)+bytes([7])*13)
chk("G5-allrunhead-rndtail",bytes([5])*16385+rnd(3615,9))
# k64 singles (R4-A4 scope check)
for n in (43,100,1000,10000,16393):
    chk(f"k64-single-{n}",alpha(n,64))
# k64 multi tails
chk("k64-16400",alpha(16400,64))
# textlike multi (battery textlike analog: words?; use lorem-ish)
words=b"the quick brown fox jumps over the lazy dog. "
for n in (17000,20000,50000,100000):
    chk(f"text{n}",(words*((n//len(words))+1))[:n])
print(f"== {tot-fails}/{tot} IDENT ==")
