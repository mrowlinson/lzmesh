import subprocess, os, sys
from collections import Counter
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R+"/tmp/z-s13take")
sys.path.insert(0, R+"/tmp/hint-um1")
from u_mb import mb_takes
PC=R+"/tmp/wt-z-s13take/port/port_cli"; OP=R+"/tmp/portrepo/oracle_probe"
V=R+"/tmp/verify-y/m9-full/vectors/s13-n65535-alphabet-0xe09.bin"
d=open(V,"rb").read()
def enc(cli,dd,env={}):
    e=dict(os.environ); e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None); e.update(env)
    p=subprocess.run([cli,"enc","e09"],input=dd,capture_output=True,timeout=300,env=e)
    assert p.returncode==0,p.stderr[:200]
    return p.stdout
def enc_tr(dd,env={}):
    e=dict(os.environ); e.pop("LZMESH_F2_KEYED",None); e.pop("LZMESH_F3_STOREG",None); e.update(env)
    e["LZMESH_VEB_TCTRACE"]="1"
    p=subprocess.run([PC,"enc","e09"],input=dd,capture_output=True,timeout=300,env=e)
    assert p.returncode==0
    return p.stdout,p.stderr.decode()
ot,_=mb_takes(encbytes=enc(OP,d))
t4,_=mb_takes(encbytes=enc(PC,d))
t0,_=mb_takes(encbytes=enc(PC,d,{"LZMESH_VEB_TC":"0"}))
def Smap(t):
    m=Counter()
    for x in t: m[x[0]-x[3]]+=1
    return m
S4,S0,SO=Smap(t4),Smap(t0),Smap(ot)
_,tr=enc_tr(d)
skips=[]
for ln in tr.splitlines():
    if not ln.startswith("VEBTC"): continue
    p=ln.split(); kv=dict(kv.split("=") for kv in p[2:])
    skips.append((p[1],int(kv["i"]),int(kv["s"]),int(kv["cur"])))
print(f"skips={len(skips)} uniq-i={len(set(s[1] for s in skips))}")
def zh(i): return bytes(d[i:i+3]).hex() if i+3<=len(d) else "??????"
def zp(i):
    h=bytes(d[i:i+3]); return tuple(k for k in range(3) if h[k]==0)
A=[s for s in skips if S0.get(s[1],0)>0 or SO.get(s[1],0)>0]
B=[s for s in skips if S4.get(s[3],0)>0 and S0.get(s[3],0)==0 and SO.get(s[3],0)==0]
inB=set(map(tuple,B))
Aonly=[s for s in A if tuple(s) not in inB]; both=[s for s in A if tuple(s) in inB]
inn=[s for s in skips if s not in set(map(tuple,A)) and tuple(s) not in inB]
print(f"modeA(missing-S)={len(A)} modeB(stale-cur)={len(B)} both={len(both)} innocent={len(inn)}")
def feat(rows,name):
    z=Counter(); age=Counter(); leg=Counter()
    for leg_,i,s,cur in rows:
        z[zp(i)]+=1; leg[leg_]+=1
        a=i-cur
        age["neg" if a<0 else ("0-99" if a<100 else ("100-999" if a<1000 else "1k+"))]+=1
    print(f"{name}: zero-pos={dict(z)} age={dict(age)} leg={dict(leg)}")
feat(Aonly,"Aonly"); feat(B,"Bmode"); feat(inn,"innocent")
print("B-mode first 12 (leg,i,s,cur,head,age,S4reads):")
for leg_,i,s,cur in B[:12]:
    print(f"  {leg_} i={i} s={s} cur={cur} head={zh(i)} age={i-cur} S4n={S4[cur]}")
print("Aonly first 6:")
for leg_,i,s,cur in Aonly[:6]:
    print(f"  {leg_} i={i} s={s} cur={cur} head={zh(i)} age={i-cur} S0n={S0.get(i,0)} SOn={SO.get(i,0)}")
