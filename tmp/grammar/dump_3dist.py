#!/usr/bin/env python3
"""dump_3dist.py — bitstream for mixed-sb multi-distance block."""
import os, subprocess, struct
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
base10=b"ABCDEFGHIJ"
payload=base10*30 + b"XY"*50 + base10*10
open(os.path.join(G,'_3d.bin'),'wb').write(payload)
subprocess.run([os.path.join(G,'mesh_enc'),'e05',os.path.join(G,'_3d.bin'),os.path.join(G,'_3d.lz')])
data=open(os.path.join(G,'_3d.lz'),'rb').read()
print('len',len(data))
pos=0
while pos<len(data):
    tag=data[pos]
    if tag==0xFF: print('END'); break
    (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
    print(f'COMP ds={ds} bo={bo} fo={fo} bitlen={fo-bo}')
    print(' bit',data[pos+bo:pos+fo].hex(' '))
    (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,pos+fo)
    print(f' flags=0x{flags:04x} tok={tok_c} len={len_c} lit={lit_c} dist={dist_c}')
    bytereg=data[pos+9:pos+bo]
    modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    cur=0
    for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
        m=modes[i]
        if m==0: v=bytereg[cur:cur+c]; cur+=c; print(f' {nm} RAW',v.hex(' ') if len(v)<64 else v[:32].hex(' '))
        elif m==1:
            if c==0: print(f' {nm} REPEAT empty')
            else: print(f' {nm} REPEAT',bytereg[cur:cur+1].hex(' ')); cur+=1
        else: print(f' {nm} HUFF')
    # decode index
    bitreg=data[pos+bo:pos+fo]
    if bitreg:
        ib=bitreg[-1]>>3
        isize=max(4,(7*ib+12)//8)
        print(f' index_bits={ib} isize={isize} payload={len(bitreg)-isize}')
        idx=bitreg[len(bitreg)-isize:]
        print(' index bytes',idx.hex(' '))
        # fields
        val=int.from_bytes(idx,'little')
        for i in range(7):
            f=(val>>(i*ib))&((1<<ib)-1) if ib>0 else 0
            print(f'  lane{i} len={f}')
    pos+=fo+10
