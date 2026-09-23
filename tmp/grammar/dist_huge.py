#!/usr/bin/env python3
"""dist_huge.py — D=1M,16M with 10k copy."""
import os, subprocess, struct, math, random
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
def hyp(d):
    v=d+7; sb=math.floor(math.log2(v))-3; low=v&7; sym=(sb<<3)|low; full=v>>3; suf=full&((1<<sb)-1) if sb>0 else 0
    return sb,low,sym,full,suf
for D in [1000000,16777216]:
    L=10000
    random.seed(1000+D)
    prefix=bytes(random.randrange(256) for _ in range(D))
    payload=prefix+prefix[:L]
    open(os.path.join(G,'_dh_in.bin'),'wb').write(payload)
    out=os.path.join(G,'_dh_out.lz')
    p=subprocess.run([os.path.join(G,'mesh_enc'),'e05',os.path.join(G,'_dh_in.bin'),out],capture_output=True,text=True)
    print(f'D={D} {p.stdout.strip()}')
    data=open(out,'rb').read()
    sb,low,sym,full,suf=hyp(D)
    print(f' hyp sym=0x{sym:02x} sb={sb} low={low} full={full} suf={suf}')
    pos=0; bi=0
    while pos<len(data):
        tag=data[pos]
        if tag==0xFF: print(f' END @{pos}'); break
        if tag==0x00:
            (ds,)=struct.unpack_from('<I',data,pos+1); print(f' b{bi} RAW ds={ds}'); pos+=5+ds; bi+=1
        elif tag==0x01:
            (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
            (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,pos+fo)
            modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
            bytereg=data[pos+9:pos+bo]; bitreg=data[pos+bo:pos+fo]
            cur=0; dists=None
            for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
                m=modes[i]
                if m==0:
                    v=bytereg[cur:cur+c]; cur+=c
                    if nm=="dist": dists=v
                elif m==1:
                    if c==0:
                        if nm=="dist": dists=b""
                    else:
                        if nm=="dist": dists=bytereg[cur:cur+1]*c
                        cur+=1
                else:
                    if nm=="dist": dists=None
            obs=list(dists) if dists else []
            hit="HIT" if sym in obs else ""
            print(f' b{bi} COMP ds={ds} modes={modes} tok_c={tok_c} dist_c={dist_c} lit_c={lit_c} bitlen={len(bitreg)} obs={[hex(b) for b in obs[:6]]} {hit}')
            if bitreg and len(bitreg)<=24:
                print(f'  bit={bitreg.hex(" ")}')
            elif bitreg:
                ib=bitreg[-1]>>3; isize=max(4,(7*ib+12)//8)
                print(f'  bitlen={len(bitreg)} ib={ib} payload={len(bitreg)-isize} head={bitreg[:12].hex(" ")} tail={bitreg[-8:].hex(" ")}')
            pos+=fo+10; bi+=1
        else: print(' BAD'); break
    print()
