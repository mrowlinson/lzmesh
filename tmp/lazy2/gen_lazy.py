#!/usr/bin/env python3
"""gen_lazy.py — build inputs with specified matches via union-find.
Usage: python3 gen_lazy.py <seed>
Constructs lazy A test: p=100 Lp=9 Dp=20; p+1=101 Lh=30 Dh=70; len 131.
Enforces equalities, checks inequalities + no accidental 9+ in prefix.
"""
import random, sys
seed = int(sys.argv[1]) if len(sys.argv)>1 else 0
random.seed(seed)
N=131
p=100; Lp=9; Dp=20
q=101; Lh=30; Dh=70
parent=list(range(N))
def find(a):
    while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
    return a
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb: parent[rb]=ra
# equalities
for i in range(Lp): union(p+i, p-Dp+i)
for i in range(Lh): union(q+i, q-Dh+i)
# check inequalities are in different classes (else unsatisfiable)
checks=[(p+Lq if False else None)]  # placeholder
ineqs=[(p+Lq-1+1, p-Dp+Lp) if False else (p+Lp, p-Dp+Lp),  # 109 != 89 (Dp stop)
       (p, q-Dh-1),  # 100 != 30 (prevent Dh at p)
       # Dh stop not needed (ends at input end)
       ]
# also need 89 != 39? implied by 109!=89 + 109==39 (via Dh: 109-70=39). Check 109==39?
print('109 find',find(109),'39 find',find(39),'same?',find(109)==find(39))
for a,b in ineqs:
    print(f'ineq {a}!={b}: same_class={find(a)==find(b)}')
    if find(a)==find(b):
        print('UNSAT'); sys.exit(1)
# assign bytes: each class random, ensure ineqs differ
cls={find(i) for i in range(N)}
cval={c: random.randrange(256) for c in cls}
for a,b in ineqs:
    ca,cb=find(a),find(b)
    if cval[ca]==cval[cb]:
        cval[cb]=(cval[cb]+1)%256
inp=bytes(cval[find(i)] for i in range(N))
# verify match lengths
def mlen(pos):
    best=0; bestd=None
    for d in range(1,pos+1):
        if pos-d<0: continue
        l=0
        while pos+l<N and inp[pos+l]==inp[pos-d+l]: l+=1
        if l>best: best=l; bestd=d
    return best,bestd
for pos in [81,100,101]:
    print(pos, mlen(pos))
# check prefix accidental 9+ (1..99 except 81 which should be 8)
bad=[]
for pos in range(1,100):
    bl,bd=mlen(pos)
    if bl>=9: bad.append((pos,bl,bd))
print('prefix9+', bad[:10], 'count', len(bad))
if bad:
    print('SEED BAD (accidental)'); sys.exit(2)
# check intended
b100=mlen(100); b101=mlen(101)
print('p100',b100,'expect (9,20)')
print('p101',b101,'expect (30,70)')
if b100!=(9,20) or b101!=(30,70):
    print('SEED BAD (intended mismatch)'); sys.exit(3)
open(f'lazyA_s{seed}.bin','wb').write(inp)
print(f'WROTE lazyA_s{seed}.bin')
