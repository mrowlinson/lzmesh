import os,subprocess
from mut import parse_file,walk_headers,kraft_sum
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
def diff(bb):
    return [(i,b0[i],bb[i]) for i in range(len(b0)) if b0[i]!=bb[i]]
# meta over/under/under2 for each
for r in recs:
    sub=r["sub"]; s0=r["lane0_start"]; meta=r["meta"]
    # over: first 0->1
    for idx,v in enumerate(meta):
        if v==0:
            bb=bytearray(b0); setb(bb,lb,s0+idx*3,3,1)
            print(f"{sub} OVER idx{idx} 0->1 {diff(bb)}")
            break
    for idx,v in enumerate(meta):
        if v==1:
            bb=bytearray(b0); setb(bb,lb,s0+idx*3,3,0)
            print(f"{sub} UNDER idx{idx} 1->0 {diff(bb)}")
            break
    for idx,v in enumerate(meta):
        if v==1:
            bb=bytearray(b0); setb(bb,lb,s0+idx*3,3,2)
            print(f"{sub} UNDER2 idx{idx} 1->2 {diff(bb)}")
            break
