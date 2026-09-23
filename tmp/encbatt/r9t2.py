import json, pickle
from r9pm import PM, port_cmp, w23
FORE="tmp/portrepo/results/encbatt-r8foren/"
ties=json.load(open(FORE+"r9ties.json")); treemiss=json.load(open(FORE+"r9treemiss.json"))
qs=pickle.load(open("tmp/encbatt/r9rungs.pkl","rb"))
def feats(t):
    f=t["freq"]; ns=len(f); n=t["bs"]
    u10=sum(1 for x in f if x); n2=sum(1 for x in f if x in (1,2)); n1=sum(1 for x in f if x==1)
    l10=PM(f,ns).solve(10,port_cmp); umax=max(l10)
    w=w23(u10,10); L=min(w,umax); L=max(2,min(10,L))
    out={"tag":t["tag"],"n":n,"u10":u10,"n1":n1,"n2":n2,"umax":umax,"w":w,"L":L}
    for q in (L-1,L):
        ln=PM(f,ns).solve(q,port_cmp)
        if ln is None: out[q]=None; continue
        d=sum(f[i]*ln[i] for i in range(ns))
        # u via bitmap/gather
        bm=0
        for g in range(32):
            if any(ln[g*8+j] for j in range(8)): bm|=1<<g
        u=bin(bm).count("1")*8
        vals=[]
        for g in range(32):
            if bm>>g & 1: vals += ln[g*8:g*8+8]
        from collections import Counter
        mf=[0]*11
        for v in vals: mf[v]+=1
        nz=sum(1 for x in mf if x)
        # qm + meta costs (port rule)
        ml4=PM(mf,11).solve(4,port_cmp); ml5=PM(mf,11).solve(5,port_cmp)
        m4=sum(mf[i]*ml4[i] for i in range(11)); m5=sum(mf[i]*ml5[i] for i in range(11))
        out[q]={"d":d,"u":u,"nz":nz,"m4":m4,"m5":m5,"gap":m4-m5,"maxl":max(ln)}
    return out
print("=== treemiss-18 (oracle UP, port DOWN) ===")
rows=[]
for t in treemiss:
    r=feats(t); rows.append(r)
    a,b=r[r["L"]-1],r[r["L"]]
    print(f"{r['tag']} n={r['n']} u10={r['u10']} n1={r['n1']} n2={r['n2']} umax={r['umax']} w={r['w']} L={r['L']} dD={a['d']-b['d']} u:{a['u']}->{b['u']} nz:{a['nz']}->{b['nz']} gap:{a['gap']}->{b['gap']} maxl:{a['maxl']}->{b['maxl']}")
print("=== tie-37 rung agree split ===")
ups=0; dns=0
for t in ties:
    q,L=qs[(t["tag"],t["blk"])]
    if q==L: ups+=1
    else: dns+=1
print(f"  UP-agree: {ups}, DOWN-agree: {dns}")
# DOWN-agree tie samples features (negatives for refit)
print("=== DOWN-agree tie samples (rule must still fire DOWN) ===")
for t in ties:
    q,L=qs[(t["tag"],t["blk"])]
    if q==L-1:
        r=feats(t); a,b=r[r["L"]-1],r[r["L"]]
        print(f"{r['tag']} n={r['n']} u10={r['u10']} n1={r['n1']} n2={r['n2']} umax={r['umax']} w={r['w']} L={r['L']} dD={a['d']-b['d']} u:{a['u']}->{b['u']} maxl:{a['maxl']}->{b['maxl']}")
