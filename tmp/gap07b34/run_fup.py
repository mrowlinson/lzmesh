#!/usr/bin/env python3
# Follow-ups: F1 E00-bisect, F2 P7000-pre-dense, F3 S3.10.b L-boundary, F4 E00-P8-ladder. terse.
import os,sys,time,csv
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from harness import gen,gen_run,cell_run,E05,E00
rows=[]
def add(cid,inp,algo,pred=None,note=""):
    r,e,i=cell_run(cid,inp,algo,pred,False)
    rows.append(r)
    print(f"{cid} TOTAL={len(inp)} algo={algo:#x} enc={r['enc']} pred={pred} nB={r['nB']} B1={r['B1']} type0={r['type0']} modes={r['modes']} tok={r['tok']} lnc={r['lnc']} lit={r['lit']} dist={r['dist']} MOK={r['MOK']} WALK={r['WALK']} sha={r['sha']} {note}",flush=True)
    return r
t0=time.time()
print("== F1 E00 'A'xn bisect 11..21 ==")
for n in range(11,22):
    add(f"F1-{n:02d}",gen_run(n),E00,None,"A-run")
print("== F4 E00 P8 ladder n=64..2048 ==")
for n in [64,128,256,512,1024,2048]:
    add(f"F4-{n:05d}",gen(8,n,1),E00,None,"P8-E00")
print("== F2 P7000 prefix dense 0..20 ==")
for L in range(0,21):
    add(f"F2-{L:02d}",gen(7000,32768,0,L),E05,None,f"pre={L}")
print("== F3 S3.10.b L-boundary P64 TOTAL64K L=192..198 ==")
for L in [192,193,194,195,196,197,198]:
    add(f"F3-{L:03d}",gen(64,65536,0,L),E05,None,f"pre={L}")
print(f"FUP done {len(rows)} cells in {time.time()-t0:.1f}s")
F2=["cid","algo","TOTAL","enc","pred_enc","nB","B1","eB1","type0","flags","modes","tok","lnc","lit","dist","take","MOK","WALK","DET","sha","perr","dt_ms","xtra","head"]
with open(os.path.join(HERE,"waves","FUP.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=F2); w.writeheader()
    for r in rows: w.writerow({k:r.get(k,"") for k in F2})
print("wrote waves/FUP.csv")
