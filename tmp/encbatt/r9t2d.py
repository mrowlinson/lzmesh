import json, pickle
from r9pm import PM, port_cmp, w23
from collections import Counter
FORE="tmp/portrepo/results/encbatt-r8foren/"
ties=json.load(open(FORE+"r9ties.json")); treemiss=json.load(open(FORE+"r9treemiss.json"))
qs=pickle.load(open("tmp/encbatt/r9rungs.pkl","rb"))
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
    hA=Counter(A[i] for i in range(ns) if f[i]); hB=Counter(B[i] for i in range(ns) if f[i])
    srt=sorted([x for x in f if x])
    r={"up":up,"tag":t["tag"],"dD":dD,"n":n,"u10":u10,"n1":n1,"n2":n2,"umax":umax,"w":w23(u10,10),"L":L,
       "nmv":len(mv),"upm":upm,"dnm":dnm,"maxf":srt[-1],"f2":srt[-2],"minf":srt[0],
       "atlimD":hA.get(L-1,0),"atlimU":hB.get(L,0),"nlenD":len(hA),"nlenU":len(hB)}
    return r
rows=[F(t,True) for t in treemiss]
for t in ties:
    q,L=qs[(t["tag"],t["blk"])]
    rows.append(F(t,q==L))
ups=[r for r in rows if r["up"]]; dns=[r for r in rows if not r["up"]]
print(f"UP={len(ups)} DN={len(dns)}")
crit=[r for r in dns if r["dD"]>=1]
print("critical DN:",[(r["tag"],r["dD"]) for r in crit])
feats=["dD","n","u10","n1","n2","umax","w","L","nmv","upm","dnm","maxf","f2","minf","atlimD","atlimU","nlenD","nlenU"]
print("\nUP ranges vs critical DN values:")
for k in feats:
    u=sorted(r[k] for r in ups)
    c=sorted(r[k] for r in crit)
    lo,hi=u[0],u[-1]
    inside=sum(1 for v in c if lo<=v<=hi)
    print(f"  {k}: UP[{lo}..{hi}] DNcrit={c} inside={inside}/3")
