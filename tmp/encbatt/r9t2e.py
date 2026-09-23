import json, pickle
from r9pm import PM, port_cmp, w23
from collections import Counter
from itertools import combinations
FORE="tmp/portrepo/results/encbatt-r8foren/"
ties=json.load(open(FORE+"r9ties.json")); treemiss=json.load(open(FORE+"r9treemiss.json"))
qs=pickle.load(open("tmp/encbatt/r9rungs.pkl","rb"))
exec(open("tmp/encbatt/r9t2d.py").read().split("rows=[F")[0].split("def F")[0])  # reuse imports only
def F(t, up):
    f=t["freq"]; ns=len(f); n=t["bs"]
    u10=sum(1 for x in f if x)
    n1=sum(1 for x in f if x==1); n2=sum(1 for x in f if x in (1,2))
    l10=PM(f,ns).solve(10,port_cmp); umax=max(l10)
    L=min(w23(u10,10),umax); L=max(2,min(10,L))
    A=PM(f,ns).solve(L-1,port_cmp); B=PM(f,ns).solve(L,port_cmp)
    dD=sum(f[i]*(A[i]-B[i]) for i in range(ns))
    mv=[(f[i],A[i],B[i]) for i in range(ns) if A[i]!=B[i]]
    upm=sum(x[0] for x in mv if x[2]>x[1]); dnm=sum(x[0] for x in mv if x[2]<x[1])
    nup=sum(1 for x in mv if x[2]>x[1]); ndn=sum(1 for x in mv if x[2]<x[1])
    hA=Counter(A[i] for i in range(ns) if f[i]); hB=Counter(B[i] for i in range(ns) if f[i])
    srt=sorted([x for x in f if x])
    return {"up":up,"tag":t["tag"],"dD":dD,"n":n,"u10":u10,"n1":n1,"n2":n2,"umax":umax,"L":L,
       "nmv":len(mv),"nup":nup,"ndn":ndn,"upm":upm,"dnm":dnm,"maxf":srt[-1],"f2":srt[-2],
       "atlimD":hA.get(L-1,0),"atlimU":hB.get(L,0),"nlenD":len(hA),"nlenU":len(hB)}
rows=[F(t,True) for t in treemiss]
for t in ties:
    q,L=qs[(t["tag"],t["blk"])]
    rows.append(F(t,q==L))
# restrict to dD>=1 (dD<=0 -> DOWN fixed): 44 UP + 3 DN
sub=[r for r in rows if r["dD"]>=1]
print(f"dD>=1 subset: UP={sum(1 for r in sub if r['up'])} DN={sum(1 for r in sub if not r['up'])}")
feats=["n","u10","n1","n2","umax","L","nmv","nup","ndn","upm","dnm","maxf","f2","atlimD","atlimU","nlenD","nlenU","dD"]
# single-threshold stumps: DOWN iff f>=t or f<=t; err = UP caught + DN missed
print("=== best single stumps (err, rule) ===")
res=[]
for k in feats:
    vals=sorted(set(r[k] for r in sub))
    for t in vals:
        for op in (">=","<="):
            dn_hit=sum(1 for r in sub if not r["up"] and ((r[k]>=t) if op==">=" else (r[k]<=t)))
            up_hit=sum(1 for r in sub if r["up"] and ((r[k]>=t) if op==">=" else (r[k]<=t)))
            err=(3-dn_hit)+up_hit
            res.append((err,f"DN iff {k}{op}{t} (dn{dn_hit}/3 up{up_hit})"))
res.sort()
for e in res[:8]: print(f"  err={e[0]} {e[1]}")
# pairwise AND of stumps
print("=== best AND-pairs ===")
stumps=[]
for k in feats:
    for t in sorted(set(r[k] for r in sub)):
        stumps.append((k,">=",t)); stumps.append((k,"<=",t))
def fire(r,s):
    k,op,t=s
    return r[k]>=t if op==">=" else r[k]<=t
best=[]
for a,b in combinations(stumps,2):
    dn_hit=sum(1 for r in sub if not r["up"] and fire(r,a) and fire(r,b))
    if dn_hit<3: continue
    up_hit=sum(1 for r in sub if r["up"] and fire(r,a) and fire(r,b))
    best.append((up_hit,a,b))
best.sort()
for u,a,b in best[:8]: print(f"  UP-fp={u} DN iff {a} AND {b}")
print(f"  pairs catching 3/3 DN: {len(best)}")
