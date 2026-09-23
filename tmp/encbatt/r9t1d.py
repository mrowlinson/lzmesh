import json, pickle, random
from r9pm import PM, mk_cmp, port_cmp
FORE="tmp/portrepo/results/encbatt-r8foren/"
treemiss=json.load(open(FORE+"r9treemiss.json"))
qs=pickle.load(open("tmp/encbatt/r9rungs.pkl","rb"))
C=mk_cmp(None,'insert')
for t in treemiss:
    q=qs[(t["tag"],t["blk"])][0]
    cand=PM(t["freq"],len(t["freq"])).solve(q,C)
    if cand!=t["plens"]:
        f=t["freq"]
        co=sum(f[i]*cand[i] for i in range(len(f))); cp=sum(f[i]*t["plens"][i] for i in range(len(f)))
        ds=[(i,f[i],cand[i],t["plens"][i],t["olens"][i]) for i in range(len(f)) if cand[i]!=t["plens"][i]]
        print(f"{t['tag']} blk{t['blk']} q={q} cost cand={co} port={cp} tie={co==cp}")
        print(f"  diffs(sym,f,cand,port,oracle): {ds}")
# meta-size fuzz: 11 syms, q 3..5, candidate vs port cost-tie?
print("=== meta fuzz 11sym x2000 q3-5 ===")
random.seed(1); dp=0; nt=0
for tr in range(2000):
    f=[random.randint(0,60) for _ in range(11)]
    if sum(1 for x in f if x)<2: continue
    q=random.randint(3,5)
    a=PM(f,11).solve(q,C); b=PM(f,11).solve(q,port_cmp)
    if a is not None and b is not None and a!=b:
        dp+=1
        if sum(f[i]*a[i] for i in range(11))!=sum(f[i]*b[i] for i in range(11)):
            nt+=1; print("  NONTIE",f,q,a,b)
print(f"  disagree {dp}, nontie {nt}")
