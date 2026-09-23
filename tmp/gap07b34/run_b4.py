#!/usr/bin/env python3
# B4 wave runner. terse.
import os,sys,time,csv
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from harness import gen,gen_run,cell_run,E05,E00
rows=[]
def add(cid,P,TOTAL,seed,prefix=0,pred=None,algo=E05,rawbytes=None):
    inp=rawbytes if rawbytes is not None else gen(P,TOTAL,seed,prefix)
    r,e,i=cell_run(cid,inp,algo,pred,False)
    r["P"]=P; r["seed"]=seed; r["prefix"]=prefix
    rows.append(r)
    print(f"{cid} P={P} TOTAL={len(inp)} seed={seed} pre={prefix} algo={algo:#x} enc={r['enc']} pred={pred} nB={r['nB']} B1={r['B1']} take={r['take']} MOK={r['MOK']} WALK={r['WALK']} sha={r['sha']} perr={r['perr']}",flush=True)
    return r
t0=time.time()
print("== B4a prefix dense P64 TOTAL64K ==")
enc0=2200
for i,L in enumerate([0,8,16,24,32,40,41,42,48,64,128,256]):
    pred={0:2200,8:2208,16:2215,24:2223,32:2230,40:2238,41:2239,42:2240,48:2246,64:2261,128:2322,256:2444}[L]
    add(f"B4-{i+1:03d}",64,65536,0,L,pred)
print("== B4b C(P) seeds TOTAL32K ==")
b4b=[("B4-013",8,1,140),("B4-014",8,2,140),("B4-015",64,1,1150),("B4-016",64,2,1150),("B4-017",512,1,2800),("B4-018",512,3,2800),("B4-019",2048,1,7500),("B4-020",2048,4,7500)]
for cid,P,seed,pred in b4b:
    add(cid,P,32768,seed,0,pred)
print("== B4c onset P0..10 TOTAL16K ==")
onset={0:16390,1:50,2:70,3:95,4:110,5:135,6:155,7:175,8:200,9:260,10:300}
for j,P in enumerate(range(0,11)):
    add(f"B4-{21+j:03d}",P,16384,0,0,onset[P])
print("== B4d boundary-41 ==")
add("B4-032",4,41,0,0,25)
add("B4-033",0,41,0,0,47)
add("B4-034",64,4096,0,41,None)
add("B4-035",41,16384,0,0,900)
add("B4-036",64,10496,0,0,None)
print("== B4e S-mod-10 ==")
for cid,T in [("B4-037",64000),("B4-038",64001),("B4-039",64002),("B4-040",8006),("B4-041",8007),("B4-042",8009)]:
    add(cid,64,T,0,0,None)
print("== B4f take-rate (dedup meas, new TOTALs to isolate) ==")
add("B4-043",8,65536,0,0,260); add("B4-044",64,65536,0,0,2200); add("B4-045",1024,65536,0,0,9000); add("B4-046",0,16384,0,0,16390)
print("== B4g E00 thresh ==")
add("B4-047",1,10,0,0,16,algo=E00,rawbytes=gen_run(10))
add("B4-048",1,22,0,0,22,algo=E00,rawbytes=gen_run(22))
add("B4-049",1,64,0,0,24,algo=E00,rawbytes=gen_run(64))
add("B4-050",8,64,1,0,60,algo=E00)
add("B4-051",0,64,0,0,70,algo=E00)
add("B4-052a",64,1024,0,0,650,algo=E00); add("B4-052b",64,1024,0,0,250,algo=E05)
print("== B4h P7000 pre17 TOTAL32K ==")
add("B4-053",7000,32768,0,0,10500); add("B4-054",7000,32768,0,8,10508); add("B4-055",7000,32768,0,17,10517)
print("== B4i P+prefix ln7 TOTAL16K ==")
add("B4-056",7,16384,0,7,200); add("B4-057",14,16384,0,7,320); add("B4-058",28,16384,0,7,560)
print(f"B4 done {len(rows)} cells in {time.time()-t0:.1f}s")
F2=["cid","P","seed","prefix","algo","TOTAL","enc","pred_enc","nB","B1","eB1","type0","flags","modes","tok","lnc","lit","dist","take","MOK","WALK","DET","sha","perr","dt_ms","xtra","head"]
with open(os.path.join(HERE,"waves","B4.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=F2); w.writeheader()
    for r in rows: w.writerow({k:r.get(k,"") for k in F2})
print("wrote waves/B4.csv")
