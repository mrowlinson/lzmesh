#!/usr/bin/env python3
# gen.py — own generator, alph A bytes 0..A-1 uniform rand seed, prefix-consistent
import random, sys, os
def gen(path,n,alph,seed):
    r=random.Random(seed)
    b=bytes(r.randrange(alph) for _ in range(n))
    open(path,'wb').write(b)
    print(f"{path} n={n} alph={alph} seed={seed}")
if __name__=="__main__":
    # args: out.bin n alph seed (single cell)
    o,n,a,s=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    gen(o,n,a,s)
