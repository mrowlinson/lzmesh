#!/usr/bin/env python3
"""tail-content lookahead test: fixed prefix (alph96/1234 :16370) + varied tails."""
import random, subprocess, os, re
D=os.path.dirname(os.path.abspath(__file__))
r=random.Random(1234); pref=bytes(r.randrange(96) for _ in range(16370))
def run(tag, tail):
    p=os.path.join(D,"tail.bin")
    open(p,"wb").write(pref+tail)
    lz=p+".lz"
    s=subprocess.run([os.path.join(D,"probe"),"5",p,lz],capture_output=True,text=True).stdout
    nb=len(re.findall(r"^b\d+ ",s,re.M))
    ds=re.findall(r"^b\d+ (?:COMP ds=(\d+)|RAW ds=(\d+))",s,re.M)
    ds=[int(a or b) for a,b in ds]
    ov=re.findall(r"over b\d+ ci\d+ sum=\d+ budget=\d+ over=([+-]\d+) (\w+)",s)
    print(f"{tag}: n={len(pref+tail)} nb={nb} ds={ds} over={ov}",flush=True)
# length 33 tails (absorb length): original bytes vs random contents
r0=random.Random(1234); full33=bytes(r0.randrange(96) for _ in range(16403))[16370:]
run("orig33",full33)
for s in (1,2,3):
    run(f"rnd33_s{s}",bytes(random.Random(s).randrange(96) for _ in range(33)))
run("zero33",bytes(33))
run("A33",b"A"*33)
# length 34 tails (split length)
r0=random.Random(1234); full34=bytes(r0.randrange(96) for _ in range(16404))[16370:]
run("orig34",full34)
for s in (1,2,3):
    run(f"rnd34_s{s}",bytes(random.Random(s).randrange(96) for _ in range(34)))
run("zero34",bytes(34))
