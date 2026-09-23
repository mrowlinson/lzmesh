import sys, os, json, csv
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
LOG=f"{TMP}/logs/U1U6-hash.log"
CSV=f"{TMP}/U1U6-hash.csv"
CKPT=f"{TMP}/logs/U1U6-hash.checkpoint.jsonl"
os.makedirs(f"{TMP}/logs", exist_ok=True)
open(LOG,"w").write(""); open(CKPT,"w").write("")
def run_single_cell(tag,N,P,d,K,seed):
    buf=build_single(N,P,d,K,seed)
    lk=lmax_at(buf,P,d)
    ties=ties_scan(buf,P,9,80)
    # also accidental >=K?
    acc=[(dd,ll) for dd,ll in ties_scan(buf,P,K,80) if dd!=d] if K>=2 else []
    ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
    open(ipath,"wb").write(buf)
    dd,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        return {"tag":tag,"N":N,"P":P,"d":d,"K":K,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"WALK-FAIL","detail":msg,"lmax":lk,"ties":ties,"acc":acc}
    for b in blocks:
        if b.get("tag")==1: parse_block(enc,b)
    if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
        return {"tag":tag,"N":N,"P":P,"d":d,"K":K,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"HUFFMAN","detail":"","lmax":lk,"ties":ties,"acc":acc}
    if len(blocks)==2 and blocks[0].get("tag")==0:
        return {"tag":tag,"N":N,"P":P,"d":d,"K":K,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"RAW","detail":"single-raw","lmax":lk,"ties":ties,"acc":acc}
    ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
    if not ok:
        return {"tag":tag,"N":N,"P":P,"d":d,"K":K,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"REPLAY-FAIL","detail":msg2,"lmax":lk,"ties":ties,"acc":acc}
    vc,vd=classify_P(buf,enc,blocks,gtoks,P)
    tc=sum(b.get("token_count",0) for b in blocks if b.get("tag")==1)
    return {"tag":tag,"N":N,"P":P,"d":d,"K":K,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":vc,"detail":vd+f" tc{tc}","lmax":lk,"ties":ties,"acc":acc}
def logc(r):
    line=f"{r['tag']} P{r['P']} d{r['d']} K{r['K']} s{r['seed']} enc{r['enc']} ns{r['ns_min']}/{r['ns_med']} {r['verdict']} {r['detail']} lmax={r['lmax']} acc={r['acc'][:3]}"
    print(line,flush=True); open(LOG,"a").write(line+"\n")
rows=[]
# G1a d12 K2-12 P1000 s1-2
for K in range(2,13):
    row=[]
    for s in [1,2]:
        tag=f"U1a-d12-K{K}-s{s}"
        r=run_single_cell(tag,8000,1000,12,K,s)
        logc(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"K{K}","cells":[(c["tag"],c["verdict"],c["detail"],c["enc"]) for c in row]})+"\n")
    rows.extend(row)
# G1b Pdep d8 K2,3,4,5,6,8 x P200,400,600,800,1000,1500 s1
for P in [200,400,600,800,1000,1500]:
    row=[]
    for K in [2,3,4,5,6,8]:
        tag=f"U1b-P{P}-K{K}"
        r=run_single_cell(tag,8000,P,8,K,1)
        logc(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"P{P}","cells":[(c["tag"],c["verdict"],c["detail"]) for c in row]})+"\n")
    rows.extend(row)
# G6 d1024/d512 at P3000
for d in [512,1024]:
    row=[]
    for K in [6,8,10,12]:
        for s in [1,2]:
            tag=f"U6-d{d}-K{K}-s{s}"
            r=run_single_cell(tag,8000,3000,d,K,s)
            logc(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"d{d}","cells":[(c["tag"],c["verdict"],c["detail"]) for c in row]})+"\n")
    rows.extend(row)
with open(CSV,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["tag","N","P","d","K","seed","enc","ns_min","ns_med","verdict","detail","lmax","ties","acc"])
    w.writeheader(); w.writerows(rows)
print(f"U1U6 done {len(rows)}")
