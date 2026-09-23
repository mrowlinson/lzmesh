#!/usr/bin/env python3
"""lazyE: p100 L3 Dp20; q101 L30 Dh70(fresh). N=131. No early."""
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
for i in range(3): union(100+i,80+i)
for i in range(30): union(101+i,31+i)
ineqs=[(103,83),(100,30)]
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
print('100',mlen(100),'101',mlen(101))
bad3=[(pos,)+mlen(pos) for pos in range(1,100) if mlen(pos)[0]>=3]
print('prefix3+:',bad3[:5], len(bad3))
if bad3: print('SEED BAD prefix'); sys.exit(2)
b100=mlen(100); b101=mlen(101)
if b100[0]!=3 or b101!=(30,70): print('SEED BAD intended',b100,b101); sys.exit(3)
open(f'lazyE_s{seed}.bin','wb').write(inp)
print('WROTE')
