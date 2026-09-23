#!/usr/bin/env python3
"""lazyC: early 81 Lp7 D50; p100 Lp4 Dp20; q101 Lh30 Dh50(rep0). N=131."""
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
# early 81..87 ==31..37 (7)
for i in range(7): union(81+i,31+i)
# Dp 100..103 ==80..83 (4)
for i in range(4): union(100+i,80+i)
# Dh 101..130 ==51..80 (30)
for i in range(30): union(101+i,51+i)
ineqs=[(88,38),  # stop early 7 (88!=38)
       (104,84), # stop Dp 4 (104!=84)
       (100,50), # prevent Dh at p (100!=50)
       ]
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
bad4=[(pos,)+mlen(pos) for pos in range(1,81) if mlen(pos)[0]>=4]
print('prefix1-80 4+:',bad4)
# allow 51's 3-long? Actually 51 should be 3 (safe). Check 51 is 3, not 4+.
if mlen(51)[0]>=4: print('SEED BAD 51 early'); sys.exit(2)
# check 1..80 except 51? Actually any 4+ in 1..80 would early-take before 81. 51 is 3 (safe). Others must be <4.
bad_early=[(pos,)+mlen(pos) for pos in range(1,81) if pos!=51 and mlen(pos)[0]>=4]
print('early4+ (excl51):',bad_early)
if bad_early: print('SEED BAD early'); sys.exit(2)
# check 82..99 (between early and p) must be <4 (else take before p)
bad_mid=[(pos,)+mlen(pos) for pos in range(88,100) if mlen(pos)[0]>=4]
print('mid4+:',bad_mid)
if bad_mid: print('SEED BAD mid'); sys.exit(2)
b81=mlen(81); b100=mlen(100); b101=mlen(101)
print('b81',b81,'b100',b100,'b101',b101)
if b81[0]!=7 or b100[0]!=4 or b101!=(30,50): print('SEED BAD intended'); sys.exit(3)
open(f'lazyC_s{seed}.bin','wb').write(inp)
print('WROTE')
