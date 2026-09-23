#!/usr/bin/env python3
"""window v2: L=256 full range + reseed 8M/12M/16M — own code"""
import subprocess, os, random, struct, time
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
def enc_len(data, tag):
    inp=f"{T}/_w2_{tag}_in.bin"; out=f"{T}/_w2_{tag}_out.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    ed=open(out,"rb").read() if e>0 else b""
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e, ed
def walk_sum_last(ed):
    pos=0; blks=[]
    while pos < len(ed):
        tag=ed[pos]
        if tag==0xFF: break
        elif tag==0x00:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; blks.append(("RAW",ds)); pos+=5+ds
        elif tag==0x01:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; f1=struct.unpack_from('<H',ed,pos+7)[0]
            blks.append(("COMP",ds)); pos+=f1+10
        else: break
    s=sum(b[1] for b in blks)
    last=blks[-1][1] if blks else 0
    return len(blks), s, last, blks[:2]

print("=== L=256 full range ===")
L=256
for dist in [256,512,1024,4096,16384,65536,262144,1048576,4194304,8388608,12582912,16777216]:
    rng=random.Random(10000+dist); prefix=bytes(rng.randrange(256) for _ in range(dist))
    actual=prefix+prefix[:L]
    rng2=random.Random(20000+dist); baseline=prefix+bytes(rng2.randrange(256) for _ in range(L))
    ea,eda=enc_len(actual,f"a{dist}"); eb,edb=enc_len(baseline,f"b{dist}")
    g=eb-ea
    na,sa,la,_=walk_sum_last(eda)
    print(f"D={dist} ea={ea} eb={eb} gain={g} blocks_a={na} sum={sa} in={dist+L} last_ds={la} cross={dist>la}")
print("=== reseed 8M/12M/16M L=4096 ===")
L=4096
for dist in [8388608,12582912,16777216]:
    for seed in [10000+dist, 50000+dist, 90000+dist]:
        rng=random.Random(seed); prefix=bytes(rng.randrange(256) for _ in range(dist))
        actual=prefix+prefix[:L]
        rng2=random.Random(seed+999); baseline=prefix+bytes(rng2.randrange(256) for _ in range(L))
        ea,_=enc_len(actual,f"r{dist}_{seed}"); eb,_=enc_len(baseline,f"rb{dist}_{seed}")
        print(f"D={dist} seed={seed} ea={ea} eb={eb} gain={eb-ea}")
