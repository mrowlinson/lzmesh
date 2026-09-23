#!/usr/bin/env python3
"""lazyF: +2 test. early81 L7 D50; p100 L3 Dp20; p+1=101 weak; p+2=102 L30 Dh50(rep0). N=132."""
import random, sys
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
random.seed(seed)
N=132
parent=list(range(N))
def find(a):
    while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
    return a
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb: parent[rb]=ra
for i in range(7): union(81+i,31+i)
for i in range(3): union(100+i,80+i)
for i in range(30): union(102+i,52+i)
ineqs=[(88,38),(103,83),(100,50),(101,51)]
# 101!=51 to prevent Dh at p+1? At 101, via 50: 101-50=51. 101==81==31. 51 filler? Actually 51 is...? Dh source 52..81, 51 preceding. Ensure 101!=51 (else 101 would have rep0 match? 101==51 would give 1-long? Actually need to prevent 3+ at 101. 101==81==31 (2-long via Dp? 101..102 (2) ==81..82 (2). 103 vs 83? 103==53? (Dh: 103-50=53). 83==33? (early). Ensure 103!=83 (already ineqs). Good. 101!=51 ensures no rep0 at 101 (1-long? Actually 101 vs 51 mismatch ensures rep0 length 0 at 101. Good.)
for a,b in ineqs:
    print(f'ineq {a}!={b} same={find(a)==find(b)}')
    if find(a)==find(b): print('UNSAT'); sys.exit(1)
cls={find(i) for i in range(N)}
cval={c:random.randrange(256) for c in cls}
for a,b in ineqs:
    ca,cb=find(a),find(b)
    if cval[ca]==cval[cb]: cval[cb]=(cval[cb]+1)%256
inp=bytes(cval[find(i)] for i in range(N))
def mlen(pos):
    best=0; bd=None
    for d in range(1,pos+1):
        l=0
        while pos+l<N and inp[pos+l]==inp[pos-d+l]: l+=1
        if l>best: best=l; bd=d
    return best,bd
print('100',mlen(100),'101',mlen(101),'102',mlen(102))
bad3=[(pos,)+mlen(pos) for pos in list(range(1,81))+list(range(88,100)) if mlen(pos)[0]>=3]
print('prefix3+:',bad3[:5], len(bad3))
if bad3: print('SEED BAD prefix'); sys.exit(2)
bad_mid=[(pos,)+mlen(pos) for pos in range(88,100) if mlen(pos)[0]>=3]
print('mid3+:',bad_mid)
if bad_mid: print('SEED BAD mid'); sys.exit(2)
b100=mlen(100); b101=mlen(101); b102=mlen(102)
print('b100',b100,'b101',b101,'b102',b102)
if b100[0]!=3 or b101[0]>=3 or b102!=(30,50): print('SEED BAD intended'); sys.exit(3)
open(f'lazyF_s{seed}.bin','wb').write(inp)
print('WROTE')
