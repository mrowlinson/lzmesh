#!/usr/bin/env python3
"""window sweep D=256..16M, L=4096 — own code"""
import subprocess, os, random, struct, time
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
os.makedirs(T, exist_ok=True)
L=4096
DS=[256,512,1024,2048,4096,8192,16384,32768,65536,131072,262144,524288,1048576,2097152,4194304,8388608,12582912,16777216]
def enc_file(data, tag):
    inp=f"{T}/_w_{tag}_in.bin"; out=f"{T}/_w_{tag}_out.bin"
    open(inp,"wb").write(data)
    t0=time.time()
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    dt=time.time()-t0
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    ed=open(out,"rb").read() if e>0 else b""
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e, ed, dt
def walk_blocks(ed):
    pos=0; blks=[]
    while pos < len(ed):
        tag=ed[pos]
        if tag==0xFF: break
        elif tag==0x00:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; blks.append(("RAW",ds)); pos+=5+ds
        elif tag==0x01:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; f1=struct.unpack_from('<H',ed,pos+7)[0]
            blks.append(("COMP",ds,f1+10)); pos+=f1+10
        else: blks.append(("BAD",tag)); break
    return blks

log=open(f"{D}/window.log","w")
log.write(f"L={L} DS={DS}\n")
print(f"L={L} n={len(DS)}")
for dist in DS:
    print(f"D={dist} ...", flush=True)
    # prefix random256 length dist, seed fixed per dist? Use seed=dist for variety but deterministic.
    rng=random.Random(10000+dist)
    # To avoid regenerating huge random for each D from scratch (16M x 18 = 288M random numbers, slow),
    # generate incrementally? Simpler: generate per D, but 16M random = ~1 sec? Acceptable (total ~30 sec).
    t0=time.time()
    prefix=bytes(rng.randrange(256) for _ in range(dist))
    # match: copy first L bytes of prefix (distance = dist, since dest at offset dist, source at 0)
    copy_part=prefix[:L]
    actual=prefix+copy_part
    # baseline: prefix + independent random L
    rng2=random.Random(20000+dist)
    base_tail=bytes(rng2.randrange(256) for _ in range(L))
    baseline=prefix+base_tail
    gen_dt=time.time()-t0
    ea,eda,dt_a=enc_file(actual,f"a{dist}")
    eb,edb,dt_b=enc_file(baseline,f"b{dist}")
    gain=eb-ea
    wa=walk_blocks(eda); wb=walk_blocks(edb)
    # summarize blocks: count, types, ds list (first few + last)
    def blk_str(bl):
        if len(bl)<=6: return str(bl)
        return str(bl[:3]+[("...",)]+bl[-2:])
    log.write(f"D={dist} L={L} in_len={dist+L} ea={ea} eb={eb} gain={gain} gen_s={gen_dt:.1f} enc_s={dt_a:.1f}/{dt_b:.1f}\n")
    log.write(f"  blocks_a n={len(wa)} {blk_str(wa)}\n")
    log.write(f"  blocks_b n={len(wb)} {blk_str(wb)}\n")
    log.flush()
    print(f"  ea={ea} eb={eb} gain={gain} blocks_a={len(wa)} blocks_b={len(wb)}")
log.close()
print("done window")
