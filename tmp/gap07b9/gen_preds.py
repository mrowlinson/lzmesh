# Freeze PREDICTIONS deck. NO Apple contact here: predictor + cells only.
import json, hashlib, math, datetime, os
from cells import cells
from predictor import predict_cell
D=os.path.dirname(os.path.abspath(__file__))

def sb_of(d): v=d+7; return max(0,v.bit_length()-1-3)

C=cells()
# write .bin inputs
for k in sorted(C):
    open(os.path.join(D,f"{k}.bin"),"wb").write(C[k]["data"])
deck={}
md=["# GAP07B9 PREDICTIONS deck (FROZEN BEFORE validation)",
    "Model FINDER-SCRATCH-1 (H1-H8, see predictor.py header).",
    "Freeze: %sZ"%datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S"),
    "Comparators: LATTICE exact raw-list; COMPRAW per-block tag; TAKES token-list (all-RAW)",
    " else footer tc/lic+dsym-sb; V-disc probe-sb; S HIT/MISS; MOK validity gate.",
    ""]
for k in sorted(C):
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
    md.append(f"pred dsym_sb(new-dist order)={row['dsym_sb']}")
    md.append("")
pj=json.dumps(deck,sort_keys=True)
h=hashlib.sha256(pj.encode()).hexdigest()
open(os.path.join(D,"predictions.json"),"w").write(pj)
md.insert(3,f"deck-sha256: {h}")
open(os.path.join(D,"PREDICTIONS.md"),"w").write("\n".join(md)+"\n")
print("cells:",len(deck),"deck-sha256:",h)
# lattice sum check
bad=[k for k in deck if sum(deck[k]["lattice"])!=deck[k]["n"]]
print("lattice-sum-mismatch:",bad)
