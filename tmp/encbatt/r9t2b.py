import json, pickle
from r9pm import PM, port_cmp, w23
FORE="tmp/portrepo/results/encbatt-r8foren/"
ties=json.load(open(FORE+"r9ties.json")); treemiss=json.load(open(FORE+"r9treemiss.json"))
qs=pickle.load(open("tmp/encbatt/r9rungs.pkl","rb"))
def runginfo(f, ns, q):
    ln=PM(f,ns).solve(q,port_cmp)
    if ln is None: return None
    d=sum(f[i]*ln[i] for i in range(ns))
    bm=0
    for g in range(32):
        if any(ln[g*8+j] for j in range(8)): bm|=1<<g
    vals=[]
    for g in range(32):
        if bm>>g & 1: vals += ln[g*8:g*8+8]
    mf=[0]*11
    for v in vals: mf[v]+=1
    nz=sum(1 for x in mf if x)
    # port qm rule
    if nz<=5:
        ml3=PM(mf,11).solve(3,port_cmp); ml4=PM(mf,11).solve(4,port_cmp); ml5=PM(mf,11).solve(5,port_cmp)
        m3=sum(mf[i]*ml3[i] for i in range(11)); m4=sum(mf[i]*ml4[i] for i in range(11)); m5=sum(mf[i]*ml5[i] for i in range(11))
        umaxm=max(ml5); u=len(vals); maxmf=max(mf)
        wm=w23(nz,5); M=min(wm,umaxm)
        if M>=5: qm=5 if m4>=m5+3 else 4
        elif M==4:
            gap=m3-m4 if m3>=m4 else 0
            if (gap>=3 and maxmf*1000<u*843) or (gap==2 and maxmf*1000<u*730): qm=4
            else: qm=3
        else: qm=3
        ml={3:ml3,4:ml4,5:ml5}[qm]
    else:
        ml4=PM(mf,11).solve(4,port_cmp); ml5=PM(mf,11).solve(5,port_cmp)
        m4=sum(mf[i]*ml4[i] for i in range(11)); m5=sum(mf[i]*ml5[i] for i in range(11))
        qm=5 if m4>=m5+3 else 4
        ml=ml5 if qm==5 else ml4
    H=65+sum(ml[v] for v in vals)
    return {"d":d,"H":H,"qm":qm,"nz":nz,"u":len(vals),"mf":mf,"ln":ln}
def analyze(t, oracle_up):
    f=t["freq"]; ns=len(f)
    u10=sum(1 for x in f if x)
    l10=PM(f,ns).solve(10,port_cmp); umax=max(l10)
    L=min(w23(u10,10),umax); L=max(2,min(10,L))
    A=runginfo(f,ns,L-1); B=runginfo(f,ns,L)
    mv=sorted([(f[i],A["ln"][i],B["ln"][i]) for i in range(ns) if A["ln"][i]!=B["ln"][i]])
    return (t["tag"],t["blk"],oracle_up,L,A["d"]-B["d"],A["H"]-B["H"],(A["d"]+A["H"])-(B["d"]+B["H"]),
            A["qm"],B["qm"],A["nz"],B["nz"],mv)
rows=[]
for t in treemiss: rows.append(analyze(t,True))
for t in ties:
    q,L=qs[(t["tag"],t["blk"])]
    rows.append(analyze(t,q==L))
print("tag blk O-UP L dD dH dD+dH qmD qmU nzD nzU movers(f,downL,upL)")
for r in rows:
    flag="UP " if r[2] else "DN "
    print(f"{flag} {r[0]} L={r[3]} dD={r[4]} dH={r[5]} tot={r[6]} qm={r[7]}->{r[8]} nz={r[9]}->{r[10]} mv={r[11]}")
