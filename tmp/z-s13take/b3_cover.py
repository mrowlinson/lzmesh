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
m4={x[0]:x for x in t4}; m0={x[0]:x for x in t0}; mo={x[0]:x for x in ot}
_,tr=enc_tr(d)
skips=[]
for ln in tr.splitlines():
    if not ln.startswith("VEBTC"): continue
    p=ln.split(); kv=dict(kv.split("=") for kv in p[2:])
    skips.append((p[1],int(kv["i"]),int(kv["s"]),int(kv["cur"])))
ski=set(s[1] for s in skips); curset=set(s[3] for s in skips)
# tc4-only takes: S in curset?
t4only=[Q for Q in m4 if Q not in m0 or m4[Q][:4]!=m0[Q][:4] and False]
t4only=[Q for Q in m4 if Q not in m0]
t0only=[Q for Q in m0 if Q not in m4]
print(f"tc4onlyQ={len(t4only)} tc0onlyQ={len(t0only)}")
c4=sum(1 for Q in t4only if (Q-m4[Q][3]) in curset)
c0=sum(1 for Q in t0only if (Q-m0[Q][3]) in ski)
print(f"tc4only S in retained-cur-set: {c4}/{len(t4only)}")
print(f"tc0only S in skipped-i-set: {c0}/{len(t0only)}")
# tc4only S age vs tc0only S age; head class of S
def hd(x): return bytes(d[x:x+3]).hex() if x+3<=len(d) else "?"
from collections import Counter
a4=Counter(); a0=Counter()
for Q in t4only:
    S=Q-m4[Q][3]; a=m4[Q][3]
    a4["d<500" if a<500 else ("d<2k" if a<2000 else "d2k+")]+=1
for Q in t0only:
    S=Q-m0[Q][3]; a=m0[Q][3]
    a0["d<500" if a<500 else ("d<2k" if a<2000 else "d2k+")]+=1
print(f"tc4only dist: {dict(a4)}; tc0only dist: {dict(a0)}")
l4=Counter(m4[Q][2] for Q in t4only); l0=Counter(m0[Q][2] for Q in t0only)
print(f"tc4only mlen: {dict(l4)}; tc0only mlen: {dict(l0)}")
r4=Counter(m4[Q][1] for Q in t4only); r0=Counter(m0[Q][1] for Q in t0only)
print(f"tc4only run: {dict(r4)}; tc0only run: {dict(r0)}")
print("sample tc4only (Q,S,head(S),run,mlen,d):")
for Q in t4only[:10]:
    S=Q-m4[Q][3]; print(f"  Q{Q} S{S} h={hd(S)} run={m4[Q][1]} len={m4[Q][2]} d={m4[Q][3]}")
print("sample tc0only (Q,S,head(S),run,mlen,d):")
for Q in t0only[:10]:
    S=Q-m0[Q][3]; print(f"  Q{Q} S{S} h={hd(S)} run={m0[Q][1]} len={m0[Q][2]} d={m0[Q][3]}")
