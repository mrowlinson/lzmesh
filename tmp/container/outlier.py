#!/usr/bin/env python3
"""D2048 outlier drill-down — own code"""
import subprocess, os, random, struct
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
def enc_len_data(data, save=None):
    inp=f"{T}/_o_in.bin"; out=f"{T}/_o_out.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    ed=open(out,"rb").read() if e>0 else b""
    if save: open(save,"wb").write(ed)
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e, ed
def walk_info(ed):
    # returns list of (tag,ds,f0,f1)
    pos=0; out=[]
    while pos < len(ed):
        tag=ed[pos]
        if tag==0xFF: out.append(("END",)); break
        elif tag==0x00:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; out.append(("RAW",ds)); pos+=5+ds
        elif tag==0x01:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; f0=struct.unpack_from('<H',ed,pos+5)[0]; f1=struct.unpack_from('<H',ed,pos+7)[0]
            out.append(("COMP",ds,f0,f1)); pos+=f1+10
        else: out.append(("BAD",tag)); break
    return out

P_TEXT=4096; P_RAND=4096; P=P_TEXT+P_RAND; LMAX=600
txt_base=b"The quick brown fox jumps over the lazy dog. "
text_part=(txt_base*((P_TEXT//len(txt_base))+1))[:P_TEXT]
for seed_label, sp in [("seedA",5001),("seedC",11001)]:
    print(f"=== {seed_label} D=2048 ===")
    rng_r=random.Random(sp); rand_part=bytes(rng_r.randrange(256) for _ in range(P_RAND))
    prefix=text_part+rand_part
    rng_pad=random.Random(6002); pad_full=bytes(rng_pad.randrange(256) for _ in range(LMAX))
    rng_base=random.Random(7003); base_full=bytes(rng_base.randrange(256) for _ in range(LMAX))
    for L in [14,15,16,20,30,40,50,60,70,80,90,100,120]:
        src_off=P-2048
        actual=prefix+prefix[src_off:src_off+L]+pad_full[:LMAX-L]
        base=prefix+base_full[:L]+pad_full[:LMAX-L]
        ea,eda=enc_len_data(actual); eb,edb=enc_len_data(base)
        wa=walk_info(eda); wb=walk_info(edb)
        print(f"L={L} ea={ea} eb={eb} gain={eb-ea} blocks_a={wa} blocks_b={wb}")
