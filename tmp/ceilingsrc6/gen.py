import random,sys,os
# usage: gen.py <seed> <alph> <size> <outfile>
seed=int(sys.argv[1]); alph=int(sys.argv[2]); n=int(sys.argv[3]); out=sys.argv[4]
r=random.Random(seed)
b=bytes(r.randrange(alph) for _ in range(n))
open(out,'wb').write(b)
