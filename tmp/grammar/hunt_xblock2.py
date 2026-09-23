#!/usr/bin/env python3
"""hunt_xblock2.py — compressible prefix + copy for two COMP."""
import os, subprocess, struct
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")
def enc(payload):
    open(os.path.join(G,'_xb2_in.bin'),'wb').write(payload)
    out=os.path.join(G,'_xb2_out.lz')
    p=subprocess.run([ENC,'e05',os.path.join(G,'_xb2_in.bin'),out],capture_output=True,text=True)
    return open(out,'rb').read(), p.stdout.strip()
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
            out.append(('COMP',ds,modes,tok_c,len_c,lit_c,dist_c,toks))
            pos+=fo+10
        else: break
    return out

text=(b"The quick brown fox jumps over the lazy dog. "*2000)
for (prelen,cplen) in [(45000,10000),(60000,15000),(30000,20000)]:
    prefix=text[:prelen]
    payload=prefix+prefix[:cplen]
    data,info=enc(payload)
    blocks=parse_blocks(data)
    ncomp=sum(1 for b in blocks if b[0]=='COMP')
    print(f'pre={prelen} cp={cplen} in={len(payload)} enc={len(data)} blocks={len(blocks)} comp={ncomp} {info}')
    for bi,b in enumerate(blocks):
        if b[0]=='RAW': print(f'  b{bi} RAW ds={b[1]}')
        else:
            (_,ds,modes,tok_c,len_c,lit_c,dist_c,toks)=b
            print(f'  b{bi} COMP ds={ds} modes={modes} tok_c={tok_c} dist_c={dist_c} lit_c={lit_c} toks={toks.hex(" ")[:100] if toks else "<H>"}')
            if toks and len(toks)<=10:
                for i,t in enumerate(toks):
                    print(f'    tok{i}=0x{t:02x} lit={(t>>6)&3} {"NEW" if (t>>5)&1 else "REP"+str((t>>3)&3)}')
    print()
# also try period1000 long
for N in [80000,120000]:
    base=bytes((65+i%26) for i in range(1000))
    payload=(base*(N//1000+1))[:N]
    data,info=enc(payload)
    blocks=parse_blocks(data)
    print(f'period1000 N={N} enc={len(data)} blocks={len(blocks)} {[b[0] for b in blocks]}')
    for bi,b in enumerate(blocks):
        if b[0]=='COMP':
            print(f'  b{bi} ds={b[1]} modes={b[2]} tok_c={b[3]} dist_c={b[5]} toks={b[7].hex(" ")[:60] if b[7] else "<H>"}')
    print()
