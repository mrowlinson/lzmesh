#!/usr/bin/env python3
# gen2.py — phase2: compressible-but-literal-heavy feeds.
import random
def w(name,b):
    open(name,'wb').write(b); print(f"{name} {len(b)}")
# alphabet-restricted random (Huffman-compressible, few matches): alph 4/16/64, 100K/200K
for alph in [4,16,64]:
    for kb in [100,200]:
        R=random.Random(0xA100+alph)
        # sequential bytes from small alphabet values 0..alph-1 -> map to 'A'+v? keep byte values small
        b=bytes(R.randrange(alph) for _ in range(kb*1024))
        w(f"d_alph{alph}_{kb}k.bin", b)
# sparse-noise zeros: 100K zeros with 2% random bytes (matches + literals)
R=random.Random(0xBEEF)
b=bytearray(100*1024)
for i in range(len(b)):
    if R.random()<0.02: b[i]=R.randrange(256)
w("d_noise2_100k.bin", bytes(b))
# adv v2: random prefix + LONG tail match (copy from start), force COMP w/ huge litc
R2=random.Random(0xAD2)
randbig=R2.randbytes(80000)
for n,l in [(50000,5000),(55000,8000),(60000,2000),(60000,5000),(62000,1000),(62000,3000)]:
    pre=randbig[:n]; tail=randbig[:l]
    w(f"e_adv_N{n}_L{l}.bin", pre+tail)
# two-segment: rand half + match + rand half + match (multi-token?)
R3=random.Random(0xE33)
r3=R3.randbytes(70000)
seg = r3[:30000]+r3[:2000]+r3[30000:60000]+r3[30000:32000]
w("e_2seg.bin", seg)
# period-64 noisy: base period 64 + 5% noise, 150K (forces multi COMP?)
R4=random.Random(0xF44)
base=bytes(i%64 for i in range(150*1024))
ba=bytearray(base)
for i in range(len(ba)):
    if R4.random()<0.05: ba[i]=R4.randrange(256)
w("d_per64n5_150k.bin", bytes(ba))
print("done2")
