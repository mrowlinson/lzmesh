"""(b) pos sweeps at size38."""
import sys; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea(); SZ=38
print("# b-coarse 1500..2500 step100 sz38", flush=True)
for p in range(1500,2501,100):
    data=plant(s,p,island_bytes("A",SZ))
    r=run_cell(f"b_coarse_P{p}_S{SZ}",data,0xE05,"logs")
    print(fmt_cell(r), flush=True)
print("# b-mid 1500..2100 step25 sz38", flush=True)
for p in range(1500,2101,25):
    data=plant(s,p,island_bytes("A",SZ))
    r=run_cell(f"b_mid_P{p}_S{SZ}",data,0xE05,"logs")
    print(fmt_cell(r), flush=True)
