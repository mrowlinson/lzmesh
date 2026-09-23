#!/usr/bin/env python3
# B3 wave runner. terse.
import os,sys,time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from harness import gen,cell_run,write_csv,E05
CSVPRED={1:60,2:80,3:110,4:130,5:160,6:190,7:220,8:260,9:320,10:360,11:400,12:440,13:480,14:520,15:560,16:600,17:680,18:740,19:800,20:860,21:920,22:980,23:1040,24:1100,25:1160,26:1220,27:1280,28:1340,29:1400,30:1460,31:1520,32:1580}
rows=[]
def add(cid,P,TOTAL,seed,prefix=0,pred=None,xtra=False):
    inp=gen(P,TOTAL,seed,prefix)
    r,e,i=cell_run(cid,inp,E05,pred,xtra)
    r["P"]=P; r["seed"]=seed; r["prefix"]=prefix
    rows.append(r)
    print(f"{cid} P={P} TOTAL={TOTAL} seed={seed} enc={r['enc']} pred={pred} nB={r['nB']} B1={r['B1']} take={r['take']} MOK={r['MOK']} WALK={r['WALK']} sha={r['sha']} perr={r['perr']}",flush=True)
    return r
t0=time.time()
print("== B3a P-dense 1..32 TOTAL64K seed0 ==")
for P in range(1,33):
    add(f"B3-{P:03d}",P,65536,0,0,CSVPRED[P])
print("== B3b large ==")
for cid,P,pred in [("B3-033",64,2200),("B3-034",256,4500),("B3-035",1024,9000),("B3-036",2048,14000),("B3-037",2958,16000),("B3-038",4096,19000),("B3-039",5000,21000),("B3-040",8192,26000)]:
    add(cid,P,65536,0,0,pred)
print("== B3c TOTALxseed ==")
add("B3-041",8,16384,0,0,120); add("B3-042",8,16384,1,0,120)
add("B3-043",64,131072,0,0,4400); add("B3-044",64,131072,2,0,4400)
print("== B3d 32K/64K + guard ==")
add("B3-045",64,32704,0,0,1100); add("B3-046",64,32768,0,0,1120); add("B3-047",64,32832,0,0,1140)
add("B3-048",64,65600,0,0,2240,xtra=True)
# extra guard on 65536 baseline for 048 comparison
add("B3-048b",64,65536,0,0,2200,xtra=True)
# also re-run B3-033 quickly as dup? no, use 048b.
print(f"B3 done {len(rows)} cells in {time.time()-t0:.1f}s")
# write csv with extra cols
import csv
F2=["cid","P","seed","prefix","algo","TOTAL","enc","pred_enc","nB","B1","eB1","type0","flags","modes","tok","lnc","lit","dist","take","MOK","WALK","DET","sha","perr","dt_ms","xtra","head"]
with open(os.path.join(HERE,"waves","B3.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=F2); w.writeheader()
    for r in rows: w.writerow({k:r.get(k,"") for k in F2})
print("wrote waves/B3.csv")
