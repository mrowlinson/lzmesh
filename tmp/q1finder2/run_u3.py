import sys, os, json, csv
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
LOG=f"{TMP}/logs/U3-skip.log"
CSV=f"{TMP}/U3-skip.csv"
CKPT=f"{TMP}/logs/U3-skip.checkpoint.jsonl"
os.makedirs(f"{TMP}/logs", exist_ok=True)
def run_contest_cell(tag,N,P,d1,d2,L,seed,isl=None):
    buf=build_contest(N,P,d1,d2,L,seed,island_seed=isl)
    l1=lmax_at(buf,P,d1); l2=lmax_at(buf,P,d2)
    ties=ties_scan(buf,P,9,80)
    ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
    open(ipath,"wb").write(buf)
    d,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        return {"tag":tag,"N":N,"P":P,"seed":seed,"isl":isl,"enc":d.get("enc"),"ns_min":d.get("ns_min"),"ns_med":d.get("ns_med"),"verdict":"WALK-FAIL","detail":msg,"l1":l1,"l2":l2,"ties":ties}
    for b in blocks:
        if b.get("tag")==1: parse_block(enc,b)
    if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
        return {"tag":tag,"N":N,"P":P,"seed":seed,"isl":isl,"enc":d.get("enc"),"ns_min":d.get("ns_min"),"ns_med":d.get("ns_med"),"verdict":"HUFFMAN","detail":str([b.get("flags") for b in blocks if b.get("tag")==1]),"l1":l1,"l2":l2,"ties":ties}
    # raw single?
    if len(blocks)==2 and blocks[0].get("tag")==0:
        return {"tag":tag,"N":N,"P":P,"seed":seed,"isl":isl,"enc":d.get("enc"),"ns_min":d.get("ns_min"),"ns_med":d.get("ns_med"),"verdict":"RAW","detail":"single-raw","l1":l1,"l2":l2,"ties":ties}
    ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
    if not ok:
        # check if P inside raw block (multi-block with raw covering P)? walk has raw spans? replay failed before assigning g_start for later blocks? if first block raw, g_start assigned. For our single-block COMP, replay fail means parse fail.
        # try to see if raw block covers P via walk sums (without replay)? compute raw spans from walk decoded_sizes (assume sequential).
        return {"tag":tag,"N":N,"P":P,"seed":seed,"isl":isl,"enc":d.get("enc"),"ns_min":d.get("ns_min"),"ns_med":d.get("ns_med"),"verdict":"REPLAY-FAIL","detail":msg2,"l1":l1,"l2":l2,"ties":ties}
    vc,vd=classify_P(buf,enc,blocks,gtoks,P)
    tc=sum(b.get("token_count",0) for b in blocks if b.get("tag")==1)
    return {"tag":tag,"N":N,"P":P,"seed":seed,"isl":isl,"enc":d.get("enc"),"ns_min":d.get("ns_min"),"ns_med":d.get("ns_med"),"verdict":vc,"detail":vd+f" tc{tc}","l1":l1,"l2":l2,"ties":ties}
def log_cell(r):
    line=f"{r['tag']} N{r['N']} P{r['P']} s{r['seed']} isl{r['isl']} enc{r['enc']} ns{r['ns_min']}/{r['ns_med']} {r['verdict']} {r['detail']} l1={r['l1']} l2={r['l2']} ties={r['ties']}"
    print(line, flush=True)
    open(LOG,"a").write(line+"\n")
    return line
# clear logs
open(LOG,"w").write(""); open(CKPT,"w").write("")
rows=[]
# G3a P992-1056 step4 s1-2
for P in range(992,1057,4):
    row=[]
    for s in [1,2]:
        tag=f"U3a-N8000-P{P}-s{s}"
        r=run_contest_cell(tag,8000,P,12,40,12,s)
        log_cell(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"P{P}","cells":[(c["tag"],c["verdict"],c["detail"],c["enc"],c["ns_min"]) for c in row]})+"\n")
    rows.extend(row)
# G3b P1272-1296 step4 s1-2
for P in range(1272,1297,4):
    row=[]
    for s in [1,2]:
        tag=f"U3b-N8000-P{P}-s{s}"
        r=run_contest_cell(tag,8000,P,12,40,12,s)
        log_cell(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"P{P}","cells":[(c["tag"],c["verdict"],c["detail"],c["enc"],c["ns_min"]) for c in row]})+"\n")
    rows.extend(row)
# G3c island sweep P1000/1188 isl1-8 filler s1
for P in [1000,1188]:
    row=[]
    for isl in range(1,9):
        tag=f"U3c-P{P}-isl{isl}"
        r=run_contest_cell(tag,8000,P,12,40,12,1,isl=9000000+isl)
        log_cell(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"P{P}-isl","cells":[(c["tag"],c["verdict"],c["detail"]) for c in row]})+"\n")
    rows.extend(row)
# G3d N variation
for N in [4000,8000,16000]:
    row=[]
    for P in [1039,1040]:
        for s in [1,2]:
            if P>=N: continue
            tag=f"U3d-N{N}-P{P}-s{s}"
            r=run_contest_cell(tag,N,P,12,40,12,s)
            log_cell(r); row.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"N{N}","cells":[(c["tag"],c["verdict"],c["detail"]) for c in row]})+"\n")
    rows.extend(row)
# CSV
with open(CSV,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["tag","N","P","seed","isl","enc","ns_min","ns_med","verdict","detail","l1","l2","ties"])
    w.writeheader(); w.writerows(rows)
print(f"U3 done {len(rows)} cells")
