#!/usr/bin/env python3
"""window v3: missing points only, logged to file — own code"""
import subprocess, os, random, struct, time, sys
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
def enc_len(data, tag):
    inp=f"{T}/_w3_{tag}_in.bin"; out=f"{T}/_w3_{tag}_out.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    ed=open(out,"rb").read() if e>0 else b""
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e, ed
def walk_last(ed):
    pos=0; blks=[]
    while pos < len(ed):
        tag=ed[pos]
        if tag==0xFF: break
        elif tag==0x00:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; blks.append(ds); pos+=5+ds
        elif tag==0x01:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; f1=struct.unpack_from('<H',ed,pos+7)[0]
            blks.append(ds); pos+=f1+10
        else: break
    return len(blks), sum(blks), (blks[-1] if blks else 0)
log=open(f"{D}/window3.log","w", buffering=1)
def emit(s):
    print(s, flush=True); log.write(s+"\n")
emit("=== L=256 D=12M,16M ===")
for dist in [12582912,16777216]:
    L=256
    rng=random.Random(10000+dist); t0=time.time(); prefix=bytes(rng.randrange(256) for _ in range(dist))
    actual=prefix+prefix[:L]
    rng2=random.Random(20000+dist); baseline=prefix+bytes(rng2.randrange(256) for _ in range(L))
    emit(f"D={dist} gen_s={time.time()-t0:.1f}")
    ea,eda=enc_len(actual,f"a{dist}"); eb,edb=enc_len(baseline,f"b{dist}")
    na,sa,la=walk_last(eda)
    emit(f"D={dist} L={L} ea={ea} eb={eb} gain={eb-ea} blocks_a={na} last_ds={la} cross={dist>la}")
emit("=== reseed L=4096 4M/8M/12M/16M ===")
for dist in [4194304,8388608,12582912,16777216]:
    L=4096
    for seed in [10000+dist, 777000+dist]:
        rng=random.Random(seed); t0=time.time(); prefix=bytes(rng.randrange(256) for _ in range(dist))
        actual=prefix+prefix[:L]
        rng2=random.Random(seed+999); baseline=prefix+bytes(rng2.randrange(256) for _ in range(L))
        ea,_=enc_len(actual,f"r{dist}_{seed}"); eb,_=enc_len(baseline,f"rb{dist}_{seed}")
        emit(f"D={dist} seed={seed} L={L} ea={ea} eb={eb} gain={eb-ea} gen_s={time.time()-t0:.1f}")
log.close()
emit("done v3")
