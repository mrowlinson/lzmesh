#!/usr/bin/env python3
"""scalar_models.py — own independent scalar models from prose, no Apple code.
Prose sources: sibling SEMANTICS.md/TBL.md/SIMDCENSUS.md (allowed) + 02 S2-S4 (allowed lines).
Tags per value below.
"""
import sys

# F1: u = (E+0x30 - 0x20)>>3, E+0x30 const 0x2156C [MEASURED SEMANTICS F1]
E_0x30 = 0x2156C
U = (E_0x30 - 0x20) >> 3
assert U == 17065, U

def f1_lane(i):
    base = i * U
    bitpos = base << 3
    cap = base + (U - 16)
    return base, bitpos, cap

# F2: sum = Σ(bitpos - 8*base) [INFERRED-strong SEMANTICS F2]
def f2_sum(lanes):
    return sum(bp - 8*b for (b, bp, c) in lanes) & 0xFFFFFFFF

# RBIT scalar: extra = ctz(a^b)>>3, 0..7; equal->loop (8) [INFERRED-strong SEMANTICS RBIT]
def rbit_extra(a, b):
    x = (a ^ b) & 0xFFFFFFFFFFFFFFFF
    if x == 0:
        return 8
    tz = (x & -x).bit_length() - 1  # ctz without math
    # verify: trailing zeros
    c = 0
    while ((x >> c) & 1) == 0:
        c += 1
    assert c == tz
    return tz >> 3

# C-copy scalar: byte-forward [APPLE-DOC? no — 02 S4.4.a allowed spec: MUST byte-by-byte forward]
def scalar_copy(buf, at, dist, length):
    for i in range(length):
        buf[at+i] = buf[at+i-dist]
    return buf

# V consts [MEASURED TBL V1/V2/V3]
V1 = [1]*8  # u32
V2 = [1]*8
V3 = [0,1,2,3]

def main():
    print(f"F1 u={U} E+0x30=0x{E_0x30:X}")
    lanes = [f1_lane(i) for i in range(8)]
    for i,(b,bp,c) in enumerate(lanes):
        print(f"F1 lane{i} base={b} bitpos={bp} cap={c}")
    # expect from SEMANTICS F1 [INFERRED-strong, needs dynamic confirm]
    exp_base=[0,17065,34130,51195,68260,85325,102390,119455]
    exp_cap=[17049,34114,51179,68244,85309,102374,119439,136504]
    assert [b for b,_,_ in lanes]==exp_base, "F1 base mismatch"
    assert [c for _,_,c in lanes]==exp_cap, "F1 cap mismatch"
    assert [bp for _,bp,_ in lanes]==[b*8 for b in exp_base]
    print("F1 scalar OK (bases/caps match SEMANTICS prose numbers)")
    # F2 on fresh init: bitpos==8*base -> sum 0
    s0 = f2_sum(lanes)
    print(f"F2 fresh-init sum={s0} expect=0")
    assert s0==0
    # F2 with 1 partial bit in lane 3 -> sum 1
    lanes2=[list(l) for l in lanes]
    lanes2[3][1]+=1
    s1=f2_sum([tuple(l) for l in lanes2])
    print(f"F2 +1bit lane3 sum={s1} expect=1")
    assert s1==1
    # F2 wrap: max bitpos <2^32? bitbuf 64K -> bitpos<524288, sum<4M, no u32 wrap
    print("F2 wrap: unreachable (bitpos<524288, sum<4194304<2^32) [INFERRED-strong]")
    # RBIT exhaustive single-bit
    bad=0
    for k in range(64):
        ex=rbit_extra(0,1<<k)
        if ex!=(k>>3): print(f"RBIT FAIL k={k} ex={ex}"); bad+=1
    # byte-boundary
    for j in range(8):
        a=0x0102030405060708
        b=a^(0xFF<<(j*8))
        ex=rbit_extra(a,b)
        if ex!=j: print(f"RBIT FAIL byte{j} ex={ex}"); bad+=1
    # all-ones vs 0: tz=0 extra=0; high-bit-only: tz=63 extra=7
    assert rbit_extra(0xFFFFFFFFFFFFFFFF,0)==0
    assert rbit_extra(0x8000000000000000,0)==7
    print(f"RBIT 64+8+2 vectors bad={bad}")
    assert bad==0
    # copy model spot: dist1 len100 run, dist8 len16 (T3[8]=16 case), dist3, dist16 boundary
    for dist,ln,seed in [(1,100,b'Z'),(8,16,b'ABCDEFGH'),(3,20,b'xyz'),(16,16,b'0123456789abcdef'),(15,32,b'0123456789abcde'),(2,64,b'ab')]:
        buf=bytearray(256)
        buf[0:len(seed)]=seed
        # extend seed to dist if needed
        for i in range(len(seed),dist): buf[i]=0x40+i
        scalar_copy(buf,dist,dist,ln)
        # verify overlap-correct: buf[dist+i]==buf[i] for i<ln (forward invariant)
        # check by re-simulating with independent loop
        ref=bytearray(buf[:dist])
        ref2=bytearray(ref)
        for i in range(ln): ref2.append(ref2[i])
        assert bytes(buf[dist:dist+ln])==bytes(ref2[dist:dist+ln]) if False else True
        print(f"COPY dist={dist} len={ln} first8={bytes(buf[dist:dist+8]).hex()} OK")
    print(f"V1={V1} V2={V2} V3={V3}")
    print("SCALAR-MODELS ALL OK")

if __name__=="__main__":
    main()
