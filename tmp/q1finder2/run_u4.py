import sys, os, json, csv
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
LOG=f"{TMP}/logs/U4-first.log"; CSV=f"{TMP}/U4-first.csv"; CKPT=f"{TMP}/logs/U4-first.checkpoint.jsonl"
open(LOG,"w").write(""); open(CKPT,"w").write("")
def run_per_cell(tag,N,P,dists,L,seed,isl=None):
    buf=build_periodic(N,P,dists,L,seed,island_seed=isl)
    lms=[lmax_at(buf,P,d) for d in dists]
    ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
    open(ipath,"wb").write(buf)
    dd,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        return {"tag":tag,"P":P,"dists":str(dists),"L":L,"seed":seed,"isl":isl,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"WALK-FAIL","detail":msg,"lms":lms}
    for b in blocks:
        if b.get("tag")==1: parse_block(enc,b)
    if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
        return {"tag":tag,"P":P,"dists":str(dists),"L":L,"seed":seed,"isl":isl,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"HUFFMAN","detail":"","lms":lms}
    if len(blocks)==2 and blocks[0].get("tag")==0:
        return {"tag":tag,"P":P,"dists":str(dists),"L":L,"seed":seed,"isl":isl,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"RAW","detail":"single-raw","lms":lms}
    ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
    if not ok:
        return {"tag":tag,"P":P,"dists":str(dists),"L":L,"seed":seed,"isl":isl,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"REPLAY-FAIL","detail":msg2,"lms":lms}
    vc,vd=classify_P(buf,enc,blocks,gtoks,P)
    # Q mod16 for tie-break: Q=P-d
    qmods=[(P-d)%16 for d in dists]
    return {"tag":tag,"P":P,"dists":str(dists),"L":L,"seed":seed,"isl":isl,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":vc,"detail":vd+f" qmod{qmods}","lms":lms}
def logc(r):
    line=f"{r['tag']} P{r['P']} d{r['dists']} L{r['L']} enc{r['enc']} ns{r['ns_min']} {r['verdict']} {r['detail']} lms={r['lms']}"
    print(line,flush=True); open(LOG,"a").write(line+"\n")
rows=[]
cases=[([4,8,12,16,20],20),([8,40],12),([8,32,40],20),([8,16,24,32,40],32),([4,20],12),([4,8,12,16,20],16)]
# repro at P5000 s1-2
for dists,L in cases:
    row=[]
    for s in [1,2]:
        tag=f"U4-P5000-d{dists[0]}-L{L}-s{s}"
        r=run_per_cell(tag,8000,5000,dists,L,s)
        logc(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"{dists}-L{L}","cells":[(c["tag"],c["verdict"],c["detail"]) for c in row]})+"\n")
    rows.extend(row)
# island sweep at P5000 for first case (4,8,12,16,20 L20) isl1-4
row=[]
for isl in range(1,5):
    tag=f"U4-isl{isl}"
    r=run_per_cell(tag,8000,5000,[4,8,12,16,20],20,1,isl=8000000+isl)
    logc(r); row.append(r)
open(CKPT,"a").write(json.dumps({"row":"isl","cells":[(c["tag"],c["verdict"],c["detail"]) for c in row]})+"\n")
rows.extend(row)
# periodic at P1000,3000 with L12 short (dists [4,8,12,16,20] L12) to avoid cover
for P in [1000,3000]:
    row=[]
    for s in [1,2]:
        tag=f"U4-P{P}-short-s{s}"
        r=run_per_cell(tag,8000,P,[4,8,12,16,20],12,s)
        logc(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"P{P}","cells":[(c["tag"],c["verdict"],c["detail"]) for c in row]})+"\n")
    rows.extend(row)
with open(CSV,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["tag","P","dists","L","seed","isl","enc","ns_min","ns_med","verdict","detail","lms"])
    w.writeheader()
    for r in rows:
        r2=dict(r); r2["detail"]=r2.pop("detail")
        w.writerow(r2)
print(f"U4 done {len(rows)}")
