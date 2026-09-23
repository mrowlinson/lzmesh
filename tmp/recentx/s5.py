#!/usr/bin/env python3
"""sweep many inputs, count rep indices emitted by Apple encoder in RAW/REPEAT tok mode."""
import subprocess, os, random
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/recentx"
P=D+"/probe"
def enc_tokens(data):
    p=D+"/in_sweep.bin"; open(p,'wb').write(data)
    r=subprocess.run([P,p,"0xe05"],capture_output=True,text=True)
    out=r.stdout
    toks=[]
    for l in out.splitlines():
        l=l.strip()
        if l.startswith("tok["):
            # parse rep or new
            toks.append(l)
    return out, toks

from collections import Counter
c=Counter()
rep3_cases=[]
# sweep: random combos of periods
import itertools
alphabets = [(2,["AB","XY","MN"]), (3,["CDE","UVW","RST"]), (4,["FGHI","PQRS"]), (5,["JKLMN"]), (6,["OPQRST"])]
random.seed(0)
for trial in range(200):
    # random sequence of 3-6 segments
    nseg=random.randint(3,6)
    data=b''
    for _ in range(nseg):
        per,opts=random.choice(alphabets)
        base=random.choice(opts).encode()
        rep=random.randint(6,12)
        data+=base*rep
    # sometimes append run
    if random.random()<0.3:
        data+=b'Z'*random.randint(20,60)
    out,toks=enc_tokens(data)
    # only count if tok mode RAW/REPEAT (probe prints tok[ lines only then)
    for t in toks:
        if "new_dist=1" in t: c["new"]+=1
        elif "rep=0" in t: c["rep0"]+=1
        elif "rep=1" in t: c["rep1"]+=1
        elif "rep=2" in t: c["rep2"]+=1
        elif "rep=3" in t:
            c["rep3"]+=1
            rep3_cases.append((data,toks))
print("counts:",dict(c))
print("rep3 cases:",len(rep3_cases))
for data,toks in rep3_cases[:5]:
    print("data len",len(data),data[:80])
    for t in toks[:10]: print(" ",t)
