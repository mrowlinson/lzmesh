#!/usr/bin/env python3
"""verify window actuals: walk sums + roundtrip — own code"""
import subprocess, os, random, struct
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
def enc_dec_check(dist, L, seed):
    rng=random.Random(seed); prefix=bytes(rng.randrange(256) for _ in range(dist))
    actual=prefix+prefix[:L]
    inp=f"{T}/_v_in.bin"; enc=f"{T}/_v_enc.bin"; dec=f"{T}/_v_dec.bin"
    open(inp,"wb").write(actual)
    r1=subprocess.run([CRE,"enc",inp,enc],capture_output=True,text=True)
    ea=int([t.split("=")[1] for t in r1.stdout.split() if t.startswith("enc=")][0])
    ed=open(enc,"rb").read()
    # walk
    pos=0; blks=[]; s=0
    while pos < len(ed):
        tag=ed[pos]
        if tag==0xFF:
            term_ok=(pos==len(ed)-1); pos+=1; break
        elif tag==0x00:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; blks.append(("RAW",ds)); s+=ds; pos+=5+ds
        elif tag==0x01:
            ds=struct.unpack_from('<I',ed,pos+1)[0]; f1=struct.unpack_from('<H',ed,pos+7)[0]
            blks.append(("COMP",ds)); s+=ds; pos+=f1+10
        else: break
    else: term_ok=False
    sum_ok=(s==len(actual))
    # decode
    r2=subprocess.run([CRE,"dec",enc,dec,str(len(actual))],capture_output=True,text=True)
    dd=int([t.split("=")[1] for t in r2.stdout.split() if t.startswith("dec=")][0])
    dout=open(dec,"rb").read() if dd>0 else b""
    rt=(dout==actual)
    # cross-block? dest start = dist, source 0. Find block containing dist.
    off=0; dest_blk=None
    for i,(_,ds) in enumerate(blks):
        if off<=dist<off+ds: dest_blk=i; break
        off+=ds
    cross=(dest_blk is not None and dest_blk>0)
    print(f"D={dist} L={L} blocks={len(blks)} sum_ok={sum_ok} term_ok={term_ok} dec={dd} roundtrip={rt} dest_blk={dest_blk} cross={cross}")
    for p in [inp,enc,dec]:
        if os.path.exists(p): os.remove(p)
enc_dec_check(1048576,4096,10000+1048576)
enc_dec_check(16777216,4096,16787216)
enc_dec_check(12582912,65536,12592912)
