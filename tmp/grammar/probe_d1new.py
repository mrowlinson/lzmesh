#!/usr/bin/env python3
"""probe_d1new.py — force new D=1 via 4-new eviction + Z run."""
import os, subprocess, struct
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
# 4 distinct periods (D10,11,12,13) then Z run (D1, evicted, must be new)
p10=bytes(65+i%26 for i in range(10))*30
p11=bytes(65+i%26 for i in range(11))*30
p12=bytes(65+i%26 for i in range(12))*30
p13=bytes(65+i%26 for i in range(13))*30
zrun=b"Z"*200
payload=p10+p11+p12+p13+zrun
open(os.path.join(G,'_d1n.bin'),'wb').write(payload)
subprocess.run([os.path.join(G,'mesh_enc'),'e05',os.path.join(G,'_d1n.bin'),os.path.join(G,'_d1n.lz')])
data=open(os.path.join(G,'_d1n.lz'),'rb').read()
print(f'in={len(payload)} enc={len(data)}')
pos=0; bi=0
while pos<len(data):
    tag=data[pos]
    if tag==0xFF: print('END'); break
    if tag==0x00:
        (ds,)=struct.unpack_from('<I',data,pos+1); print(f'b{bi} RAW ds={ds}'); pos+=5+ds; bi+=1
    else:
        (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
        (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,pos+fo)
        modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
        print(f'b{bi} COMP ds={ds} modes={modes} tok_c={tok_c} len_c={len_c} lit_c={lit_c} dist_c={dist_c} bitlen={fo-bo}')
        bytereg=data[pos+9:pos+bo]
        cur=0
        for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
            m=modes[i]
            if m==0: v=bytereg[cur:cur+c]; cur+=c; print(f' {nm} RAW len={len(v)} head={v[:32].hex(" ") if len(v)>0 else ""}')
            elif m==1:
                if c==0: print(f' {nm} REPEAT empty')
                else: print(f' {nm} REPEAT val={bytereg[cur:cur+1].hex(" ")} x{c}'); cur+=1
            else: print(f' {nm} HUFF')
        # toks detail if readable
        if modes[1]!=2:
            # reconstruct toks
            bytereg2=data[pos+9:pos+bo]
            # find tok bytes (after lit)
            c2=0
            # lit consumption
            if modes[0]==0: c2+=lit_c
            elif modes[0]==1 and lit_c>0: c2+=1
            if modes[1]==0: toks=bytereg2[c2:c2+tok_c]
            else: toks=bytereg2[c2:c2+1]*tok_c if tok_c>0 else b""
            for i,t in enumerate(toks):
                print(f'  tok{i}=0x{t:02x} lit={(t>>6)&3} {"NEW" if (t>>5)&1 else "REP"+str((t>>3)&3)}')
        pos+=fo+10; bi+=1
