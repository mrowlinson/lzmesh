import json, pickle, random
from r9pm import PM, mk_cmp, w23, port_cmp
FORE="tmp/portrepo/results/encbatt-r8foren/"
ties=json.load(open(FORE+"r9ties.json")); treemiss=json.load(open(FORE+"r9treemiss.json"))
qs=pickle.load(open("tmp/encbatt/r9rungs.pkl","rb"))
C = {"W+IDX": mk_cmp(None,'insert'), "LF+IDX": mk_cmp(True,'insert'),
     "W+CNT": mk_cmp(None,'count'), "LF+CNT": mk_cmp(True,'count')}
# treemiss preservation: candidate(q) must == plens (non-tie blocks)
print("=== treemiss preservation (want 18/18 == plens) ===")
for name,cmp in C.items():
    m=sum(1 for t in treemiss if PM(t["freq"],len(t["freq"])).solve(qs[(t["tag"],t["blk"])][0],cmp)==t["plens"])
    print(f"  {name}: {m}/18")
# ties reconfirm
print("=== ties (want 37/37 == olens) ===")
for name,cmp in C.items():
    m=sum(1 for t in ties if PM(t["freq"],len(t["freq"])).solve(qs[(t["tag"],t["blk"])][0],cmp)==t["olens"])
    print(f"  {name}: {m}/18".replace("/18","/37"))
# fuzz: inter-candidate agreement + candidate-vs-port (cost tie when differ?)
random.seed(9)
def rfreq(nsym, lo=1, hi=60):
    return [random.randint(lo,hi) if random.random()<0.7 else 0 for _ in range(nsym)]
print("=== fuzz 256sym x400, q in 4..10 ===")
dis12=[]; dis13=[]; disagree_port=0; nontie=0
names=list(C)
for trial in range(400):
    f=rfreq(256); q=random.randint(4,10)
    outs={}
    for nm,cm in C.items():
        outs[nm]=PM(f,256).solve(q,cm)
    # port ref
    pr=PM(f,256).solve(q,port_cmp)
    vals=[outs[nm] for nm in names]
    if not all(v==vals[0] for v in vals):
        key=tuple(0 if v is None else 1 for v in vals)
        dis12.append((trial,q))
    cand=outs["W+IDX"]
    if cand is not None and pr is not None and cand!=pr:
        disagree_port+=1
        co=sum(f[i]*cand[i] for i in range(256)); cp=sum(f[i]*pr[i] for i in range(256))
        if co!=cp:
            nontie+=1
            if nontie<4: print(f"  NONTIE trial={trial} q={q} co={co} cp={cp}")
print(f"  inter-candidate disagreements: {len(dis12)}/400 {dis12[:8]}")
print(f"  W+IDX vs port disagreements: {disagree_port}/400, nontie: {nontie}")
# small-alpha fuzz (textlike-like: 20 syms)
print("=== fuzz 20sym x400 ===")
d2=0; dp2=0; nt2=0
for trial in range(400):
    f=[0]*256
    for s in random.sample(range(256),20): f[s]=random.randint(1,40)
    q=random.randint(3,7)
    outs={nm: PM(f,256).solve(q,cm) for nm,cm in C.items()}
    vals=list(outs.values())
    if not all(v==vals[0] for v in vals): d2+=1
    cand=outs["W+IDX"]; pr=PM(f,256).solve(q,port_cmp)
    if cand is not None and pr is not None and cand!=pr:
        dp2+=1
        if sum(f[i]*cand[i] for i in range(256))!=sum(f[i]*pr[i] for i in range(256)): nt2+=1
print(f"  inter-candidate disagree: {d2}/400; vs-port: {dp2}/400 nontie={nt2}")
