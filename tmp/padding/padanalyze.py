#!/usr/bin/env python3
# analyze padNZ pattern: single-1-at-lowest vs arbitrary. own code.
import re, glob, os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
# need dc per block: parse walk again
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def u16le(b,o): return b[o]|(b[o+1]<<8)
def blocks_of(enc):
    pos=0; n=len(enc); out={}
    while pos<n:
        tag=enc[pos]
        if tag==0xFF: break
        elif tag==0x00:
            ds=u32le(enc,pos+1); pos+=5+ds
        elif tag==0x01:
            ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
            fp=pos+fo; flags=u16le(enc,fp); tc=u16le(enc,fp+2); lc=u16le(enc,fp+4); litc=u16le(enc,fp+6); dc=u16le(enc,fp+8)
            out[pos]=(ds,bo,fo,flags,tc,lc,litc,dc); pos+=fo+10
        else: break
    return out
# load block info
binfo={} # (file,blk)->(flags,tc,lc,litc,dc)
for ef in glob.glob(D+"/vec_*.enc"):
    fn=os.path.basename(ef); enc=open(ef,"rb").read()
    for bpos,v in blocks_of(enc).items():
        binfo[(fn,bpos)]=v
from collections import Counter
c_padval=Counter(); c_by_k=Counter()
single1=0; multi=0; top1=0
# per dc
nz_dc0=0; nz_dcpos=0; zero_dc0=0; zero_dcpos=0; full_dc0=0; full_dcpos=0
single1_dc0=0; single1_dcpos=0
# list multi (not single1) for inspection
multis=[]
for line in open(D+"/fliptest.log"):
    if not line.startswith("LANE"): continue
    # LANE file blk@X laneL len=N off=O orig=VV ib=I pat=PP.. k=K contig=True pad=...
    m=re.match(r"LANE (\S+) blk@(\d+) lane(\d+) len=(\d+) off=\d+ orig=([0-9a-f]+) ib=\d+ pat=(\S+) k=(\d+|None) contig=(\S+) pad=(.*)", line.strip())
    if not m: continue
    fn,blk,lane,ln,orig,pat,k,contig,pad=m.groups()
    blk=int(blk); ln=int(ln); orig=int(orig,16)
    if contig!="True": continue
    if k=="None": continue
    k=int(k)
    if k==8 or k==0: 
        # full/extra: record dc
        info=binfo.get((fn,blk))
        dc=info[7] if info else -1
        if k==8:
            if dc==0: full_dc0+=1
            else: full_dcpos+=1
        continue
    # k=1..7
    padval=orig>>k
    info=binfo.get((fn,blk))
    dc=info[7] if info else -1
    flags=info[3] if info else 0
    H=sum(1 for mm in [flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7] if mm==2) if info else -1
    if padval==0:
        c_padval["ZERO"]+=1
        if dc==0: zero_dc0+=1
        else: zero_dcpos+=1
    elif padval==1:
        single1+=1; c_padval[f"k{k}=1"]+=1
        if dc==0: single1_dc0+=1
        else: single1_dcpos+=1
    else:
        multi+=1; c_padval[f"k{k}={padval}"]+=1
        multis.append((fn,blk,lane,ln,orig,k,padval,dc,H,pat))
print("padZERO=78 expected, got ZERO count:", c_padval["ZERO"])
print("single1 (padval==1):", single1)
print("multi (padval>1):", multi)
print("dist:", dict(c_padval))
print(f"NZ dc0: single1={single1_dc0} ; dc>0: single1={single1_dcpos}")
print(f"ZERO dc0={zero_dc0} dc>0={zero_dcpos} FULL dc0={full_dc0} dc>0={full_dcpos} NZ_multi_dc? see below")
print(f"total NZ single1+multi = {single1+multi} (expect 362)")
# multis detail
print("=== MULTI (padval>1) lanes (not single-1) ===")
for fn,blk,lane,ln,orig,k,padval,dc,H,pat in multis:
    print(f"{fn} blk@{blk} lane{lane} len={ln} orig={orig:02x} k={k} padval={padval} (padbits={padval:08b}) dc={dc} H={H} pat={pat}")
# also check: for single1, what is orig low? just to confirm pattern orig = lowdata | (1<<k)
# lowdata = orig & ((1<<k)-1)
# print few
print("=== SINGLE1 sample ===")
n=0
for line in open(D+"/fliptest.log"):
    if "pad=NZ" in line and n<10:
        print(line.strip()); n+=1
