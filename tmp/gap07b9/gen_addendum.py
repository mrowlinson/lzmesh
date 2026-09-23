# Freeze ADDENDUM deck (K01-08 skip ladder, M01-04 rep-min). NO Apple contact.
import json, hashlib, math, datetime, os
from cells import cells
from predictor import predict_cell
D=os.path.dirname(os.path.abspath(__file__))
def sb_of(d): v=d+7; return max(0,v.bit_length()-1-3)
C=cells()
ids=[f"K{i:02d}" for i in range(1,9)]+[f"M{i:02d}" for i in range(1,5)]
for k in ids: open(os.path.join(D,f"{k}.bin"),"wb").write(C[k]["data"])
deck={}
md=["# GAP07B9 PREDICTIONS ADDENDUM (FROZEN BEFORE addendum validation)",
    "Follow-up to main deck: F5 skip-ladder curve + F4 rep-min pin.",
    "H-model predicts delay-0 takes + rep-iff-L>=2; addendum tests both.",
    "Freeze: %sZ"%datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S"),""]
for k in ids:
    r=predict_cell(k,C[k]["data"])
    news=[t for t in r["takes"] if t["new"]]
    row={"kind":C[k]["kind"],"n":len(C[k]["data"]),
         "sha8":hashlib.sha256(C[k]["data"]).hexdigest()[:8],
         "hb":r["hash_bits"],"ntok_pred":r["ntok"],
         "lattice":[b["raw"] for b in r["blocks"]],
         "compraw":[b["compraw"] for b in r["blocks"]],
         "takes":[(t["p"],t["mlen"],t["dist"],t["new"]) for t in r["takes"]],
         "dsym_sb":[sb_of(t["dist"]) for t in news]}
    deck[k]=row
    md.append(f"## {k} kind={row['kind']} n={row['n']} sha8={row['sha8']} hb={row['hb']}")
    md.append(f"pred lattice={row['lattice']} compraw={row['compraw']} ntok={row['ntok_pred']}")
    md.append(f"pred takes(p,mlen,dist,new)={row['takes']}")
    md.append(f"pred dsym_sb={row['dsym_sb']}\n")
pj=json.dumps(deck,sort_keys=True)
h=hashlib.sha256(pj.encode()).hexdigest()
open(os.path.join(D,"predictions_addendum.json"),"w").write(pj)
md.insert(3,f"addendum-sha256: {h}")
open(os.path.join(D,"PREDICTIONS-ADDENDUM.md"),"w").write("\n".join(md)+"\n")
print("addendum cells:",len(deck),"sha256:",h)
bad=[k for k in deck if sum(deck[k]["lattice"])!=deck[k]["n"]]
print("lattice-sum-mismatch:",bad)
for k in ids: print(k,deck[k]["takes"],deck[k]["dsym_sb"],deck[k]["compraw"])
