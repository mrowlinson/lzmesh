#!/usr/bin/env python3
"""error matrix part 3: forged sweep + oversized-cap bitflip + cross-codec + early-term — own code"""
import subprocess, os, struct
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; XDEC=f"{D}/xdec"
E=f"{D}/encoded"; C=f"{D}/corpora"; T=f"{D}/err"
os.makedirs(T, exist_ok=True)

def dec_lz(data, cap, tag="p3"):
    inp=f"{T}/_{tag}.bin"; out=f"{T}/_{tag}.out"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"dec",inp,out,str(cap)],capture_output=True,text=True)
    dec=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("dec=")][0])
    dout=open(out,"rb").read() if os.path.exists(out) else b""
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return dec,dout

def dec_x(algo, data, cap, tag="x"):
    inp=f"{T}/_{tag}.bin"; out=f"{T}/_{tag}.out"
    open(inp,"wb").write(data)
    r=subprocess.run([XDEC,algo,inp,out,str(cap)],capture_output=True,text=True)
    dec=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("dec=")][0])
    dout=open(out,"rb").read() if os.path.exists(out) else b""
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return dec,dout

print("=== FORGED SWEEP c05 true=100000 ===")
log=open(f"{D}/err_forged2.log","w")
enc=bytearray(open(f"{E}/c05_text100k.bin.lzmesh","rb").read())
orig=open(f"{C}/c05_text100k.bin","rb").read()
true=100000
for forged in [1,2,10,100,1000,10000,50000,90000,99990,99999,true-1,true,true+1,100001,100010,100100,101000,110000,200000,1000000,0x7fffffff,0x80000000,0xffffffff]:
    f=bytearray(enc); struct.pack_into('<I',f,1,forged & 0xffffffff)
    for cap in [true, true+1000]:
        dec,dout=dec_lz(bytes(f),cap,f"fs{forged}_{cap}")
        if dec>0:
            ok=(dout==orig[:len(dout)])
            extra=f"dout={len(dout)} prefix_ok={ok}"
        else:
            extra="dec0"
        log.write(f"forged={forged} cap={cap} dec={dec} {extra}\n")
        print(f"  forged={forged} cap={cap} dec={dec} {extra}")
log.close()

print("=== BITFLIP OVERSIZED CAP c04 ===")
log2=open(f"{D}/err_bitflip_bigcap.log","w")
enc4=bytearray(open(f"{E}/c04_run64k.bin.lzmesh","rb").read())
orig4=open(f"{C}/c04_run64k.bin","rb").read()
targets={"ds_LSB":1,"ds_byte2":2,"ds_byte3":3,"ds_MSB":4,"f0_LSB":5,"f1_LSB":7,"payload":10,"footer":18,"term":26}
for name,off in targets.items():
    for cap in [65536, 66536]:
        f=bytearray(enc4); f[off]^=0x01
        dec,dout=dec_lz(bytes(f),cap,f"bc{name}{cap}")
        if dec==65536 and dout==orig4: res="SAME"
        elif dec==0: res="ZERO"
        else: res=f"dec={dec} dout={len(dout)} match_prefix={dout==orig4[:len(dout)] if dec>0 else '?'}"
        log2.write(f"{name} off={off} cap={cap} -> {res}\n")
        print(f"  {name} cap={cap} -> {res}")
log2.close()

print("=== CROSS-CODEC reverse: LZMESH payload into foreign decoders ===")
log3=open(f"{D}/err_cross.log","w")
# LZMESH payloads: c05 (79B COMP), c06 RAW (100006B)
for base in ["c05_text100k.bin","c04_run64k.bin","c06_rand100k.bin"]:
    lzm=open(f"{E}/{base}.lzmesh","rb").read()
    print(f"--- {base} lzmesh_len={len(lzm)} ---")
    log3.write(f"--- {base} lzmesh_len={len(lzm)} ---\n")
    for algo in ["zlib","lzfse","lz4","lzma"]:
        dec,dout=dec_x(algo,lzm,200000,f"cc{algo}")
        log3.write(f"{algo}-dec(lzmesh_{base})={dec}\n")
        print(f"  {algo} -> {dec}")
log3.close()

print("=== EARLY TERMINATOR ===")
log4=open(f"{D}/err_earlyterm.log","w")
# c08: first block ends at 16408, second at 49181. Truncate after block0 + FF, decode.
mixed=open(f"{E}/c08_mixed200k.bin.lzmesh","rb").read()
orig8=open(f"{C}/c08_mixed200k.bin","rb").read()
for cut, expect_ds in [(16408,66324),(49181,66324+32768)]:
    early=mixed[:cut]+b"\xff"
    for cap in [200000, 70000, 66324]:
        dec,dout=dec_lz(early,cap,f"et{cut}_{cap}")
        ok=(dout==orig8[:len(dout)]) if dec>0 else False
        log4.write(f"cut={cut} expect_prefix={expect_ds} cap={cap} dec={dec} prefix_ok={ok}\n")
        print(f"  cut={cut} cap={cap} dec={dec} prefix_ok={ok}")
log4.close()
print("done part3")
