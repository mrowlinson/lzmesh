import json, subprocess
from r9pm import PM, port_cmp, w23
FORE="tmp/portrepo/results/encbatt-r8foren/"
ties=json.load(open(FORE+"r9ties.json"))
# port qm prediction on NEW (oracle) sym tables for s08/s22
for tag in ["s08-n128-textlike","s22-n100-textlike"]:
    t=[x for x in ties if x["tag"]==tag][0]
    ol=t["olens"]
    bm=0
    for g in range(32):
        if any(ol[g*8+j] for j in range(8)): bm|=1<<g
    vals=[]
    for g in range(32):
        if bm>>g & 1: vals += ol[g*8:g*8+8]
    mf=[0]*11
    for v in vals: mf[v]+=1
    nz=sum(1 for x in mf if x)
    ml4=PM(mf,11).solve(4,port_cmp); ml5=PM(mf,11).solve(5,port_cmp)
    m4=sum(mf[i]*ml4[i] for i in range(11)); m5=sum(mf[i]*ml5[i] for i in range(11))
    print(f"{tag}: mfreq={mf} nz={nz} m4={m4} m5={m5} gap={m4-m5}")
    print(f"  omlens={t['omlens']} pmlens={t['pmlens']}")
    print(f"  pred ml4={ml4} ml5={ml5}")
# treemiss/qm expectation
import glob, os
tre=json.load(open(FORE+"r9treemiss.json"))
vecs={}
for b in glob.glob("tmp/portrepo/results/encbatt-r8b/shard*/vectors/*-0xe00.bin"):
    vecs[os.path.basename(b)[:-len("-0xe00.bin")]]=b
qm=["s19-n129-textlike","s48-n255-textlike","s71-n256-textlike"]
for t in sorted(set(x["tag"] for x in tre).union(qm)):
    v=vecs.get(t)
    if v is None: print(f"  NOVEC {t}"); continue
    data=open(v,"rb").read()
    p=subprocess.run(["./port_cli","enc","e00"],input=data,capture_output=True,cwd="tmp/portrepo")
    o=subprocess.run(["./oracle_probe","enc","e00"],input=data,capture_output=True,cwd="tmp/portrepo")
    print(f"  {'FIX?!' if p.stdout==o.stdout else 'still'} {t} o={len(o.stdout)} p={len(p.stdout)}")
