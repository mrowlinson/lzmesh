#!/usr/bin/env python3
"""lazyD: early81 L7 D50; p100 L3 Dp20; q101 L30 Dh50(rep0). N=131."""
import random, sys
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
random.seed(seed)
N=131
parent=list(range(N))
def find(a):
    while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
    return a
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb: parent[rb]=ra
for i in range(7): union(81+i,31+i)
for i in range(3): union(100+i,80+i)
for i in range(30): union(101+i,51+i)
ineqs=[(88,38),(103,83),(100,50)]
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
print('51',mlen(51),'81',mlen(81),'100',mlen(100),'101',mlen(101))
bad3=[(pos,)+mlen(pos) for pos in range(1,81) if mlen(pos)[0]>=3]
print('prefix1-80 3+:',bad3)
# 51 should be 2 (safe). Others <3?
if mlen(51)[0]>=3: print('SEED BAD 51'); sys.exit(2)
bad_early=[(pos,)+mlen(pos) for pos in range(1,81) if pos!=51 and mlen(pos)[0]>=3]
print('early3+ excl51:',bad_early[:5], len(bad_early))
if bad_early: print('SEED BAD early (3+ taken?)'); sys.exit(2)
bad_mid=[(pos,)+mlen(pos) for pos in range(88,100) if mlen(pos)[0]>=3]
print('mid3+:',bad_mid[:5], len(bad_mid))
if bad_mid: print('SEED BAD mid'); sys.exit(2)
b81=mlen(81); b100=mlen(100); b101=mlen(101)
print('b81',b81,'b100',b100,'b101',b101)
if b81[0]!=7 or b100[0]!=3 or b101!=(30,50): print('SEED BAD intended'); sys.exit(3)
open(f'lazyD_s{seed}.bin','wb').write(inp)
print('WROTE')
