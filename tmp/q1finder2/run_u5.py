import sys, os, json, csv
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
LOG=f"{TMP}/logs/U5-lazy.log"; CSV=f"{TMP}/U5-lazy.csv"; CKPT=f"{TMP}/logs/U5-lazy.checkpoint.jsonl"
open(LOG,"w").write(""); open(CKPT,"w").write("")
def run_prefix_cell(tag,N,P,d1,d2,L,seed,ptype):
    buf=build_contest(N,P,d1,d2,L,seed,prefix_type=ptype)
    l1=lmax_at(buf,P,d1); l2=lmax_at(buf,P,d2)
    ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
    open(ipath,"wb").write(buf)
    dd,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        return {"tag":tag,"N":N,"P":P,"ptype":ptype,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"WALK-FAIL","detail":msg,"l1":l1,"l2":l2,"nblocks":0}
    for b in blocks:
        if b.get("tag")==1: parse_block(enc,b)
    nblocks=len([b for b in blocks if b.get("tag") in (0,1)])
    if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
        return {"tag":tag,"N":N,"P":P,"ptype":ptype,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"HUFFMAN","detail":"","l1":l1,"l2":l2,"nblocks":nblocks}
    if len(blocks)==2 and blocks[0].get("tag")==0:
        return {"tag":tag,"N":N,"P":P,"ptype":ptype,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"RAW","detail":"single-raw","l1":l1,"l2":l2,"nblocks":nblocks}
    ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
    if not ok:
        return {"tag":tag,"N":N,"P":P,"ptype":ptype,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"REPLAY-FAIL","detail":msg2,"l1":l1,"l2":l2,"nblocks":nblocks}
    vc,vd=classify_P(buf,enc,blocks,gtoks,P)
    tc=sum(b.get("token_count",0) for b in blocks if b.get("tag")==1)
    # block containing P? find blk with g_start<=P<g_end
    blk_info=""
    for b in blocks:
        if b.get("g_start") is not None and b["g_start"]<=P<b["g_end"]:
            blk_info=f"blk@{b['pos']} tag{b['tag']} g[{b['g_start']},{b['g_end']}) off{P-b['g_start']}"
    return {"tag":tag,"N":N,"P":P,"ptype":ptype,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":vc,"detail":vd+f" tc{tc} {blk_info}","l1":l1,"l2":l2,"nblocks":nblocks}
def logc(r):
    line=f"{r['tag']} P{r['P']} {r['ptype']} s{r['seed']} enc{r['enc']} ns{r['ns_min']}/{r['ns_med']} {r['verdict']} {r['detail']} nb={r['nblocks']}"
    print(line,flush=True); open(LOG,"a").write(line+"\n")
rows=[]
for P in [1000,1188]:
    row=[]
    for ptype in ["rand","zeros","period4"]:
        for s in [1,2]:
            tag=f"U5-P{P}-{ptype}-s{s}"
            r=run_prefix_cell(tag,8000,P,12,40,12,s,ptype)
            logc(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"P{P}","cells":[(c["tag"],c["verdict"],c["detail"]) for c in row]})+"\n")
    rows.extend(row)
# multi-block probe N100K P50K
for P in [50000,50188]:
    r=run_prefix_cell(f"U5-multi-P{P}",100000,P,12,40,12,1,"rand")
    logc(r); rows.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"multi{P}","cell":(r["tag"],r["verdict"],r["detail"])})+"\n")
with open(CSV,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["tag","N","P","ptype","seed","enc","ns_min","ns_med","verdict","detail","l1","l2","nblocks"])
    w.writeheader()
    for r in rows:
        r2=dict(r); r2["detail"]=r2.pop("detail")
        w.writerow(r2)
print(f"U5 done {len(rows)}")
