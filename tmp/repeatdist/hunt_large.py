#!/usr/bin/env python3
import subprocess, os, sys, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
sys.path.insert(0,D)
from parse import parse
ENC=D+"/enc"
def encp(data, sel=0xE05):
    open(f"{D}/_h.bin","wb").write(data)
    subprocess.run([ENC,f"{D}/_h.bin",f"{D}/_h.lz",hex(sel)],capture_output=True)
    return parse(f"{D}/_h.lz",verbose=False)

print("=== hunt REPEAT tok/len/lit large + count0 modes ===")
hits=0
for t in range(300):
    rnd=random.Random(9000+t)
    kind=t%5
    if kind==0:
        a=rnd.choice([2,4,16]); n=rnd.choice([5000,20000,80000])
        data=bytes(rnd.randrange(a) for _ in range(n))
    elif kind==1:
        # text-like
        words=[b"the ",b"quick ",b"brown ",b"fox ",b"jumps ",b"over ",b"lazy ",b"dog.",b"lorem ",b"ipsum "]
        data=b"".join(rnd.choice(words) for _ in range(rnd.randint(500,5000)))
    elif kind==2:
        # periodic + noise
        per=rnd.choice([4,8,16,32]); base=bytes(rnd.randrange(256) for _ in range(per))
        data=(base*5000)[:rnd.randint(5000,40000)]
        # mutate 1%
        ba=bytearray(data)
        for _ in range(len(ba)//100):
            ba[rnd.randrange(len(ba))]=rnd.randrange(256)
        data=bytes(ba)
    elif kind==3:
        # planted cyc large
        from gencyc import gen_cycle
        S8=[57,65,73,81,89,97,105,113]
        data=gen_cycle(S8, rnd.randint(10,60), 30, 5, seed=10000+t)
    else:
        # large random for multiblock
        n=rnd.choice([100000,300000,600000])
        data=bytes(rnd.randrange(256) for _ in range(n))
    for sel in ([0xE05] if t%10 else [0xE00,0xE01,0xE05,0xE09]):
        r=encp(data,sel)
        if not r: continue
        for (blk,typ,pos,tot,info) in r["blocks"]:
            if typ!="COMP": continue
            m=info["modes"]; tkn=info["tkn"]; lnc=info["lnc"]; litc=info["litc"]; disc=info["disc"]
            # count0 with REPEAT?
            if (m[0]==1 and litc==0) or (m[1]==1 and tkn==0) or (m[2]==1 and lnc==0) or (m[3]==1 and disc==0):
                print(f"COUNT0-REPEAT t={t} sel={hex(sel)} blk{blk} modes={m[:4]} counts={(litc,tkn,lnc,disc)}")
                hits+=1
            # large REPEAT tok/len/lit?
            if (m[1]==1 and tkn>10) or (m[2]==1 and lnc>10) or (m[0]==1 and litc>10):
                print(f"LARGE-REPEAT t={t} sel={hex(sel)} blk{blk} tkn={tkn} lnc={lnc} litc={litc} disc={disc} modes={m[:4]} br={info['br']} bs={info['bs']}")
                hits+=1
                # save
                open(f"{D}/large_{t}_{sel}.bin","wb").write(data)
print(f"done hits={hits}")
