#!/usr/bin/env python3
"""run_huge.py — Apple-only huge overshoot threshold. No naive loop."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chainlen_lib import *
HERE=os.path.dirname(os.path.abspath(__file__))
DEC=os.path.join(HERE,"chainlen_decode")
def apple(data,cap):
    open(os.path.join(HERE,"_t.bin"),"wb").write(data)
    try: os.unlink(os.path.join(HERE,"_o.bin"))
    except: pass
    p=subprocess.run([DEC,os.path.join(HERE,"_t.bin"),str(cap),os.path.join(HERE,"_o.bin")],capture_output=True,text=True,timeout=15)
    out=p.stdout+p.stderr
    ret=None
    for ln in out.splitlines():
        if "ret=" in ln:
            for pt in ln.split():
                if pt.startswith("ret="): ret=int(pt[4:])
    return ret,out
for L in [1000000,10000000,100000000,500000000,1000000000,2000000000,2147483647,2147483648,3000000000,4000000000,4294967287+2]:
    # L = match length, ds=17
    mc=L-2; s,pay=encode_len_value(mc,7)
    blk=build_compressed_block(17,b'\x41',bytes([(0<<6)|(0<<5)|(0<<3)|s]),pay,b'',modes=(0,0,0,0))
    stream=blk+b'\xFF'
    ret,_=apple(stream,17)
    print(f"Huge L={L} mc={mc} pay={pay.hex()[:16]}... len={len(pay)} apple_ret={ret}")
    # also big cap 4096 for first few
    if L<=10000000:
        ret2,_=apple(stream,4096)
        print(f"  bigcap4096 ret={ret2}")
