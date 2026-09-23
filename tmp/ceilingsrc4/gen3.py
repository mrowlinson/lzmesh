#!/usr/bin/env python3
# gen3.py — phase3: max-tot hunt + levels + 3seg.
import random
def w(name,b):
    open(name,'wb').write(b); print(f"{name} {len(b)}")
# high alph (max litc hunt): 96/128/192, 200k
for alph in [96,128,192]:
    R=random.Random(0xB100+alph)
    w(f"f_alph{alph}_200k.bin", bytes(R.randrange(alph) for _ in range(200*1024)))
# 500k alph16/4 (many steady blocks)
for alph in [4,16]:
    R=random.Random(0xC500+alph)
    w(f"f_alph{alph}_500k.bin", bytes(R.randrange(alph) for _ in range(500*1024)))
# alt seeds alph16 200k x3
for s in [1,2,3]:
    R=random.Random(0xD000+s)
    w(f"f_seed{s}_200k.bin", bytes(R.randrange(16) for _ in range(200*1024)))
# 3seg: 3x (30k rand + 2k match) -> multi middle-COMP?
R3=random.Random(0xE33)
r3=R3.randbytes(100000)
seg=r3[:30000]+r3[:2000]+r3[30000:60000]+r3[30000:32000]+r3[60000:90000]+r3[60000:62000]
w("f_3seg.bin", seg)
# text-like: 200k from 64-word dict + spaces (compressible, literal-heavy?)
RW=random.Random(0xF00D)
words=[bytes(RW.randrange(26)+97 for _ in range(RW.randrange(2,9))) for _ in range(64)]
out=bytearray()
while len(out)<200*1024:
    out+=RW.choice(words)+b" "
w("f_text_200k.bin", bytes(out[:200*1024]))
print("done3")
