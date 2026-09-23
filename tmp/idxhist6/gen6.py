#!/usr/bin/env python3
# gen6: corpora for idxhist6. terse. own patterns, documented.
# periodic byte[i] = i % period. rand = Random(seed).randbytes.
import random, os, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs")
os.makedirs(OUT, exist_ok=True)
MAXF = 64
n = 0
def w(name, data):
    global n
    assert n < MAXF, "bound files"
    assert len(data) <= (64 << 20), "bound size"
    p = os.path.join(OUT, name)
    open(p, "wb").write(bytes(data))
    n += 1
    print(f"{name} {len(data)}")
def per(p, L):
    assert 1 <= p <= 256 and L <= 65536
    return [(i % p) & 0xFF for i in range(L)]
def rnd(L, seed):
    return list(random.Random(seed).randbytes(L))
# calibrators (pure)
for p, L in [(21,4096),(24,4096),(32,4096),(4,4096),(8,4096),(6,4096),(16,4096)]:
    w(f"pure{p}_{L//1024}k.bin", per(p, L))
# cell13 base + neighbors
w("p21p4_4k.bin", per(21,2048)+per(4,2048))
for a,b,tag in [(20,4,"p20p4_4k"),(22,4,"p22p4_4k"),(21,3,"p21p3_4k"),(21,5,"p21p5_4k"),(21,6,"p21p6_4k")]:
    w(f"{tag}.bin", per(a,2048)+per(b,2048))
w("p21p4_2k.bin", per(21,1024)+per(4,1024))
w("p21p4_8k.bin", per(21,4096)+per(4,4096))
# cell15 base + neighbors
w("p24p8_8k.bin", per(24,4096)+per(8,4096))
for a,b,tag in [(23,8,"p23p8_8k"),(25,8,"p25p8_8k"),(24,7,"p24p7_8k"),(24,9,"p24p9_8k"),(24,4,"p24p4_8k"),(24,16,"p24p16_8k")]:
    w(f"{tag}.bin", per(a,4096)+per(b,4096))
w("p24p8_4k.bin", per(24,2048)+per(8,2048))
w("p24p8_16k.bin", per(24,8192)+per(8,8192))
# cell18 base + neighbors (seed 0xC18 default)
w("rand2K_p21_4k_s0.bin", rnd(2048,0xC18)+per(21,2048))
for s in (1,2,3):
    w(f"rand2K_p21_4k_s{s}.bin", rnd(2048,s)+per(21,2048))
w("rand1K_p21_3k_s0.bin", rnd(1024,0xC18)+per(21,2048))
w("rand3K_p21_5k_s0.bin", rnd(3072,0xC18)+per(21,2048))
w("rand2K_p20_4k_s0.bin", rnd(2048,0xC18)+per(20,2048))
w("rand2K_p22_4k_s0.bin", rnd(2048,0xC18)+per(22,2048))
print(f"done {n} files")
