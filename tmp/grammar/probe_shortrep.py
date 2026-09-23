#!/usr/bin/env python3
"""probe_shortrep.py — hunt direct rep len_short 0..6 (match_len 2..8)."""
import os, struct, subprocess, random
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload, algo="e05"):
    open(os.path.join(G,"_sr_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_sr_out.lz")
    p=subprocess.run([ENC,algo,os.path.join(G,"_sr_in.bin"),out],capture_output=True,text=True)
    return open(out,'rb').read() if "enc=0" not in p.stdout else None, p.stdout.strip()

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
        else: break
    return out

def show(label, payload, algo="e05"):
    data,info=enc(payload,algo)
    print(f"=== {label} algo={algo} in={len(payload)} {info}")
    if data is None: return
    for b in parse_all(data):
        if b[0]!="COMP": print(f"  {b}"); continue
        (_,ds,bo,fo,flags,modes,tok_c,len_c,lit_c,dist_c,parts,bitlen)=b
        # expand REPEAT toks/lens for display
        def exp(nm,c):
            v=parts[nm]
            if v is None: return "<H>"
            m=modes[["lit","tok","len","dist"].index(nm)]
            if m==1 and c>0: return (v*c).hex(' ')+f" (REPEAT x{c} val={v.hex()})"
            return v.hex(' ') if len(v)<=64 else v[:64].hex(' ')+f"...({len(v)})"
        print(f"  COMP ds={ds} modes={modes} tok_c={tok_c} len_c={len_c} lit_c={lit_c} dist_c={dist_c} bitlen={bitlen}")
        print(f"    tok: {exp('tok',tok_c)}")
        print(f"    len: {exp('len',len_c)}")
        print(f"    lit({lit_c}): {exp('lit',lit_c)[:120]}")
        print(f"    dist: {exp('dist',dist_c)}")
        # decode tokens if readable
        tokmode=modes[1]
        if parts['tok'] is not None:
            toks = (parts['tok']*tok_c) if tokmode==1 else parts['tok']
            for i,t in enumerate(toks[:8]):
                lit=(t>>6)&3; new=(t>>5)&1
                if new: print(f"      tok{i}=0x{t:02x} lit={lit} new=1 len5={t&0x1f}")
                else: print(f"      tok{i}=0x{t:02x} lit={lit} new=0 rep={(t>>3)&3} len3={t&7}")

# short second runs
show("A100+B5", b"A"*100+b"B"*5)
show("A100+A5tail", b"A"*100+b"BCDEF"+b"A"*5)
show("A100+BC+A5", b"A"*100+b"BC"+b"A"*8)
# level1 variants
show("A100+B5 L1", b"A"*100+b"B"*5, "e01")
show("A100+B100 L1", b"A"*100+b"B"*100, "e01")
show("rand+shortrep", bytes(range(50))+b"Q"*8, "e05")
# try to force terminator: large input that spans blocks, look at last token of first block
random.seed(7)
payload = bytes(random.randrange(4) for _ in range(30000))
show("rand4-30k", payload, "e05")
