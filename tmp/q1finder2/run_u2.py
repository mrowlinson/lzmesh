import sys, os, json, csv
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
LOG=f"{TMP}/logs/U2-slot.log"; CSV=f"{TMP}/U2-slot.csv"; CKPT=f"{TMP}/logs/U2-slot.checkpoint.jsonl"
open(LOG,"w").write(""); open(CKPT,"w").write("")
def run_N_cell(tag,N,P,dists,L,seed):
    buf=build_Ncollide(N,P,dists,L,seed)
    lms=[lmax_at(buf,P,d) for d in dists]
    ties=ties_scan(buf,P,9,80)
    ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
    open(ipath,"wb").write(buf)
    dd,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        return {"tag":tag,"N":N,"P":P,"dists":str(dists),"L":L,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"WALK-FAIL","detail":msg,"lms":lms,"ties":ties}
    for b in blocks:
        if b.get("tag")==1: parse_block(enc,b)
    if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
        return {"tag":tag,"N":N,"P":P,"dists":str(dists),"L":L,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"HUFFMAN","detail":str([b.get("token_count") for b in blocks if b.get("tag")==1]),"lms":lms,"ties":ties}
    if len(blocks)==2 and blocks[0].get("tag")==0:
        return {"tag":tag,"N":N,"P":P,"dists":str(dists),"L":L,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"RAW","detail":"single-raw","lms":lms,"ties":ties}
    ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
    if not ok:
        return {"tag":tag,"N":N,"P":P,"dists":str(dists),"L":L,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"REPLAY-FAIL","detail":msg2,"lms":lms,"ties":ties}
    vc,vd=classify_P(buf,enc,blocks,gtoks,P)
    tc=sum(b.get("token_count",0) for b in blocks if b.get("tag")==1)
    return {"tag":tag,"N":N,"P":P,"dists":str(dists),"L":L,"seed":seed,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":vc,"detail":vd+f" tc{tc}","lms":lms,"ties":ties}
def logc(r):
    line=f"{r['tag']} P{r['P']} d{r['dists']} L{r['L']} enc{r['enc']} ns{r['ns_min']}/{r['ns_med']} {r['verdict']} {r['detail']} lms={r['lms']}"
    print(line,flush=True); open(LOG,"a").write(line+"\n")
rows=[]
# G2a gap sweep: N=4, base 12+G, step16, L12, P1000 s1 (G=0,1,2,4,8,16,32,88)
for G in [0,1,2,4,8,16,32,88]:
    dists=[12+G+16*i for i in range(4)]
    tag=f"U2a-gap{G}"
    r=run_N_cell(tag,8000,1000,dists,12,1)
    logc(r); rows.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"gap{G}","cell":(r["tag"],r["verdict"],r["detail"])})+"\n")
# G2b N=2..6 L12 base12 (repro) + N=7..10 L9 (RAW-avoidance)
for N in [2,3,4,5,6]:
    dists=[12+16*i for i in range(N)]
    tag=f"U2b-N{N}-L12"
    r=run_N_cell(tag,8000,1000,dists,12,1)
    logc(r); rows.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"N{N}","cell":(r["tag"],r["verdict"],r["detail"])})+"\n")
for N in [7,8,9,10]:
    dists=[12+16*i for i in range(N)]
    tag=f"U2b-N{N}-L9"
    r=run_N_cell(tag,8000,1000,dists,9,1)
    logc(r); rows.append(r)
    open(CKPT,"a").write(json.dumps({"row":f"N{N}-L9","cell":(r["tag"],r["verdict"],r["detail"])})+"\n")
# G2c staggered: N=4 base12 L12 but Q0 shorter (L8) vs others L12 (break chain?)
# implement via custom build: plant Q0 8, others 12, P 12 (first 8 same, last 4 only in Q1.. and P)
# for minimal, use build_Ncollide with L12 then truncate Q0 by tweaking Q0+8..11 to break (guard)
# simpler: build with L12, then tweak buf[Q0+8] to differ from P+8 (force lmax 8 for d0)
for desc, trunc in [("Q0-8",0),("Q1-8",1)]:
    N=4; dists=[12+16*i for i in range(N)]; P=1000; L=12
    buf=build_Ncollide(8000,P,dists,L,1)
    Qs=[P-d for d in dists]
    # truncate Qs[trunc] to 8: ensure buf[Q+8] != buf[P+8]
    Q=Qs[trunc]
    if buf[Q+8]==buf[P+8]:
        buf[Q+8]=(buf[Q+8]+1)%256
    # verify lmax
    lms=[lmax_at(buf,P,d) for d in dists]
    ipath=f"{TMP}/inputs/U2c-{desc}.bin"; opath=f"{TMP}/out/U2c-{desc}.lz"
    open(ipath,"wb").write(buf)
    dd,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        r={"tag":f"U2c-{desc}","N":8000,"P":P,"dists":str(dists),"L":L,"seed":1,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"WALK-FAIL","detail":msg,"lms":lms,"ties":[]}
    else:
        for b in blocks:
            if b.get("tag")==1: parse_block(enc,b)
        if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
            r={"tag":f"U2c-{desc}","N":8000,"P":P,"dists":str(dists),"L":L,"seed":1,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"HUFFMAN","detail":"","lms":lms,"ties":[]}
        elif len(blocks)==2 and blocks[0].get("tag")==0:
            r={"tag":f"U2c-{desc}","N":8000,"P":P,"dists":str(dists),"L":L,"seed":1,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"RAW","detail":"single-raw","lms":lms,"ties":[]}
        else:
            ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
            if not ok:
                r={"tag":f"U2c-{desc}","N":8000,"P":P,"dists":str(dists),"L":L,"seed":1,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":"REPLAY-FAIL","detail":msg2,"lms":lms,"ties":[]}
            else:
                vc,vd=classify_P(buf,enc,blocks,gtoks,P)
                tc=sum(b.get("token_count",0) for b in blocks if b.get("tag")==1)
                r={"tag":f"U2c-{desc}","N":8000,"P":P,"dists":str(dists),"L":L,"seed":1,"enc":dd.get("enc"),"ns_min":dd.get("ns_min"),"ns_med":dd.get("ns_med"),"verdict":vc,"detail":vd+f" tc{tc}","lms":lms,"ties":[]}
    logc(r); rows.append(r)
    open(CKPT,"a").write(json.dumps({"row":desc,"cell":(r["tag"],r["verdict"],r["detail"])})+"\n")
with open(CSV,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["tag","N","P","dists","L","seed","enc","ns_min","ns_med","verdict","detail","lms","ties"])
    w.writeheader(); w.writerows(rows)
print(f"U2 done {len(rows)}")
