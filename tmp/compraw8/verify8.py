#!/usr/bin/env python3
"""verify8: run-bytes fixed across S; RAW payload identity; COMP single-block; determinism 3x."""
import os, struct, random, subprocess, hashlib
BASE="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw8"
WORK=os.path.join(BASE,"work")
ENC=os.path.join(BASE,"compraw8_enc")
TOTAL,P=8192,2000
def gen(seed,S):
    rng=random.Random(seed)
    d=bytearray(rng.getrandbits(8) for _ in range(TOTAL))
    d[P:P+S]=b"A"*S
    return bytes(d)
o=open(os.path.join(BASE,"VERIFY.log"),"w")
def w(s): o.write(s+"\n"); print(s)
# 1. run bytes fixed across S (s302)
w("1. s302 bytes4469-4473 across S:")
for S in [40,42,44,46,52,54,56,62,64,66]:
    d=gen(302,S)
    w(f"  S{S}: {d[4469:4473].hex()} run3={d[4469]==d[4470]==d[4471]}")
# 4. RAW identity all 15
w("2. RAW payload identity (15 cells):")
ok=0
for seed in [300,301,302]:
    for S in [30,32,34,36,38]:
        ib=os.path.join(WORK,f"s{seed}_S{S}.bin"); inp=open(ib,"rb").read()
        for a in ["e05","e01"]:
            lz=open(os.path.join(WORK,f"s{seed}_S{S}.{a}.lz"),"rb").read()
            tag=lz[0]; dec=struct.unpack_from("<I",lz,1)[0]
            data=lz[5:5+dec]; end=lz[5+dec]
            match = (tag==0 and dec==8192 and len(lz)==8198 and data==inp and end==0xFF)
            ok+=match
            if not match: w(f"  FAIL s{seed}/S{S}/{a} tag{tag:02x} dec{dec} n{len(lz)} end{end:02x}")
w(f"  RAW identity {ok}/30 (15 cells x2 algos)")
# 5. COMP single-block all 48
w("3. COMP single-block+END (48 cells x2):")
ok=0; tot=0
for seed in [300,301,302]:
    for S in [40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70]:
        for a in ["e05","e01"]:
            tot+=1
            lz=open(os.path.join(WORK,f"s{seed}_S{S}.{a}.lz"),"rb").read()
            if lz[0]!=1: w(f"  FAIL s{seed}/S{S}/{a} tag{lz[0]:02x}"); continue
            dec=struct.unpack_from("<I",lz,1)[0]
            bit,fo=struct.unpack_from("<HH",lz,5)
            blk=fo+10
            if dec==8192 and blk+1==len(lz) and lz[blk]==0xFF: ok+=1
            else: w(f"  FAIL s{seed}/S{S}/{a} dec{dec} blk{blk} n{len(lz)}")
w(f"  COMP single-block {ok}/{tot}")
# 2. determinism 3x on 4 misses + 2 hits (e05)
w("4. determinism 3x (sha8):")
def sha(p):
    import hashlib
    return hashlib.sha256(open(p,"rb").read()).hexdigest()[:8]
for seed,S in [(301,48),(302,44),(302,54),(302,64),(300,44),(302,46)]:
    ib=os.path.join(WORK,f"s{seed}_S{S}.bin")
    hs=[]
    for i in range(3):
        op=os.path.join(WORK,f"det_{seed}_{S}_{i}.lz")
        r=subprocess.run([ENC,"e05",ib,op],capture_output=True,text=True)
        hs.append(sha(op)+"/"+str(os.path.getsize(op)))
    w(f"  s{seed}/S{S}: {hs} stable={len(set(hs))==1}")
o.close()
