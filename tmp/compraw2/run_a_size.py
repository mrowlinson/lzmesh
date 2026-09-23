"""(a) size sweep 20..60 step2 at pos2000, A-island, e05."""
import sys; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea(); P=2000
print(f"# (a) pos={P} e05 A-island sizes 20..60 step2", flush=True)
for sz in range(20,61,2):
    data=plant(s,P,island_bytes("A",sz))
    r=run_cell(f"a_sz{sz:02d}_P{P}",data,0xE05,"logs")
    print(fmt_cell(r), flush=True)
# fine fill 30..42 step1 to nail exact flip(s)
print("# (a-fine) 30..42 step1", flush=True)
for sz in range(30,43):
    data=plant(s,P,island_bytes("A",sz))
    r=run_cell(f"a_fine_sz{sz:02d}_P{P}",data,0xE05,"logs")
    print(fmt_cell(r), flush=True)
