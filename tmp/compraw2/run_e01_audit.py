"""e01 size 38..50 + sea run audit + multiblock audit."""
import sys, os, glob, struct; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea(); P=2000
print("# e01 sizes 38..50 step1 P2000", flush=True)
for sz in range(38,51):
    data=plant(s,P,island_bytes("A",sz))
    r=run_cell(f"e01_sz{sz:02d}_P{P}",data,0xE01,"logs")
    print(fmt_cell(r), flush=True)
print("# e09 sizes 39..48 step1 P2000 (confirm L9==L5)", flush=True)
for sz in [39,40,41,42,46,47,48]:
    data=plant(s,P,island_bytes("A",sz))
    r=run_cell(f"e09_sz{sz:02d}_P{P}",data,0xE09,"logs")
    print(fmt_cell(r), flush=True)
print("# sea dist1 runs (consecutive equal bytes) 0..2600", flush=True)
runs=[]
for i in range(1,2600):
    if s[i]==s[i-1]:
        L=2
        while i+L<8192 and s[i+L]==s[i]: L+=1
        runs.append((i-1,L,s[i]))
print(f"count={len(runs)} first20={runs[:20]}")
print("# multiblock audit: all .lz in logs/", flush=True)
n_single=n_multi=n_fail=0
multi=[]
for lz in sorted(glob.glob(os.path.join(ROOT,"logs","*.lz"))):
    enc=open(lz,"rb").read()
    info=parse_stream(enc)
    v=info["verdict"]
    if v in ("C","R","EMPTY"): n_single+=1
    else: n_multi+=1; multi.append((os.path.basename(lz),v,info["elen"]))
    if not info["exact"]: n_fail+=1; print(f"NONEXACT {lz}")
print(f"single={n_single} multi={n_multi} nonexact={n_fail}")
for m in multi[:20]: print(m)
