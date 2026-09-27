import subprocess, os, sys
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
# full-stream tc0 vs oracle div
n=fd=None
for i in range(min(len(ot),len(t0))):
    if ot[i][:4]!=t0[i][:4]:
        n=(n or 0)+1
        if fd is None: fd=(i,ot[i][:4],t0[i][:4])
print(f"tc0-vs-oracle: ntakes o{len(ot)} t0:{len(t0)} ndiv={n} firstdiv={fd}")
# skip log
_,tr=enc_tr(d)
skips=[]
for ln in tr.splitlines():
    if not ln.startswith("VEBTC"): continue
    p=ln.split(); leg=p[1]; kv=dict(kv.split("=") for kv in p[2:])
    skips.append((leg,int(kv["i"]),int(kv["s"]),int(kv["cur"])))
print(f"tc4 skips total={len(skips)}")
from collections import Counter
print(Counter(s[0] for s in skips))
# S-sets read back by tc0/oracle: S = Q - dist
S0=Counter(); O0=Counter()
for x in t0: S0[x[0]-x[3]]+=1
for x in ot: O0[x[0]-x[3]]+=1
vic=[s for s in skips if S0.get(s[1],0)>0]; ov=[s for s in skips if O0.get(s[1],0)>0]
print(f"victims(tc0-reads-skipped-i): {len(vic)}/{len(skips)}; oracle-reads-skipped-i: {len(ov)}/{len(skips)}")
print("first 15 victims (leg,i,s,cur) + zero-head bytes + tc0read# oread#:")
for s in vic[:15]:
    leg,i,ss,cur=s
    zh=bytes(d[i:i+3]).hex() if i+3<=len(d) else "?"
    print(f"  {leg} i={i} s={ss} cur={cur} head={zh} tc0n={S0[i]} on={O0.get(i,0)}")
inn=[s for s in skips if S0.get(s[1],0)==0 and O0.get(s[1],0)==0]
print(f"innocent(neither-reads): {len(inn)}/{len(skips)}; first 8:")
for s in inn[:8]:
    leg,i,ss,cur=s
    zh=bytes(d[i:i+3]).hex() if i+3<=len(d) else "?"
    print(f"  {leg} i={i} s={ss} cur={cur} head={zh}")
