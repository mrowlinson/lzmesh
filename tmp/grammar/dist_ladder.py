#!/usr/bin/env python3
"""dist_ladder.py — crafted distances via random prefix + copy.
For D in list, payload = urandom(D) + prefix[0:L] (L=64).
Expect single new-distance match at distance D (if encoder picks it).
Record observed symbol vs hypothesized, bitstream payload bytes.
"""
import os, struct, subprocess, math, random
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload):
    open(os.path.join(G,"_dl_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_dl_out.lz")
    p=subprocess.run([ENC,"e05",os.path.join(G,"_dl_in.bin"),out],capture_output=True,text=True)
    return open(out,'rb').read(), p.stdout.strip()

def parse1(data):
    (ds,)=struct.unpack_from('<I',data,1); (bo,)=struct.unpack_from('<H',data,5); (fo,)=struct.unpack_from('<H',data,7)
    (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,fo)
    modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    bytereg=data[9:bo]; bitreg=data[bo:fo]
    cur=0; parts={}
    for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
        m=modes[i]
        if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
        elif m==1: parts[nm]=b"" if c==0 else bytereg[cur:cur+1]; cur+=0 if c==0 else 1
        else: parts[nm]=None
    toks = parts['tok']*tok_c if modes[1]==1 and parts['tok'] else parts['tok']
    lens = parts['len']*len_c if modes[2]==1 and parts['len'] else parts['len']
    dists = parts['dist']*dist_c if modes[3]==1 and parts['dist'] else parts['dist']
    return ds,modes,tok_c,len_c,lit_c,dist_c,toks,lens,dists,bitreg

def hyp(d):
    v=d+7; sb=math.floor(math.log2(v))-3; low=v&7; sym=(sb<<3)|low
    full=v>>3  # sb+1 bits incl leading 1
    suffix=full&((1<<sb)-1) if sb>0 else 0
    return sb,low,sym,full,suffix

random.seed(12345)
# fixed random prefix source for reproducibility (urandom would differ each run; use Random bytes)
def randbytes(n):
    return bytes(random.randrange(256) for _ in range(n))

distances=[9,17,24,25,40,100,200,255,256,257,1000,4096,16384,32768,65536,100000,1000000,16777216]
# 16M needs 16MB prefix + copy; may be heavy but try (enc cap in harness is in_len+1088, ok; time?).
# Reduce L for large D to keep runtime sane.
for D in distances:
    L=64
    if D>1000000: L=32
    prefix=randbytes(D)
    payload=prefix+prefix[:L]
    data,info=enc(payload)
    if data[0]!=0x01:
        print(f"D={D} NOT-COMP (tag {data[0]:02x}) {info}"); continue
    # may be multi-block for large D; find block containing the match (last block?).
    # For large D, prefix incompressible -> raw blocks? + comp block for copy? Let's walk all blocks.
    pos=0; bi=0; found=False
    while pos<len(data):
        tag=data[pos]
        if tag==0xFF: break
        if tag==0x00:
            (ds,)=struct.unpack_from('<I',data,pos+1); pos+=5+ds; bi+=1; continue
        elif tag==0x01:
            (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
            block=data[pos:pos+fo+10]
            try:
                ds2,modes,tok_c,len_c,lit_c,dist_c,toks,lens,dists,bitreg=parse1(block)
            except Exception as e:
                print(f"D={D} block{bi} parsefail {e}"); pos+=fo+10; bi+=1; continue
            # check if this block could contain our distance (dist_c>0, toks readable?)
            sb,low,sym,full,suffix=hyp(D)
            obs=list(dists) if dists else []
            # bitstream payload first bytes
            bitinfo=bitreg[:16].hex(' ') if bitreg else "(empty)"
            if dist_c>0 and dists is not None:
                # check if any observed symbol equals hyp sym
                hit="HIT" if sym in obs else ""
                print(f"D={D} block{bi} ds={ds2} modes={modes} tok_c={tok_c} dist_c={dist_c} bitlen={len(bitreg)} hyp_sym=0x{sym:02x}(sb{sb},low{low},full{full},suf{suffix}) obs={[f'0x{b:02x}' for b in obs[:8]]} {hit} bit=[{bitinfo}] toks={toks.hex(' ')[:60] if toks else '<H>'}")
                if sym in obs: found=True
            else:
                print(f"D={D} block{bi} ds={ds2} modes={modes} tok_c={tok_c} dist_c={dist_c} (no dists or HUFF) bitlen={len(bitreg)}")
            pos+=fo+10; bi+=1
        else: break
    if not found:
        print(f"D={D} -- hyp symbol 0x{hyp(D)[2]:02x} NOT FOUND in any block")
    print()
