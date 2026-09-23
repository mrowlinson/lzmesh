# GAP07B9 scoring: predictions.json vs meas/*.json. Comparators frozen in PREDICTIONS.md.
import json, os, re
D=os.path.dirname(os.path.abspath(__file__))
deck=json.load(open(os.path.join(D,"predictions.json")))
def load(cid): return json.load(open(os.path.join(D,"meas",f"{cid}.json")))
def parse_walk(w):
    toks=re.findall(r"(R\d+|C\d+)",w); return toks
def parse_toks(t):
    m=re.findall(r"\(lit(\d+),mlen(\d+),(new|rep)(-?\d+)?\)",t); return m
def parse_dsym(t):
    return re.findall(r"([0-9a-f]{2})\(sb(\d+)\)",t)
def parse_footer(t):
    m=re.search(r"fl=([0-9a-f]{4}) tc=(\d+) lc=(\d+) lic=(\d+) dc=(\d+) m=(\d)(\d)(\d)(\d)",t)
    return m.groups() if m else None
res={}
for cid in sorted(deck):
    p=deck[cid]; m=load(cid); r={"mok":m["mok"],"exact":m["exact"]}
    mw=parse_walk(m["walk"])
    # lattice: meas sizes
    msizes=[int(x[1:]) for x in mw]; mt=[x[0] for x in mw]
    plat=p["lattice"]; pcr=[c[0] for c in p["compraw"]]
    r["lat_ok"]=(msizes==plat); r["cr_ok"]=([("C" if t=="C" else "R") for t in mt]==pcr)
    r["meas_walk"]=mw
    ft=parse_footer(m["tok"]) if m["tok"] else None
    ds=parse_dsym(m["tok"]) if m["tok"] else []
    tk=parse_toks(m["tok"]) if m["tok"] else []
    r["meas_tc"]=int(ft[1]) if ft else None; r["meas_lic"]=int(ft[3]) if ft else None
    r["meas_dsb"]=[int(x[1]) for x in ds]
    # pred lits + trail
    takes=p["takes"]
    if takes:
        last_end=takes[-1][0]+takes[-1][1]
        trail=p["n"]-last_end
        pred_lits=sum(t[1] if False else 0 for t in takes)  # placeholder
        # litruns not stored; recompute cumulative: p[i] - prev_end
        prev=1; litruns=[]
        for (pp,ml,dd,nw) in takes:
            litruns.append(pp-prev); prev=pp+ml
        pred_lits=sum(litruns)+1+trail
    else:
        trail=p["n"]-1; litruns=[]; pred_lits=p["n"]
    r["trail"]=trail; r["pred_lits"]=pred_lits
    r["tc_adj"]=len(takes)+(1 if trail>0 and m["nblocks"]==1 and mt and mt[0]=="C" else 0)
    # takes verdict
    if tk:  # full token parse (S cells)
        ok = len(tk)==len(takes)
        prev=1
        for i,(lit,ml,ty,ri) in enumerate(tk):
            if i>=len(takes): ok=False; break
            pp,pm,pd,pn=takes[i]
            if int(lit)!=(pp-prev) or int(ml)!=pm: ok=False
            isnew=(ty=="new")
            if isnew!=(pn==1): ok=False
            prev=pp+pm
        # terminator: tc includes it iff trail>0
        if r["meas_tc"]!=r["tc_adj"]: ok=False
        r["takes_ok"]=ok; r["takes_via"]="tokens"
    elif ft and mt==["C"]:
        ok=True
        if r["meas_dsb"]!=p["dsym_sb"]: ok=False
        if r["meas_lic"]!=pred_lits: ok=False
        if r["meas_tc"]!=r["tc_adj"]: ok=False
        r["takes_ok"]=ok; r["takes_via"]="footer"
        r["strict_tc_ok"]=(r["meas_tc"]==len(takes))
    else:
        r["takes_ok"]=None; r["takes_via"]="na"
    # cell pass
    parts=[r["lat_ok"],r["cr_ok"],m["mok"]==1]
    if r["takes_ok"] is not None: parts.append(r["takes_ok"])
    r["pass"]=all(parts)
    res[cid]=r
# report
for cid in sorted(res):
    r=res[cid]; p=deck[cid]
    print(f"{cid} pass={int(r['pass'])} lat={int(r['lat_ok'])} cr={int(r['cr_ok'])} takes={r['takes_ok']}/{r['takes_via']} mok={r['mok']} mwalk={r['meas_walk']} plat={p['lattice']} pcr={p['compraw']} tc={r['meas_tc']}/adj{r['tc_adj']} lic={r['meas_lic']}/{r['pred_lits']} dsb={r['meas_dsb']}/{p['dsym_sb']}")
np=sum(1 for v in res.values() if v["pass"])
print(f"\nCELL-PASS {np}/64")
print("mok fails:",[k for k,v in res.items() if v["mok"]!=1])
print("exact fails:",[k for k,v in res.items() if v["exact"]!=1])
json.dump(res,open(os.path.join(D,"score.json"),"w"),sort_keys=True,indent=1)
