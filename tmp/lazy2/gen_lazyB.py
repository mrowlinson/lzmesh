#!/usr/bin/env python3
"""lazyB: p=100 Lp=8 Dp=20; q=101 Lh=30 Dh=70; N=131. Avoid intervening 8-collision."""
import random, sys
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
random.seed(seed)
N=131; p=100; Lp=8; Dp=20; q=101; Lh=30; Dh=70
parent=list(range(N))
def find(a):
    while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
    return a
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb: parent[rb]=ra
for i in range(Lp): union(p+i,p-Dp+i)
for i in range(Lh): union(q+i,q-Dh+i)
ineqs=[(p+Lp,p-Dp+Lp),(p,q-Dh-1)]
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
print('81',mlen(81),'100',mlen(100),'101',mlen(101))
bad=[(pos,)+mlen(pos) for pos in range(1,100) if mlen(pos)[0]>=9]
print('prefix9+',bad)
if bad: print('SEED BAD prefix'); sys.exit(2)
# also check for 8+ in prefix? parser takes 8, so any 8+ early would take. Check.
bad8=[(pos,)+mlen(pos) for pos in range(1,100) if mlen(pos)[0]>=8]
print('prefix8+',bad8)
if bad8: print('SEED BAD prefix8 (would early-take)'); sys.exit(2)
b100=mlen(100); b101=mlen(101)
print('p100',b100,'p101',b101)
if b100[0]!=8 or b101!=(30,70): print('SEED BAD intended'); sys.exit(3)
open(f'lazyB_s{seed}.bin','wb').write(inp)
print('WROTE')
