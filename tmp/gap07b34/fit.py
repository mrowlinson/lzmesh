#!/usr/bin/env python3
# fits + constraint audit from B3/B4/FUP csvs. terse.
import csv,os
HERE=os.path.dirname(os.path.abspath(__file__))
def load(n):
    with open(os.path.join(HERE,"waves",n)) as f: return list(csv.DictReader(f))
b3=load("B3.csv"); b4=load("B4.csv"); fup=load("FUP.csv")
I=lambda x: int(x) if x not in ("",None) else None
print("== m(P) TOTAL64K seed0 E05 ==")
pts=[]
for r in b3:
    if r["cid"] in ("B3-048",): continue
    if I(r["TOTAL"])!=65536: continue
    if r["algo"]!="0xe05": continue
    P=I(r["P"]); e=I(r["enc"]); pts.append((P,e))
pts.sort()
for P,e in pts: print(f"P={P:5d} enc={e:5d} ovh={e-P:3d} m={e/65536:.6f}")
# piecewise residuals
import math
def r2(y,yp):
    m=sum(y)/len(y); ss=sum((a-m)**2 for a in y); se=sum((a-b)**2 for a,b in zip(y,yp))
    return 1-se/ss if ss else 1.0
y=[e for _,e in pts]
yp=[P+33 if P>=9 else P+27 for P,_ in [(p,e) for p,e in pts]]
# restrict P<=256 for +33 rule
sub=[(p,e) for p,e in pts if 9<=p<=256]
print("rule enc=P+33 P9..256: max|res|=",max(abs(e-(p+33)) for p,e in sub),"R2=",round(r2([e for _,e in sub],[p+33 for p,_ in sub]),6))
sub8=[(p,e) for p,e in pts if p<=8]
print("P<=8 enc-P:",[(p,e-p) for p,e in sub8])
print("== prefix(L) P64 TOTAL64K ==")
pre=[]
for r in b4[:12]:
    pre.append((I(r["prefix"]),I(r["enc"]),I(r["lit"]),I(r["lnc"])))
for L,e,lit,lnc in pre: print(f"L={L:3d} enc={e} lit={lit} lnc={lnc} enc-L={e-L}")
print("k fit L0..194 (incl F3 192..194):")
ext=pre+[ (L,I(r["enc"]),I(r["lit"]),I(r["lnc"])) for r in fup for L in [I(r["cid"].split("-")[1])] if r["cid"].startswith("F3-") and L<=194]
ext=sorted(set(ext))
for L,e,lit,lnc in ext: print(f"  L={L} enc={e} d={e-97-L}")
print("F3 step:",[(r["cid"],r["enc"],r["lit"],r["lnc"]) for r in fup if r["cid"].startswith("F3-")])
print("== C6 audit (eB1-10<B1) + C7 single-block (eB1<enc) + res-bits ==")
bad=0
for r in b3+b4+fup:
    if r.get("type0")!="comp": continue
    B1=I(r["B1"]); eB1=I(r["eB1"]); e=I(r["enc"]); fl=I(r["flags"])
    c6=(eB1-10)<B1; c7=eB1<e; res=(fl>>12)&15 if fl is not None else None
    if not (c6 and c7 and res==0):
        print("BAD",r["cid"],B1,eB1,e,fl); bad+=1
print("comp cells audited:",sum(1 for r in b3+b4+fup if r.get("type0")=="comp"),"bad:",bad)
print("== F2 shape ==")
for r in fup:
    if r["cid"].startswith("F2-"): print(r["cid"],"enc",r["enc"],"lit",r["lit"],"lnc",r["lnc"])
print("== F1/F4 E00 thresh ==")
for r in fup:
    if r["cid"].startswith("F1-") or r["cid"].startswith("F4-"): print(r["cid"],"TOTAL",r["TOTAL"],"enc",r["enc"],r["type0"],r["modes"])
print("== MOK/WALK/DET census ==")
allr=b3+b4+fup
print("cells:",len(allr),"MOK fails:",[r["cid"] for r in allr if r["MOK"]!="1"],"WALK fails:",[r["cid"] for r in allr if r["WALK"]!="1"],"DET fails:",[r["cid"] for r in allr if r["DET"]!="1"])
