#!/usr/bin/env python3
"""probe_dist_small.py — distances 1..16 via periods, symbols + bitstreams."""
import os, struct, subprocess
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload):
    open(os.path.join(G,"_ds_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_ds_out.lz")
    p=subprocess.run([ENC,"e05",os.path.join(G,"_ds_in.bin"),out],capture_output=True,text=True)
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

def hyp_symbol(d):
    v=d+7
    import math
    sb=math.floor(math.log2(v))-3
    low=v&7
    sym=(sb<<3)|low
    suffix=(v>>3)&((1<<sb)-1) if sb>0 else 0
    return sb,low,sym,suffix

for D in list(range(1,17))+[24,25]:
    # period D, length 200 (ensure compressed, single block)
    base=bytes(65+(i%26) for i in range(D))
    N=200
    payload=(base*((N//D)+1))[:N]
    data,info=enc(payload)
    if data[0]!=0x01:
        print(f"D={D} RAW {info}"); continue
    (ds0,)=struct.unpack_from('<I',data,1); (fo0,)=struct.unpack_from('<H',data,7)
    if fo0+10+1!=len(data):
        print(f"D={D} multi-block len={len(data)}"); continue
    ds,modes,tok_c,len_c,lit_c,dist_c,toks,lens,dists,bitreg=parse1(data)
    sb,low,sym,suf=hyp_symbol(D)
    obs=dists[0] if dists and len(dists)>=1 else None
    obssb=(obs>>3)&31 if obs is not None else None
    obslow=obs&7 if obs is not None else None
    match="OK" if obs==sym else "MISMATCH"
    print(f"D={D:2d} hyp sb={sb} low={low} sym=0x{sym:02x} suf={suf} (sb bits) | obs sym={f'0x{obs:02x}' if obs is not None else None} sb={obssb} low={obslow} {match} tok_c={tok_c} dist_c={dist_c} bitlen={len(bitreg)} bit={bitreg.hex(' ') if len(bitreg)<=16 else bitreg[:16].hex(' ')+'...'} toks={toks.hex(' ') if toks else '?'}")
