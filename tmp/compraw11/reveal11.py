#!/usr/bin/env python3
# reveal11.py — S80 reveals for RAW P + dense B2 step5. Own, black-box only.
import sys, os
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw11")
from run11 import cell
import csv
BASE="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw11"
rows=[]
# S80 reveals for RAW P (TOTAL8192)
for P in [2990,3000,3050,3500,3950,3970,3980,4000,4030,4050]:
    r,_,_ = cell(f"r_P{P}_S80", 8192, P, 80, "e05", 400, False)
    rows.append(r)
# T4096/16384 P3500 S80
for T in [4096,16384]:
    r,_,_ = cell(f"r_T{T}_P3500_S80", T, 3500, 80, "e05", 400, False)
    rows.append(r)
# dense B2 step5 2950..3050
for P in range(2950,3051,5):
    # skip already-done multiples of 10? redo anyway with new name
    if P%10==0:
        continue
    r,_,_ = cell(f"d_P{P}", 8192, P, 40, "e05", 400, False)
    rows.append(r)
# merge csv
csvp=os.path.join(BASE,"MEASURED11.csv")
existing={}
with open(csvp) as f:
    for r in csv.DictReader(f):
        existing[r["name"]]=r
for r in rows:
    existing[r["name"]]=r
with open(csvp,"w",newline="") as f:
    import csv as _csv
    w=_csv.DictWriter(f, fieldnames=["name","total","P","S","algo","enc_len","sha","C","walk","det","pre_len","pre_det"])
    w.writeheader()
    for k in sorted(existing):
        w.writerow(existing[k])
print(f"merged n={len(existing)}")
