#!/usr/bin/env python3
"""follow-ups: tiny forged boundary + zlib garbage check — own code"""
import subprocess, os, struct
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; XDEC=f"{D}/xdec"
E=f"{D}/encoded"; C=f"{D}/corpora"; T=f"{D}/err"
def dec_lz(data, cap, tag="fu"):
    inp=f"{T}/_{tag}.bin"; out=f"{T}/_{tag}.out"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"dec",inp,out,str(cap)],capture_output=True,text=True)
    dec=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("dec=")][0])
    dout=open(out,"rb").read() if os.path.exists(out) else b""
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return dec,dout
def dec_x(algo,data,cap,tag="fux"):
    inp=f"{T}/_{tag}.bin"; out=f"{T}/_{tag}.out"
    open(inp,"wb").write(data)
    r=subprocess.run([XDEC,algo,inp,out,str(cap)],capture_output=True,text=True)
    dec=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("dec=")][0])
    dout=open(out,"rb").read() if os.path.exists(out) else b""
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return dec,dout

print("=== TINY FORGED BOUNDARY c05 ===")
enc=bytearray(open(f"{E}/c05_text100k.bin.lzmesh","rb").read())
orig=open(f"{C}/c05_text100k.bin","rb").read()
for forged in list(range(1,120))+[200]:
    f=bytearray(enc); struct.pack_into('<I',f,1,forged)
    dec,_=dec_lz(bytes(f),100000,f"tb{forged}")
    print(f"  forged={forged} dec={dec}")
print("=== TINY FORGED c04 true=65536 ===")
enc4=bytearray(open(f"{E}/c04_run64k.bin.lzmesh","rb").read())
for forged in list(range(1,20))+[30,40,50,60,64,100]:
    f=bytearray(enc4); struct.pack_into('<I',f,1,forged)
    dec,_=dec_lz(bytes(f),65536,f"tc{forged}")
    print(f"  forged={forged} dec={dec}")

print("=== ZLIB GARBAGE CHECK ===")
for base in ["c05_text100k.bin","c06_rand100k.bin"]:
    lzm=open(f"{E}/{base}.lzmesh","rb").read()
    orig_b=open(f"{C}/{base}","rb").read()
    dec,dout=dec_x("zlib",lzm,200000,f"zg{base[:3]}")
    # compare: is dout == orig prefix? (should NOT be)
    is_prefix=(dout==orig_b[:len(dout)]) if dec>0 else False
    print(f"  {base}: zlib_dec={dec} is_correct_prefix={is_prefix} head={dout[:16].hex(' ') if dout else ''}")
