#!/usr/bin/env python3
"""verify raw payload identity + roundtrip — own code"""
import subprocess, os, glob, struct
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"
C=f"{D}/corpora"; E=f"{D}/encoded"; R=f"{D}/decoded"
os.makedirs(R, exist_ok=True)
log=open(f"{D}/raw_identity.log","w")
allok=True
for inp in sorted(glob.glob(f"{C}/*.bin")):
    base=os.path.basename(inp)
    enc=f"{E}/{base}.lzmesh"
    dec=f"{R}/{base}.out"
    orig=open(inp,"rb").read()
    edata=open(enc,"rb").read()
    # roundtrip via cre dec with exact cap
    r=subprocess.run([CRE,"dec",enc,dec,str(len(orig) if len(orig)>0 else 1)],capture_output=True,text=True)
    # for empty, cap 1, expect dec=0
    if len(orig)==0:
        # decode empty stream (ff) with cap 1 -> dec should be 0
        ok = "dec=0" in r.stdout
        log.write(f"{base}: empty dec_ret={r.stdout.strip()} ok={ok}\n")
        print(f"{base}: {r.stdout.strip()} empty_ok={ok}")
        if not ok: allok=False
        continue
    dout=open(dec,"rb").read() if os.path.exists(dec) else b""
    rt = (dout==orig)
    log.write(f"{base}: roundtrip match={rt} dec_ret={r.stdout.strip()}\n")
    print(f"{base}: roundtrip={rt} {r.stdout.strip()}")
    if not rt: allok=False
    # walk + raw identity: parse blocks, for RAW check slice
    pos=0; out_off=0; bi=0
    elen=len(edata)
    while pos < elen:
        tag=edata[pos]
        if tag==0xFF:
            break
        elif tag==0x00:
            ds=struct.unpack_from('<I',edata,pos+1)[0]
            payload=edata[pos+5:pos+5+ds]
            expect=orig[out_off:out_off+ds]
            match=(payload==expect)
            log.write(f"  block{bi} RAW ds={ds} out_off={out_off} payload_match={match}\n")
            print(f"  RAW ds={ds} off={out_off} match={match}")
            if not match: allok=False
            out_off+=ds; pos+=5+ds; bi+=1
        elif tag==0x01:
            ds=struct.unpack_from('<I',edata,pos+1)[0]
            f0=struct.unpack_from('<H',edata,pos+5)[0]
            f1=struct.unpack_from('<H',edata,pos+7)[0]
            # record constraint observations (not asserting, just measuring)
            log.write(f"  block{bi} COMP ds={ds} f0={f0} f1={f1} blen={f1+10} f0_ge9={f0>=9} f0_le_f1={f0<=f1} f1_lt_ds={f1<ds}\n")
            out_off+=ds; pos+=f1+10; bi+=1
        else:
            log.write(f"  block{bi} BADTAG {tag:02x}\n"); allok=False; break
    if out_off!=len(orig):
        log.write(f"  SUM MISMATCH out_off={out_off} orig={len(orig)}\n"); allok=False
log.close()
print(f"RAW_IDENTITY_ALL={'yes' if allok else 'NO'}")
