#!/usr/bin/env python3
"""run_fix.py — retest C clamp + fix D2/D5/E0 + late-start + Ethresh. Terse."""
import os, subprocess, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chainlen_lib import *
HERE = os.path.dirname(os.path.abspath(__file__))
DEC = os.path.join(HERE, "chainlen_decode")
LOG = open(os.path.join(HERE, "raw_fix.log"), "w")

def apple_decode(data: bytes, cap: int):
    cpath = os.path.join(HERE, "_t.bin"); opath = os.path.join(HERE, "_o.bin")
    open(cpath, "wb").write(data)
    try: os.unlink(opath)
    except: pass
    p = subprocess.run([DEC, cpath, str(cap), opath], capture_output=True, text=True, timeout=10)
    out = p.stdout + p.stderr
    LOG.write(f"=== apple cap={cap} clen={len(data)} ===\n{out}\n")
    ret=None; fnv=None
    for line in out.splitlines():
        if "ret=" in line:
            for pt in line.split():
                if pt.startswith("ret="): ret=int(pt[4:])
                if pt.startswith("fnv="): fnv=pt[4:]
    ob=b''
    if os.path.exists(opath): ob=open(opath,"rb").read()
    return {"ret":ret,"fnv":fnv,"out":ob,"raw":out}

def verdict(ap, na):
    a_ok=(ap["ret"]!=0); n_ok=na.ok
    if a_ok!=n_ok: return f"DIVERGE a={ap['ret']} n={n_ok}/{na.reason}"
    if not a_ok: return f"AGREE-REJECT {na.reason}"
    if ap["out"]!=na.out[:len(ap["out"])]:
        m=min(len(ap["out"]),len(na.out)); fd=-1
        for i in range(m):
            if ap["out"][i]!=na.out[i]: fd=i; break
        return f"DIVERGE-BYTES fd={fd}"
    return "AGREE-ACCEPT-EXACT"

# C retest with clamp naive
print("== C retest clamp ==")
for K,N1 in [(1,1024),(6,1024),(16,1024)]:
    L=N1+K-1; mc=L-2; short,pay=encode_len_value(mc,7)
    blk=build_compressed_block(N1,b'\x41',bytes([(0<<6)|(0<<5)|(0<<3)|short]),pay,b'',modes=(0,0,0,0))
    stream=blk+b'\xFF'; cap=N1+K
    na=naive_decode(stream,cap); ap=apple_decode(stream,cap)
    print(f"C K={K} apple={ap['ret']} naive={na.ok}/{na.reason} {verdict(ap,na)}")

# C late-start: block ds=1024, tokens: first match fills to ds-10, second match starts at ds-10 spills by K
print("== C late-start ==")
for K in [1,6,16]:
    # token0: lit0, match L0 = 1013? total after first-byte(1)+L0 = 1024-10=1014 => L0=1013
    L0=1013; mc0=L0-2; s0,p0=encode_len_value(mc0,7)
    # token1: lit0, match L1 = 10+K (starts at 1014, would go to 1024+K, spill K)
    L1=10+K; mc1=L1-2; s1,p1=encode_len_value(mc1,7)
    toks=bytes([(0<<6)|(0<<5)|(0<<3)|s0, (0<<6)|(0<<5)|(0<<3)|s1])
    lens=p0+p1
    blk=build_compressed_block(1024,b'\x41',toks,lens,b'',modes=(0,0,0,0))
    stream=blk+b'\xFF'
    na=naive_decode(stream,1024+K); ap=apple_decode(stream,1024+K)
    print(f"C-late K={K} L0={L0} L1={L1} apple={ap['ret']} naive={na.ok}/{na.reason} {verdict(ap,na)}")
    # with next block
    blk2=build_raw_block(b'\x42'*16)
    stream2=blk+blk2+b'\xFF'
    na2=naive_decode(stream2,1040+K); ap2=apple_decode(stream2,1040+K)
    print(f"C-late+next K={K} apple={ap2['ret']} naive={na2.ok}/{na2.reason} {verdict(ap2,na2)}")

# D2 fixed: ds=16 (fo11<16), L=16 d8
print("== D2 fixed ==")
pat=bytes([i%256 for i in range(1024)])
b1p=build_raw_block(pat)
for L,ds in [(16,16),(12,12),(64,64)]:
    mc=L-2; s5,pay=encode_len_value(mc,31)
    tok=bytes([(0<<6)|(1<<5)|s5])
    blk2=build_compressed_block(ds,b'',tok,pay,dist_symbol_for_d_small(8),modes=(0,0,0,0))
    stream=b1p+blk2+b'\xFF'; cap=1024+ds
    na=naive_decode(stream,cap); ap=apple_decode(stream,cap)
    exp_ok=(ap["out"][1024:1024+8]==pat[-8:]) if ap["ret"]==cap else False
    print(f"D2 L={L} ds={ds} s5={s5} pay={pay.hex()} apple={ap['ret']} first8ok={exp_ok} naive={na.ok}/{na.reason} {verdict(ap,na)}")

# D5 fixed: b1=4, blk2 ds=16 L=16 d8 (d8>written4 => C13)
print("== D5 fixed ==")
b1s=build_raw_block(b'\x44'*4)
L=16; mc=L-2; s5,pay=encode_len_value(mc,31)
blk2e=build_compressed_block(16,b'',bytes([(0<<6)|(1<<5)|s5]),pay,dist_symbol_for_d_small(8),modes=(0,0,0,0))
stream=b1s+blk2e+b'\xFF'
na=naive_decode(stream,20); ap=apple_decode(stream,20)
print(f"D5 ds16 apple={ap['ret']} naive={na.ok}/{na.reason} {verdict(ap,na)}")
# D5b: b1=16, blk2 ds=16 d8 (written16 d8<=16 => ACCEPT)
b1b=build_raw_block(b'\x44'*16)
stream=b1b+blk2e+b'\xFF'
na=naive_decode(stream,32); ap=apple_decode(stream,32)
print(f"D5b raw16+d8 apple={ap['ret']} naive={na.ok}/{na.reason} {verdict(ap,na)}")

# E0 fixed: ds=64 with last token min2
print("== E0 fixed min2 terminator ==")
# blk ds=64: tok0 L=60 (1+60=61), tok1 min2 L=2 (61+2=63)? need 64. Let's do tok0 L=61 (1+61=62), tok1 L=2 (62+2=64). tok0 mc=59 extra=52, tok1 mc=0 short0.
s0,p0=encode_len_value(61-2,7)
t0=(0<<6)|(0<<5)|(0<<3)|s0
t1=(0<<6)|(0<<5)|(0<<3)|0  # min2
toks=bytes([t0,t1]); lens=p0  # t1 no pay
blk=build_compressed_block(64,b'\x41',toks,lens,b'',modes=(0,0,0,0))
stream=blk+b'\xFF'
na=naive_decode(stream,64); ap=apple_decode(stream,64)
print(f"E0b ds64 min2-term apple={ap['ret']} fnv={ap['fnv']} naive={na.ok}/{na.reason} {verdict(ap,na)}")
# E0c: single min2 with ds=12? Need lit to fill? Use lit_run: first-byte1 + lit9 + match2 =12. lit_count=10, tok1, len1.
# lit_short esc3 extra6, len_short0. tok=0xC0, lens=[06], lits=10x41.
blk2=build_compressed_block(12,b'\x41'*10,b'\xC0',b'\x06',b'',modes=(0,0,0,0))
stream=blk2+b'\xFF'
na=naive_decode(stream,12); ap=apple_decode(stream,12)
print(f"E0c ds12 lit9+min2 apple={ap['ret']} naive={na.ok}/{na.reason} {verdict(ap,na)} fo={rd_u16(blk2,7)}")

# E thresh: ds=17, match L varying overshoot
print("== E thresh ds17 ==")
for L in [16,17,18,32,64,256,1024,10000,100000,1000000]:
    # total 1+L, ds17 => overshoot = 1+L-17 = L-16
    mc=L-2; s,pay=encode_len_value(mc,7)
    blk=build_compressed_block(17,b'\x41',bytes([(0<<6)|(0<<5)|(0<<3)|s]),pay,b'',modes=(0,0,0,0))
    stream=blk+b'\xFF'
    na=naive_decode(stream,17); ap=apple_decode(stream,17)
    print(f"E-thr L={L} over={L-16} paylen={len(pay)} apple={ap['ret']} naive={na.ok}/{na.reason} {verdict(ap,na)}")

LOG.close()
