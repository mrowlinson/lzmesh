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
ot,_=mb_takes(encbytes=enc(OP,d))
t4,_=mb_takes(encbytes=enc(PC,d))
t0,_=mb_takes(encbytes=enc(PC,d,{"LZMESH_VEB_TC":"0"}))
t6,_=mb_takes(encbytes=enc(PC,d,{"LZMESH_VEB_TC":"6"}))
print(f"ntakes o{len(ot)} tc4:{len(t4)} tc0:{len(t0)} tc6:{len(t6)}")
omap={x[0]:x for x in ot}
def key4(x): return x[:4]
# first-diverge tc4 vs tc0
fd=None
for i in range(min(len(t4),len(t0))):
    if key4(t4[i])!=key4(t0[i]): fd=i; break
print(f"tc4-vs-tc0 firstdiv idx {fd}")
if fd is not None:
    for j in range(max(0,fd-1),min(len(t4),len(t0),fd+4)):
        print(f"  idx{j} tc4={key4(t4[j])} tc0={key4(t0[j])} oracle@tc4Q={key4(omap[t4[j][0]]) if t4[j][0] in omap else '--'} oracle@tc0Q={key4(omap[t0[j][0]]) if t0[j][0] in omap else '--'}")
# full differing-Q census tc4 vs tc0 with oracle verdict
m4={x[0]:x for x in t4}; m0={x[0]:x for x in t0}
Qs=sorted(set(m4)|set(m0)|set(omap))
nd=0; v0=0; v4=0; vn=0
print("Q tc4 tc0 oracle verdict // differing Qs only")
for Q in Qs:
    a=key4(m4[Q]) if Q in m4 else None; b=key4(m0[Q]) if Q in m0 else None
    if a==b: continue
    o=key4(omap[Q]) if Q in omap else None
    v="TC0" if b==o else ("TC4" if a==o else "NEITHER")
    nd+=1; v0+=v=="TC0"; v4+=v=="TC4"; vn+=v=="NEITHER"
    if nd<=40: print(f"  {Q} {a} {b} {o} {v}")
print(f"differingQs={nd} TC0-right={v0} TC4-right={v4} NEITHER={vn}")
