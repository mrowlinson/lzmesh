#!/usr/bin/env python3
"""gen.py — seed-fixed random-alphabet generator (own file).
Usage: gen.py --seed S --alpha A --size N --out PATH [--mode bytes|alpha]
  alpha: alphabet size 2..256. bytes are values 0..A-1 mapped to 0..255 range?
         For alpha==256: uniform bytes 0..255.
         For alpha<256: uniform over byte values 0..A-1 (small values).
         --mode text: map to printable letters to mimic text (A + (r % A)).
"""
import argparse, random, sys
ap=argparse.ArgumentParser()
ap.add_argument('--seed',type=int,required=True)
ap.add_argument('--alpha',type=int,required=True)
ap.add_argument('--size',type=int,required=True)
ap.add_argument('--out',type=str,required=True)
ap.add_argument('--mode',type=str,default='bytes',choices=['bytes','text'])
a=ap.parse_args()
rng=random.Random(a.seed)
n=a.size; al=a.alpha
buf=bytearray(n)
if al==256 and a.mode=='bytes':
    for i in range(n): buf[i]=rng.getrandbits(8)
elif a.mode=='text':
    base=ord('A')
    # cycle through alphabet letters; for alpha>26 wrap into A-Z,a-z,0-9 mix deterministically
    pool=[]
    import string
    chars=(string.ascii_letters+string.digits+' .,;:!?-\n')
    for i in range(al):
        pool.append(ord(chars[i%len(chars)]))
    for i in range(n): buf[i]=pool[rng.randrange(al)]
else:
    for i in range(n): buf[i]=rng.randrange(al)
open(a.out,'wb').write(buf)
print(f"wrote {a.out} size={n} alpha={al} seed={a.seed} mode={a.mode}")
