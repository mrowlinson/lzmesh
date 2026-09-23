"""(a3) full 20..60 step1 at P2000."""
import sys; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea(); P=2000
for sz in range(20,61):
    data=plant(s,P,island_bytes("A",sz))
    r=run_cell(f"a_full_sz{sz:02d}_P{P}",data,0xE05,"logs")
    print(fmt_cell(r), flush=True)
