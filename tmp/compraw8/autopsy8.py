#!/usr/bin/env python3
"""autopsy8: full foot parse + input diff + 8-mer census for 4 size misses."""
import os, struct, random, hashlib
BASE="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw8"
WORK=os.path.join(BASE,"work")
TOTAL,P=8192,2000
MISSES=[(301,48,8184,8183),(302,44,8188,8192),(302,54,8178,8182),(302,64,8168,8172)]

def parse_lz(p):
    b=open(p,"rb").read()
    n=len(b); tag=b[0]
    if tag==0x00:
        dec=struct.unpack_from("<I",b,1)[0]
        return {"n":n,"tag":"00","dec":dec,"end":b[-1]}
    if tag==0x01:
        dec=struct.unpack_from("<I",b,1)[0]
        bit,fo=struct.unpack_from("<HH",b,5)
        fl,tok,ln,lit,dis=struct.unpack_from("<HHHHH",b,fo)
        blk=fo+10
        end=b[blk] if blk<n else -1
        return {"n":n,"tag":"01","dec":dec,"bit":bit,"fo":fo,"blk":blk,
                "fl":fl,"tok":tok,"ln":ln,"lit":lit,"dis":dis,
                "byr":bit-9,"bs":fo-bit,"end":end,"tail_ok":(blk+1==n and end==0xFF)}
    return {"n":n,"tag":"%02x"%tag}

def gen(seed,S):
    rng=random.Random(seed)
    d=bytearray(rng.getrandbits(8) for _ in range(TOTAL))
    d[P:P+S]=b"A"*S
    return bytes(d)

out=open(os.path.join(BASE,"AUTOPSY.log"),"w")
def w(s): out.write(s+"\n"); print(s)

w("== full foot misses vs neighbors (e05; e01 same, flip0) ==")
for seed,S,pred,meas in MISSES:
    w(f"-- s{seed}/S{S} pred{pred} meas{meas} delta{meas-pred:+d} --")
    for SS in [S-2,S,S+2]:
        if SS<30 or SS>70 or SS%2: continue
        f=parse_lz(os.path.join(WORK,f"s{seed}_S{SS}.e05.lz"))
        w(f"  S{SS:02d} n={f['n']} tok={f.get('tok')} ln={f.get('ln')} lit={f.get('lit')} dis={f.get('dis')} fl={f.get('fl',0):04x} byr={f.get('byr')} bs={f.get('bs')} bit={f.get('bit')} fo={f.get('fo')} tail={f.get('tail_ok')}")
    # input diff S-2 vs S (same seed): which positions differ?
    a=gen(seed,S-2); c=gen(seed,S)
    diffs=[i for i in range(TOTAL) if a[i]!=c[i]]
    w(f"  diff S{S-2}->S{S}: {len(diffs)} bytes @ {diffs[:8]}")
    for i in diffs[:4]:
        w(f"    pos{i}: S{S-2}={a[i]:02x} S{S}={c[i]:02x} ctx_a={a[max(0,i-4):i+5].hex()} ctx_c={c[max(0,i-4):i+5].hex()}")
    # diff S vs S+2
    e=gen(seed,S+2)
    diffs2=[i for i in range(TOTAL) if c[i]!=e[i]]
    w(f"  diff S{S}->S{S+2}: {len(diffs2)} bytes @ {diffs2[:8]}")

w("")
w("== 8-mer repeat census (len>=9 ext, both algos find these) ==")
def census(data, lo=0, hi=TOTAL):
    # map 8-mer -> positions; report pairs extended to maxlen>=9
    idx={}
    for i in range(lo,hi-7):
        m=data[i:i+8]
        idx.setdefault(m,[]).append(i)
    reps=[]
    for m,ps in idx.items():
        if len(ps)<2: continue
        # pairwise extend (cap: first few)
        for a in range(min(len(ps),4)):
            for b in range(a+1,min(len(ps),4)):
                p,q=ps[a],ps[b]
                # extend fwd
                L=8
                while p+L<TOTAL and q+L<TOTAL and data[p+L]==data[q+L]: L+=1
                # extend back
                bb=0
                while p-bb-1>=0 and q-bb-1>=0 and data[p-bb-1]==data[q-bb-1]: bb+=1
                if L+bb>=9:
                    reps.append((L+bb,p-bb,q-bb,q-p))
    reps.sort(key=lambda r:-r[0])
    return reps[:12]

for seed,S,pred,meas in MISSES:
    d=gen(seed,S)
    reps=census(d)
    w(f"s{seed}/S{S}: {len(reps)} 9+mers (top):")
    for L,p,q,dist in reps[:8]:
        w(f"  L{L} {p}->{q} d{dist} {d[p:p+8].hex()}")
    # neighbor S-2 census diff? check if top mers involve diff positions
    dn=gen(seed,S-2)
    repsn=census(dn)
    w(f"s{seed}/S{S-2} (hit): {len(repsn)} 9+mers top:")
    for L,p,q,dist in repsn[:5]:
        w(f"  L{L} {p}->{q} d{dist} {dn[p:p+8].hex()}")

out.close()
