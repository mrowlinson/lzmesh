#!/usr/bin/env python3
"""probe_multitok.py — find 2+ token blocks with readable tokens."""
import os, struct, subprocess
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload, algo="e05"):
    open(os.path.join(G,"_mt_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_mt_out.lz")
    p=subprocess.run([ENC,algo,os.path.join(G,"_mt_in.bin"),out],capture_output=True,text=True)
    info=p.stdout.strip()
    data=open(out,'rb').read() if "enc=0" not in info else None
    return data,info

def parse_all(data):
    pos=0; out=[]
    while pos<len(data):
        tag=data[pos]
        if tag==0xFF: break
        if tag==0x00:
            (ds,)=struct.unpack_from('<I',data,pos+1); out.append(("RAW",ds)); pos+=5+ds
        elif tag==0x01:
            (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
            (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,pos+fo)
            modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
            bytereg=data[pos+9:pos+bo]
            cur=0; parts={}
            for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
                m=modes[i]
                if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
                elif m==1:
                    if c==0: parts[nm]=b""
                    else: parts[nm]=bytereg[cur:cur+1]; cur+=1
                else: parts[nm]=None
            out.append(("COMP",ds,bo,fo,flags,modes,tok_c,len_c,lit_c,dist_c,parts,fo-bo))
            pos+=fo+10
        else: out.append(("BAD",tag)); break
    return out

tests=[]
tests.append(("A100+B100", b"A"*100+b"B"*100))
tests.append(("A50+B50", b"A"*50+b"B"*50))
tests.append(("AB50+CD50", b"AB"*50+b"CD"*50))
tests.append(("run100+lit10+run100", b"X"*100+b"abcdefghij"+b"X"*100))
tests.append(("lit20+run100", b"abcdefghijklmnopqrst"+b"Z"*100))
tests.append(("run30+run30", b"Q"*30+b"R"*30))
tests.append(("pat2x40+pat3x40", b"AB"*40+b"XY"*40))
for label,payload in tests:
    data,info=enc(payload)
    print(f"=== {label} in={len(payload)} {info} enc={len(data) if data else 0}")
    if data is None: continue
    if data[0]!=0x01:
        print(f"  tag={data[0]:02x} (not comp)"); continue
    for b in parse_all(data):
        if b[0]!="COMP": print(f"  {b}"); continue
        (_,ds,bo,fo,flags,modes,tok_c,len_c,lit_c,dist_c,parts,bitlen)=b
        print(f"  COMP ds={ds} flags=0x{flags:04x} modes={modes} tok_c={tok_c} len_c={len_c} lit_c={lit_c} dist_c={dist_c} bitlen={bitlen}")
        for k in ["lit","tok","len","dist"]:
            v=parts[k]
            if v is None: print(f"    {k}: <HUFFMAN>")
            elif len(v)<=32: print(f"    {k}: {v.hex(' ')}")
            else: print(f"    {k}: {v[:32].hex(' ')}...({len(v)}B)")
