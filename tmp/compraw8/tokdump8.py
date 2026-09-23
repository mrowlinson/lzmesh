#!/usr/bin/env python3
"""tokdump8: parse RAW byte_region (lit/tok/len) for miss cells. All modes RAW, bs=0."""
import os, struct, random
BASE="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw8"
WORK=os.path.join(BASE,"work")
TOTAL,P=8192,2000
def gen(seed,S):
    import random
    rng=random.Random(seed)
    d=bytearray(rng.getrandbits(8) for _ in range(TOTAL))
    d[P:P+S]=b"A"*S
    return bytes(d)
def sea(seed,i):
    rng=random.Random(seed)
    b=bytes(rng.getrandbits(8) for _ in range(max(i+1,TOTAL)))
    return b[i]
def dump(seed,S):
    p=os.path.join(WORK,f"s{seed}_S{S}.e05.lz")
    b=open(p,"rb").read()
    dec=struct.unpack_from("<I",b,1)[0]
    bit,fo=struct.unpack_from("<HH",b,5)
    fl,tok,ln,lit,dis=struct.unpack_from("<HHHHH",b,fo)
    br=b[9:bit]
    assert len(br)==lit+tok+ln+dis, (len(br),lit,tok,ln,dis)
    lits=br[0:lit]; toks=br[lit:lit+tok]; lens=br[lit+tok:lit+tok+ln]
    # decode tokens per S3.9
    out=[]
    for t in toks:
        ls=(t>>6)&3; nd=(t>>5)&1
        if nd: ll=t&31; lim=31
        else: ri=(t>>3)&3; ll=t&7; lim=7
        out.append(f"{t:02x}(ls{ls} nd{nd} {'ll'+str(ll) if nd else 'r'+str(ri)+'l'+str(ll)}{' ESC' if ll==lim else ''})")
    return {"S":S,"n":len(b),"tok":tok,"ln":ln,"lit":lit,"toks":out,"lens":lens.hex(),"lits_tail":lits[-8:].hex() if lit>=8 else lits.hex(),"lits_head":lits[:8].hex()}
o=open(os.path.join(BASE,"TOKDUMP.log"),"w")
def w(s): o.write(s+"\n"); print(s)
w("s301 sea@[2046..2052]: "+" ".join(f"{i}={sea(301,i):02x}" for i in range(2046,2053)))
w("s302 sea@[2040..2068]: "+" ".join(f"{i}={sea(302,i):02x}" for i in [2042,2043,2044,2045,2052,2053,2054,2055,2062,2063,2064,2065]))
for seed,SSs in [(301,[46,48,50]),(302,[42,44,46]),(302,[52,54,56]),(302,[62,64,66])]:
    w(f"== s{seed} ==")
    for S in SSs:
        d=dump(seed,S)
        w(f"S{S}: n{d['n']} tok{d['tok']} ln{d['ln']} lit{d['lit']} toks={' '.join(d['toks'])} lens={d['lens']} lit_tail={d['lits_tail']}")
o.close()
