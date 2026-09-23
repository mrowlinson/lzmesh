"""(a2) odd sizes + 41 anomaly confirm."""
import sys; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea(); P=2000
print("# odd 21..59 step2", flush=True)
for sz in range(21,60,2):
    data=plant(s,P,island_bytes("A",sz))
    r=run_cell(f"a_odd_sz{sz:02d}_P{P}",data,0xE05,"logs")
    print(fmt_cell(r), flush=True)
print("# 41 x5 determinism", flush=True)
for i in range(5):
    data=plant(s,P,island_bytes("A",41))
    r=run_cell(f"a_41_rep{i}",data,0xE05,"logs")
    print(fmt_cell(r), flush=True)
print("# 39..45 step1 re-run", flush=True)
for sz in range(39,46):
    data=plant(s,P,island_bytes("A",sz))
    r=run_cell(f"a_re_sz{sz:02d}_P{P}",data,0xE05,"logs")
    print(fmt_cell(r), flush=True)
