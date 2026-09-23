import json, subprocess, glob, os
FORE="tmp/portrepo/results/encbatt-r8foren/"
ties=json.load(open(FORE+"r9ties.json")); tre=json.load(open(FORE+"r9treemiss.json"))
tags=sorted(set(t["tag"] for t in ties))
vecs={}
for b in glob.glob("tmp/portrepo/results/encbatt-r8b/shard*/vectors/*-0xe00.bin"):
    base=os.path.basename(b)[:-len("-0xe00.bin")]
    vecs[base]=b
print(f"tie tags: {len(tags)}, with vectors: {sum(1 for t in tags if t in vecs)}")
fixed=[]; still=[]
for t in tags:
    v=vecs.get(t)
    if v is None:
        print(f"  NOVEC {t}"); continue
    data=open(v,"rb").read()
    p=subprocess.run(["./port_cli","enc","e00"],input=data,capture_output=True,cwd="tmp/portrepo")
    o=subprocess.run(["./oracle_probe","enc","e00"],input=data,capture_output=True,cwd="tmp/portrepo")
    if p.stdout==o.stdout: fixed.append(t)
    else: still.append((t,len(o.stdout),len(p.stdout)))
print(f"TIE-CELL repro: FIXED {len(fixed)}/{len(tags)}")
for t in fixed: print(f"  FIX {t}")
for t,ol,pl in still: print(f"  STILL {t} o={ol} p={pl}")
# treemiss + qm cells expectation: still diff
print("=== treemiss/qm expectation check ===")
qm=["s19-n129-textlike","s48-n255-textlike","s71-n256-textlike"]
for t in sorted(set(x["tag"] for x in tre))|set(qm):
    v=vecs.get(t)
    if v is None: print(f"  NOVEC {t}"); continue
    data=open(v,"rb").read()
    p=subprocess.run(["./port_cli","enc","e00"],input=data,capture_output=True,cwd="tmp/portrepo")
    o=subprocess.run(["./oracle_probe","enc","e00"],input=data,capture_output=True,cwd="tmp/portrepo")
    print(f"  {'FIX?!' if p.stdout==o.stdout else 'still'} {t} o={len(o.stdout)} p={len(p.stdout)}")
