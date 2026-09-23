#!/usr/bin/env python3
# find 2 zero-dcpos, 2 single1-dc0, details. own code.
import re, glob, os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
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
binfo={}
for ef in glob.glob(D+"/vec_*.enc"):
    fn=os.path.basename(ef); enc=open(ef,"rb").read()
    for bpos,v in blocks_of(enc).items(): binfo[(fn,bpos)]=v
print("=== ZERO with dc>0 (expect 2) ===")
print("=== SINGLE1 with dc=0 (expect 2) ===")
for line in open(D+"/fliptest.log"):
    if not line.startswith("LANE"): continue
    m=re.match(r"LANE (\S+) blk@(\d+) lane(\d+) len=(\d+) off=\d+ orig=([0-9a-f]+) ib=\d+ pat=(\S+) k=(\d+|None) contig=(\S+) pad=(.*)", line.strip())
    if not m: continue
    fn,blk,lane,ln,orig,pat,k,contig,pad=m.groups()
    blk=int(blk); ln=int(ln); orig=int(orig,16)
    if contig!="True" or k=="None": continue
    k=int(k)
    if k==8 or k==0: continue
    padval=orig>>k
    info=binfo.get((fn,blk)); dc=info[7] if info else -1
    flags=info[3] if info else 0
    H=sum(1 for mm in [flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7] if mm==2) if info else -1
    if padval==0 and dc>0:
        print(f"ZERO-dcpos {line.strip()} dc={dc} H={H} flags={flags:04x} info={info}")
    if padval==1 and dc==0:
        print(f"SINGLE1-dc0 {line.strip()} dc={dc} H={H} flags={flags:04x} info={info}")
print("=== FULL lanes: list all for context (dc0 vs pos) ===")
for line in open(D+"/fliptest.log"):
    if "FULL(no pad)" in line:
        m=re.match(r"LANE (\S+) blk@(\d+) lane(\d+)", line.strip())
        fn,blk,lane=m.groups(); blk=int(blk)
        info=binfo.get((fn,blk)); dc=info[7] if info else -1
        # print only dc0 FULL? all?
        pass
# also: for dc=0 blocks, list all lanes pad status
print("=== ALL dc=0 blocks lanes ===")
seen=set()
for line in open(D+"/fliptest.log"):
    if not line.startswith("LANE"): continue
    m=re.match(r"LANE (\S+) blk@(\d+) lane(\d+) len=(\d+) off=\d+ orig=([0-9a-f]+) ib=\d+ pat=(\S+) k=(\d+|None) contig=(\S+) pad=(.*)", line.strip())
    fn,blk,lane,ln,orig,pat,k,contig,pad=m.groups()
    blk=int(blk)
    info=binfo.get((fn,blk))
    if not info or info[7]!=0: continue
    print(f"{fn} blk@{blk} lane{lane} {line.strip().split(' ',4)[-1]} H={sum(1 for mm in [info[3]&7,(info[3]>>3)&7,(info[3]>>6)&7,(info[3]>>9)&7] if mm==2)} tc={info[4]} lc={info[5]} litc={info[6]} dc={info[7]}")
