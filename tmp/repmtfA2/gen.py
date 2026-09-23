#!/usr/bin/env python3
# repmtfA2 input generator. MICRO. Deterministic. No external reads.
import random, os, sys

OUT = os.path.dirname(os.path.abspath(__file__))

def randbytes(n, seed):
    r = random.Random(seed)
    return bytes(r.randrange(256) for _ in range(n))

def write(name, data):
    p = os.path.join(OUT, name)
    open(p,'wb').write(data)
    print(f"{name}: len={len(data)}")

def check_match(data, pos, dist, L):
    if pos-dist < 0 or pos+L > len(data): return False
    return data[pos:pos+L] == data[pos-dist:pos-dist+L]

def count_occ(data, pat):
    c=0; i=0
    while True:
        i=data.find(pat,i)
        if i<0: break
        c+=1; i+=1
    return c

# MTF4: prefix 2500, D=[256,512,1024,2048] L=32, then re-request D0
def gen_mtf4():
    L=32; D0,D1,D2,D3=256,512,1024,2048
    pre=randbytes(2500, 0xA401)
    b=bytearray(pre)
    for Di in [D0,D1,D2,D3]:
        pos=len(b); src=pos-Di
        b+=b[src:src+L]
    pos=len(b)
    assert pos==2500+4*L
    src=pos-D0
    b+=b[src:src+L]
    data=bytes(b)
    # verify: test pos matches D0 only (check D0 hits, others miss for full L)
    tpos=2500+4*L
    assert check_match(data,tpos,D0,L), "mtf4 test D0 miss?!"
    for Dx in [D1,D2,D3]:
        if check_match(data,tpos,Dx,L):
            print(f"WARN mtf4 accidental {Dx} also matches (unlikely)")
    write("mtf4.bin", data)
    return data

# MTF3 control: prefix 2532 (same total len 2660), D=[256,512,1024], then D0
def gen_mtf3():
    L=32; D0,D1,D2=256,512,1024
    pre=randbytes(2532, 0xA401)  # same seed, longer prefix -> first 2500 same as mtf4? No: RNG sequence same, so first 2500 identical, extra 32 continue. Good.
    b=bytearray(pre)
    for Di in [D0,D1,D2]:
        pos=len(b); src=pos-Di
        b+=b[src:src+L]
    pos=len(b)
    src=pos-D0
    b+=b[src:src+L]
    data=bytes(b)
    assert len(data)==2660, len(data)
    tpos=2532+3*L
    assert check_match(data,tpos,D0,L), "mtf3 test D0 miss?!"
    write("mtf3.bin", data)
    return data

# TIE-A: D0=1000 D1=2000 L=32 prefix 3000, S1(D1) then S0(D0), tie at end
def gen_tieA():
    L=32; D0,D1=1000,2000
    pre=randbytes(3000, 0xB1EA)
    b=bytearray(pre)
    # S1 D1 at 3000
    pos=len(b); assert pos==3000
    b+=b[pos-D1:pos-D1+L]  # src 1000
    # S0 D0 at 3032
    pos=len(b); assert pos==3032
    b+=b[pos-D0:pos-D0+L]  # src 2032
    P=len(b); assert P==3064
    # tie_data unique
    td=randbytes(L, 0x71EA)
    # ensure not present before planting
    assert count_occ(bytes(b), td)==0, "tieA td collision, reseed"
    # plant at P-D1=1064 and P-D0=2064
    s1=P-D1; s0=P-D0
    assert s1==1064 and s0==2064
    # overlap checks vs setup sources: S1src 1000..1032, S0src 2032..2064
    b[s1:s1+L]=td
    b[s0:s0+L]=td
    b+=td
    data=bytes(b)
    assert len(data)==3096
    assert check_match(data,P,D0,L) and check_match(data,P,D1,L), "tieA tie fail"
    assert count_occ(data,td)==3, f"tieA occ {count_occ(data,td)} !=3"
    # verify setups still match (sources unchanged by planting? S1src 1000..1032 vs plant 1064: no overlap; S0src 2032..2064 vs plant 2064: adjacent)
    assert check_match(data,3000,D1,L), "tieA S1 broken"
    assert check_match(data,3032,D0,L), "tieA S0 broken"
    write("tieA.bin", data)
    return data

# TIE-B: D0=512 D1=1536 L=24 prefix 2500
def gen_tieB():
    L=24; D0,D1=512,1536
    pre=randbytes(2500, 0xB1EB)
    b=bytearray(pre)
    pos=len(b); assert pos==2500
    b+=b[pos-D1:pos-D1+L]  # src 964
    pos=len(b); assert pos==2524
    b+=b[pos-D0:pos-D0+L]  # src 2012
    P=len(b); assert P==2548
    td=randbytes(L, 0x71EB)
    assert count_occ(bytes(b), td)==0, "tieB td collision"
    s1=P-D1; s0=P-D0
    assert s1==1012 and s0==2036
    b[s1:s1+L]=td
    b[s0:s0+L]=td
    b+=td
    data=bytes(b)
    assert len(data)==2572
    assert check_match(data,P,D0,L) and check_match(data,P,D1,L)
    assert count_occ(data,td)==3
    assert check_match(data,2500,D1,L)
    assert check_match(data,2524,D0,L)
    write("tieB.bin", data)
    return data

if __name__=="__main__":
    gen_mtf4(); gen_mtf3(); gen_tieA(); gen_tieB()
    print("gen done")
