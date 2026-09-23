#!/usr/bin/env python3
"""R19 VIS v5: gate-feature scan (ARCH-VIS leg). Reconstruct vis3 s36
mutants (no encodes); features = h1 slots heads 0..8 + parities +
coll-count + byte sums; seek single-bit separator of oracle take 8/9
(base o=9 + 64 mutants o=8). Out: r19work/vis5.log"""
import glob
PORT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r19work"
R18=PORT+"/results/encbatt-r18"; C1=0x995D97CB4C1DB100
def h1(d,p,hb):
    w=0
    for i in range(7): w|=d[p+i]<<(8*i)
    return ((w*C1)&0xFFFFFFFFFFFFFFFF)>>(64-hb)
def main():
    import os; os.makedirs(WORK,exist_ok=True)
    f=glob.glob("%s/shard*/vectors/s36-n48-period-0xe01.bin"%R18)[0]
    base=open(f,"rb").read(); n=len(base); hb=10; p=8
    tmpl=bytearray(base[:p])
    rows=[]
    rows.append(("base",bytes(base),9))
    for pos in range(p):
        for xv in (1,2,4,8,0x10,0x20,0x40,0x80):
            t=bytearray(tmpl); t[pos]^=xv
            if t[pos]==0: continue
            rows.append(("p%dx%02x"%(pos,xv),bytes((bytes(t)*(n//p+1))[:n]),8))
    log=open(WORK+"/vis5.log","w")
    log.write("N=%d base-o=9 rest-o=8\n"%len(rows))
    feats={}
    for tag,d,take in rows:
        s=[h1(d,i,hb) for i in range(p+1)]
        F={}
        for i in range(p+1): F["slot%d"%i]=s[i]; F["par%d"%i]=s[i]&1
        F["colln"]=sum(1 for i in range(1,p) if s[i]==s[p])
        F["sum8"]=sum(d[0:8])&0xFF; F["sum8b0"]=sum(d[0:8])&1
        F["xor8"]=0
        for b in d[0:8]: F["xor8"]^=b
        feats[tag]=(take,F)
    names=sorted(next(iter(feats.values()))[1].keys())
    log.write("--- single-feature separators (base value vs all-mutant exclusion) ---\n")
    nsep=0
    for fn in names:
        bv=feats["base"][1][fn]
        excl=all(F[fn]!=bv for _,F in feats.values() if _!="base")
        if excl:
            nsep+=1
            log.write("SEP %s base=%s (all 64 mutants differ)\n"%(fn,bv))
    log.write("separators=%d\n"%nsep)
    # parity-class check: base parity vs mutant parity distribution
    log.write("--- parity details ---\n")
    for i in range(p+1):
        b=feats["base"][1]["par%d"%i]
        m1=sum(1 for t,(tk,F) in feats.items() if t!="base" and F["par%d"%i]==1)
        log.write("par%d: base=%d mutants-ones=%d/64\n"%(i,b,m1))
    log.close(); print(open(WORK+"/vis5.log").read())
if __name__=="__main__": main()
