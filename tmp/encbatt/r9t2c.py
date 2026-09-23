import json
from r9pm import PM, port_cmp, w23
from collections import Counter
FORE="tmp/portrepo/results/encbatt-r8foren/"
treemiss=json.load(open(FORE+"r9treemiss.json")); ties=json.load(open(FORE+"r9ties.json"))
def show(tag, blk, dataset):
    t=[x for x in dataset if x["tag"]==tag and x["blk"]==blk][0]
    f=t["freq"]; ns=len(f)
    u10=sum(1 for x in f if x)
    l10=PM(f,ns).solve(10,port_cmp)
    L=min(w23(u10,10),max(l10))
    print(f"=== {tag} n={t['bs']} u10={u10} L={L}")
    print(f"  freq(sorted): {sorted([x for x in f if x])}")
    for q in (L-1,L):
        ln=PM(f,ns).solve(q,port_cmp)
        hist=Counter(ln[i] for i in range(ns) if f[i])
        print(f"  q={q} hist={dict(sorted(hist.items()))}")
        # which syms at longest length?
        ml=max(ln)
        print(f"    len{ml}: {sorted([(i,f[i]) for i in range(ns) if ln[i]==ml])}")
show("s21-n127-textlike",0,treemiss)
show("s08-n128-textlike",0,ties)
show("s50-n128-textlike",0,ties)
show("s02-n128-textlike",0,treemiss)
