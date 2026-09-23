#!/usr/bin/env python3
"""probe_period.py — boundary tests via periodic patterns."""
import os, struct, subprocess
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload):
    open(os.path.join(G,"_pp_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_pp_out.lz")
    p=subprocess.run([ENC,"e05",os.path.join(G,"_pp_in.bin"),out],capture_output=True,text=True)
    info=p.stdout.strip()
    data=open(out,'rb').read() if "enc=0" not in info else None
    return data,info

def parse1(data):
    assert data[0]==0x01
    (ds,)=struct.unpack_from('<I',data,1); (bo,)=struct.unpack_from('<H',data,5); (fo,)=struct.unpack_from('<H',data,7)
    (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,fo)
    modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    bytereg=data[9:bo]
    cur=0; parts={}
    for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
        m=modes[i]
        if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
        elif m==1:
            if c==0: parts[nm]=b""
            else: parts[nm]=bytereg[cur:cur+1]; cur+=1
        else: parts[nm]=b"<H>"
    return dict(ds=ds,bo=bo,fo=fo,flags=flags,modes=modes,tok_c=tok_c,len_c=len_c,lit_c=lit_c,dist_c=dist_c,parts=parts,bitlen=fo-bo,enclen=len(data))

print("=== period2 varying total length (match_code boundary 30/31) ===")
print("N=2k, expect lit_c=2, mc=N-4")
for N in [22,24,30,32,33,34,35,36,40,60]:
    payload=(b"AB"*(N//2+1))[:N]
    data,info=enc(payload)
    if data is None or data[0]!=0x01:
        tag=data[0] if data else None
        print(f"N={N} tag={tag} {info}"); continue
    p=parse1(data)
    tok=p['parts']['tok'].hex() if p['parts']['tok'] else "?"
    # expand len
    if p['modes'][2]==1 and p['len_c']>0:
        lb=(p['parts']['len']*p['len_c']).hex(' ')
    else:
        lb=p['parts']['len'].hex(' ') if isinstance(p['parts']['len'],bytes) else p['parts']['len']
    dist=p['parts']['dist'].hex() if isinstance(p['parts']['dist'],bytes) else p['parts']['dist']
    print(f"N={N} mc={N-4} tok={tok} len_c={p['len_c']} len=[{lb}] lit_c={p['lit_c']} dist=[{dist}] modes={p['modes']} bitlen={p['bitlen']} enc={p['enclen']}")

print()
print("=== varying period (literal_run boundary 2/3) ===")
for per in [2,3,4,5,6,8,10]:
    base=bytes(65+i for i in range(per))
    N=200
    payload=(base*((N//per)+1))[:N]
    data,info=enc(payload)
    if data is None or data[0]!=0x01:
        print(f"per={per} tag={data[0] if data else None} {info}"); continue
    p=parse1(data)
    tok=p['parts']['tok']
    tokb=tok[0] if tok else None
    if tokb is not None:
        print(f"per={per} N={N} tok=0x{tokb:02x} ({tokb:08b}) lit_short={(tokb>>6)&3} new={(tokb>>5)&1} rep_or_len5={(tokb&0x1f) if ((tokb>>5)&1) else ((tokb>>3)&3, tokb&7)} len_c={p['len_c']} len=[{p['parts']['len'].hex(' ')}] lit_c={p['lit_c']} dist=[{p['parts']['dist'].hex(' ')}] modes={p['modes']}")
    else:
        print(f"per={per} tok empty?")
