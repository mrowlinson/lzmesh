#!/usr/bin/env python3
"""dist_large.py — large distances via prefix+copy, walk all blocks."""
import os, struct, subprocess, math, random
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload):
    open(os.path.join(G,"_dlg_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_dlg_out.lz")
    p=subprocess.run([ENC,"e05",os.path.join(G,"_dlg_in.bin"),out],capture_output=True,text=True)
    return open(out,'rb').read(), p.stdout.strip()

def hyp(d):
    v=d+7; sb=math.floor(math.log2(v))-3; low=v&7; sym=(sb<<3)|low
    full=v>>3; suffix=full&((1<<sb)-1) if sb>0 else 0
    return sb,low,sym,full,suffix

random.seed(999)
def randbytes(n):
    return bytes(random.randrange(256) for _ in range(n))

for D in [16384,32768,65536,100000,1000000,16777216]:
    L=128
    prefix=randbytes(D)
    payload=prefix+prefix[:L]
    data,info=enc(payload)
    print(f"=== D={D} in={len(payload)} {info} enc={len(data)}")
    sb,low,sym,full,suffix=hyp(D)
    print(f"  hyp sym=0x{sym:02x} sb={sb} low={low} full={full} suf={suffix}")
    pos=0; bi=0
    while pos<len(data):
        tag=data[pos]
        if tag==0xFF:
            print(f"  END @{pos}"); break
        if tag==0x00:
            (ds,)=struct.unpack_from('<I',data,pos+1)
            print(f"  block{bi} RAW ds={ds}")
            pos+=5+ds; bi+=1
        elif tag==0x01:
            (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
            (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,pos+fo)
            modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
            bytereg=data[pos+9:pos+bo]; bitreg=data[pos+bo:pos+fo]
            cur=0; parts={}
            for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
                m=modes[i]
                if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
                elif m==1: parts[nm]=b"" if c==0 else bytereg[cur:cur+1]; cur+=0 if c==0 else 1
                else: parts[nm]=None
            dists = parts['dist']*dist_c if modes[3]==1 and parts['dist'] else parts['dist']
            toks = parts['tok']*tok_c if modes[1]==1 and parts['tok'] else parts['tok']
            obs=list(dists) if dists else []
            hit="HIT" if sym in obs else ""
            print(f"  block{bi} COMP ds={ds} modes={modes} tok_c={tok_c} len_c={len_c} lit_c={lit_c} dist_c={dist_c} bitlen={len(bitreg)} obs_syms={[f'0x{b:02x}' for b in obs[:10]]} {hit}")
            if dists is not None and len(obs)>0:
                for o in obs[:4]:
                    print(f"    obs 0x{o:02x} sb={(o>>3)&31} low={o&7}")
            if len(bitreg)>0 and len(bitreg)<=32:
                print(f"    bit=[{bitreg.hex(' ')}]")
            elif len(bitreg)>32:
                # decode index to get payload
                ib=bitreg[-1]>>3
                isize=max(4,(7*ib+12)//8)
                payload_len=len(bitreg)-isize
                print(f"    bitlen={len(bitreg)} index_bits={ib} payload={payload_len} head={bitreg[:16].hex(' ')} tail={bitreg[-8:].hex(' ')}")
            if toks and len(toks)<=8:
                print(f"    toks={toks.hex(' ')}")
            pos+=fo+10; bi+=1
        else:
            print(f"  BADTAG 0x{tag:02x}"); break
    print()
