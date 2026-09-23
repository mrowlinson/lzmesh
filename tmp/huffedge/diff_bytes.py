import os
from mut import parse_file,walk_headers
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
def setb(buf,base,start,nbits,val):
    for i in range(nbits):
        bit=(val>>i)&1
        ab=base+((start+i)//8); b=(start+i)%8
        if bit: buf[ab]|=(1<<b)
        else: buf[ab]&=~(1<<b)&0xFF
src=os.path.join(d,"a4_5000.lzmesh")
b0,blks=parse_file(src); blk=blks[0]
recs,_=walk_headers(b0,blk)
lb=blk["pos"]+blk["bo"]+blk["starts"][0]
for r in recs:
    sub=r["sub"]; s0=r["lane0_start"]
    for name,start,nbits,val in [(f"{sub}_meta0",s0,33,0),(f"{sub}_bmp0",s0+33,32,0)]:
        bb=bytearray(b0)
        setb(bb,lb,start,nbits,val)
        diffs=[(i,b0[i],bb[i]) for i in range(len(b0)) if b0[i]!=bb[i]]
        print(f"{name} s={start} n={nbits} diffs={len(diffs)}: {diffs[:8]}")
# empty main 4-bit
r0=recs[0]
lane_bases=[blk["pos"]+blk["bo"]+blk["starts"][i] for i in range(8)]
bb=bytearray(b0)
for rec in r0["lenrecs"]:
    if rec["val"]==2:
        base=lane_bases[rec["lane"]]
        ab=base+(rec["start"]//8); bit=rec["start"]%8
        bb[ab]^=(1<<bit)
diffs=[(i,b0[i],bb[i]) for i in range(len(b0)) if b0[i]!=bb[i]]
print("lit_empty_4bit",diffs)
# canon swaps
for pair,tag in [([0,1],"swap01"),([1,5],"swap15")]:
    bb=bytearray(b0)
    for idx in pair:
        rec=r0["lenrecs"][idx]
        base=lane_bases[rec["lane"]]
        ab=base+(rec["start"]//8); bit=rec["start"]%8
        bb[ab]^=(1<<bit)
    diffs=[(i,b0[i],bb[i]) for i in range(len(b0)) if b0[i]!=bb[i]]
    print(tag,diffs)
