#!/usr/bin/env python3
"""hunt_xblock.py — find two-COMP streams with second-block rep use."""
import os, subprocess, struct, random
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload):
    open(os.path.join(G,'_xb_in.bin'),'wb').write(payload)
    out=os.path.join(G,'_xb_out.lz')
    p=subprocess.run([ENC,'e05',os.path.join(G,'_xb_in.bin'),out],capture_output=True,text=True)
    return open(out,'rb').read()

def parse_blocks(data):
    pos=0; out=[]
    while pos<len(data):
        tag=data[pos]
        if tag==0xFF: break
        if tag==0x00:
            (ds,)=struct.unpack_from('<I',data,pos+1); out.append(('RAW',ds)); pos+=5+ds
        elif tag==0x01:
            (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
            (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,pos+fo)
            modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
            bytereg=data[pos+9:pos+bo]
            cur=0; parts={}
            for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
                m=modes[i]
                if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
                elif m==1: parts[nm]=b"" if c==0 else bytereg[cur:cur+1]; cur+=0 if c==0 else 1
                else: parts[nm]=None
            toks = parts['tok']*tok_c if modes[1]==1 and parts['tok'] else parts['tok']
            out.append(('COMP',ds,modes,tok_c,len_c,lit_c,dist_c,toks,parts['len'],parts['dist'],fo-bo))
            pos+=fo+10
        else: break
    return out

random.seed(31337)
# try prefix 20-40k random + copy 5-20k
for (pre,cplen) in [(20000,5000),(20000,10000),(30000,10000),(30000,20000),(40000,15000)]:
    prefix=bytes(random.randrange(256) for _ in range(pre))
    payload=prefix+prefix[:cplen]
    data=enc(payload)
    blocks=parse_blocks(data)
    ncomp=sum(1 for b in blocks if b[0]=='COMP')
    print(f'pre={pre} cp={cplen} in={len(payload)} enc={len(data)} blocks={len(blocks)} comp={ncomp}')
    for bi,b in enumerate(blocks):
        if b[0]=='RAW': print(f'  b{bi} RAW ds={b[1]}')
        else:
            (_,ds,modes,tok_c,len_c,lit_c,dist_c,toks,ln,di,bitlen)=b
            tokstr=toks.hex(' ')[:80] if toks else '<H>'
            print(f'  b{bi} COMP ds={ds} modes={modes} tok_c={tok_c} dist_c={dist_c} lit_c={lit_c} bitlen={bitlen} toks={tokstr}')
            if toks and len(toks)<=6:
                for i,t in enumerate(toks):
                    ls=(t>>6)&3; new=(t>>5)&1
                    print(f'    tok{i}=0x{t:02x} lit={ls} {"NEW" if new else "REP"+str((t>>3)&3)} short={t&0x1f if new else t&7}')
    print()
