#!/usr/bin/env python3
# reveal14.py — footer parse all 19 + score vs PREDICT14.csv. Black-box derived footer (tail32).
import struct, csv, os
HERE=os.path.dirname(os.path.abspath(__file__))
pred={}
with open(os.path.join(HERE,"PREDICT14.csv")) as f:
    for r in csv.DictReader(f):
        pred[(int(r["P"]),int(r["S"]))]=r
print("P S len vb tok ln lit pre Cmeas Cchk Cexact vt_hit off_meas off_pred hitmiss")
n_exact=0; n_vt=0; n_hit=0; n_c=0
rows=[]
for (P,S),pr in sorted(pred.items()):
    p=f"work/out_{P}_{S}.lz"
    d=open(os.path.join(HERE,p),'rb').read()
    n=len(d)
    tag0=d[0]
    vb="COMP" if tag0==0x01 else "RAW"
    # footer tail32
    tail=d[n-33:n-1]
    tok=struct.unpack_from('<H',tail,24)[0]
    ln=struct.unpack_from('<H',tail,26)[0]
    lit=struct.unpack_from('<H',tail,28)[0]
    fl=struct.unpack_from('<H',tail,30)[0]
    base=8192-S
    pre=lit-base
    Cmeas=n+S if vb=="COMP" else None
    Cchk=8214+pre+ln if vb=="COMP" else None
    cexact=(Cmeas==Cchk)
    # predictions
    Ct=int(pr["Ct"]); vt=pr["vt"]; pp=int(pr["pp"]); offp=int(pr["off_pred"]); hmp=pr["hitmiss_pred"]
    lenp=int(pr["len_pred"])
    vt_hit=(vb==vt)
    len_hit=(n==lenp)
    c_hit=(Cmeas==Ct)
    off_meas=pre-pp
    off_hit=(off_meas==offp)
    # phase-0 hit/miss: vp0 vs vb
    vp0=pr["vp0"]
    hm_meas="HIT" if vp0==vb else "MISS"
    hm_hit=(hm_meas==hmp)
    n_exact+=cexact; n_vt+=vt_hit; n_c+=c_hit
    print(f"{P} {S} len{n}/{lenp}{'=' if len_hit else 'X'} {vb}/{vt} tok{tok} ln{ln} lit{lit} pre{pre}/{pr['pre_pred']} C{Cmeas}/{Ct}{'=' if c_hit else 'X'} chk{Cchk}{'=' if cexact else 'X'} off{off_meas}/{offp}{'=' if off_hit else 'X'} {hm_meas}/{hmp}{'=' if hm_hit else 'X'}")
    rows.append((P,S,n,vb,tok,ln,lit,pre,Cmeas,Cchk,int(cexact),off_meas,hm_meas))
print(f"SCORE vt {n_vt}/19 len {sum(1 for r in rows if r[2]==int(pred[(r[0],r[1])]['len_pred']))}/19 Cpred {n_c}/19 Cexact {n_exact}/19")
# write MEASURED14_full.csv
with open(os.path.join(HERE,"MEASURED14_full.csv"),"w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["P","S","len","vb","tok","ln","lit","pre","Cmeas","Cchk","Cexact","off_meas","hm_meas"])
    w.writerows(rows)
