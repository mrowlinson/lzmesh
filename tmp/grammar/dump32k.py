#!/usr/bin/env python3
import os, subprocess, random, struct
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
random.seed(999)
def randbytes(n):
    return bytes(random.randrange(256) for _ in range(n))
prefix16384=randbytes(16384)
prefix=randbytes(32768); payload=prefix+prefix[:128]
open(os.path.join(G,'_d32k.bin'),'wb').write(payload)
subprocess.run([os.path.join(G,'mesh_enc'),'e05',os.path.join(G,'_d32k.bin'),os.path.join(G,'_d32k.lz')])
data=open(os.path.join(G,'_d32k.lz'),'rb').read()
print('enc len', len(data))
pos=0; bi=0
while pos<len(data):
    tag=data[pos]
    if tag==0xFF:
        print('END @',pos); break
    if tag==0x00:
        (ds,)=struct.unpack_from('<I',data,pos+1)
        print(f'block{bi} RAW ds={ds}')
        pos+=5+ds; bi+=1
    else:
        (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
        print(f'block{bi} COMP @{pos} ds={ds} bo={bo} fo={fo} total={fo+10}')
        h=data[pos:pos+9].hex(' ')
        print('  header',h)
        print('  bytereg len',bo-9,'head',data[pos+9:pos+bo][:48].hex(' '))
        print('  bitreg len',fo-bo,'val',data[pos+bo:pos+fo].hex(' '))
        print('  footer',data[pos+fo:pos+fo+10].hex(' '))
        (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,pos+fo)
        print(f'  flags=0x{flags:04x} tok={tok_c} len={len_c} lit={lit_c} dist={dist_c} modes={[(flags>>s)&7 for s in (0,3,6,9)]}')
        # dist bytes
        bytereg=data[pos+9:pos+bo]
        # consume to find dists
        modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
        cur=0
        for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
            m=modes[i]
            if m==0:
                v=bytereg[cur:cur+c]; cur+=c
                if nm in ("tok","dist"):
                    print(f'  {nm} RAW',v.hex(' '))
                elif nm=="len":
                    print(f'  len RAW len={len(v)} head',v[:32].hex(' '))
            elif m==1:
                if c==0: print(f'  {nm} REPEAT empty')
                else: print(f'  {nm} REPEAT val',bytereg[cur:cur+1].hex(' ')); cur+=1
            else: print(f'  {nm} HUFFMAN')
        pos+=fo+10; bi+=1
