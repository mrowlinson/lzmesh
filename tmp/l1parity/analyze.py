# analyze.py — compare pred vs meas. Oracle: HIT iff L1T>L1C (L1 immediate-take costs bytes).
import csv
rows=list(csv.DictReader(open("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/results.csv")))
def meas(r):
    d=int(r["L1T"])-int(r["L1C"])
    return ("HIT" if d>0 else ("MISS" if d==0 else "INV?%d"%d)),d
ok=0; bad=[]
for r in rows:
    m,d=meas(r)
    pred=r["pred"]
    good=(m==pred)
    if good: ok+=1
    else: bad.append((r["id"],r["P"],r["L"],r["d"],r["anchor"],pred,m,d,r["L1T"],r["L1C"],r["L0T"]))
print("total",len(rows),"ok",ok,"bad",len(bad))
# breakdown by group
from collections import Counter
c=Counter()
for r in rows:
    g=r["id"].split("-")[0][0] if "-" in r["id"] else r["id"][0]
    m,d=meas(r)
    c[(g,"ok" if m==r["pred"] else "bad")]+=1
print(c)
print("--- bad cells ---")
for b in bad[:60]:
    print(b)
# A-sweep deltas around transitions
print("--- A deltas 255..270 ---")
for r in rows[:16]:
    m,d=meas(r); print(r["id"],r["pred"],m,d,r["L1T"],r["L1C"])
print("--- A deltas 505..525 ---")
for r in rows:
    if r["id"].startswith("A-"):
        p=int(r["P"])
        if 505<=p<=525:
            m,d=meas(r); print(r["id"],r["pred"],m,d,r["L1T"],r["L1C"])
print("--- B/C/D ---")
for r in rows:
    if r["id"][0] in "BCD":
        m,d=meas(r); print(r["id"],r["P"],r["L"],r["d"],r["anchor"],r["pred"],m,d,r["L1T"],r["L1C"])
# MOK check
mok=sum(1 for r in rows if r["mokL1T"]=="1" and r["mokL0T"]=="1" and r["mokL1C"]=="1")
print("MOK all3:",mok,"/",len(rows))
