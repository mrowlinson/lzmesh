import json, pickle
from r9pm import PM, port_cmp, w23
from collections import Counter
from itertools import combinations
FORE="tmp/portrepo/results/encbatt-r8foren/"
ties=json.load(open(FORE+"r9ties.json")); treemiss=json.load(open(FORE+"r9treemiss.json"))
qs=pickle.load(open("tmp/encbatt/r9rungs.pkl","rb"))
import sys
sys.path.insert(0,"tmp/encbatt")
# reuse runginfo from r9t2b via import (it prints; suppress)
import io, contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    import r9t2b as T
rows=[]
for t in treemiss: rows.append((T.analyze(t,True)))
for t in ties:
    q,L=qs[(t["tag"],t["blk"])]
    rows.append(T.analyze(t,q==L))
# analyze -> (tag,blk,up,L,dD,dH,tot,qmD,qmU,nzD,nzU,mv)
sub=[r for r in rows if r[4]>=1]
print(f"dD>=1: UP={sum(1 for r in sub if r[2])} DN={sum(1 for r in sub if not r[2])}")
ID={5:"dH",6:"tot",7:"qmD",8:"qmU",9:"nzD",10:"nzU"}
print("critical DN rows:")
for r in sub:
    if not r[2]: print(f"  {r[0]} dD={r[4]} dH={r[5]} tot={r[6]} qm={r[7]}->{r[8]} nz={r[9]}->{r[10]}")
print("UP ranges:")
for i,nm in ID.items():
    u=sorted(r[i] for r in sub if r[2])
    print(f"  {nm}: UP[{u[0]}..{u[-1]}]")
# stump+pair search incl these
feats=list(ID.items())
res=[]
for i,nm in feats:
    for t in sorted(set(r[i] for r in sub)):
        for op in (">=","<="):
            f=lambda r: r[i]>=t if op==">=" else r[i]<=t
            dh=sum(1 for r in sub if not r[2] and f(r)); uh=sum(1 for r in sub if r[2] and f(r))
            res.append(((3-dh)+uh,f"DN iff {nm}{op}{t} dn{dh}/3 up{uh}"))
res.sort()
for e in res[:6]: print(f"  err={e[0]} {e[1]}")
