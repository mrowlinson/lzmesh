"""repro COMPRAW 38B setup before bisect."""
import sys; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea()
cells=[
    ("repro_A38_P0", plant(s,0,island_bytes("A",38)), 0xE05),
    ("repro_A38_P500", plant(s,500,island_bytes("A",38)), 0xE05),
    ("repro_A38_P1000", plant(s,1000,island_bytes("A",38)), 0xE05),
    ("repro_A38_P1500", plant(s,1500,island_bytes("A",38)), 0xE05),
    ("repro_A38_P2000", plant(s,2000,island_bytes("A",38)), 0xE05),
    ("repro_A38_P3000", plant(s,3000,island_bytes("A",38)), 0xE05),
    ("repro_A38_P4000", plant(s,4000,island_bytes("A",38)), 0xE05),
    ("repro_A38_P6000", plant(s,6000,island_bytes("A",38)), 0xE05),
    ("repro_A39_P2000", plant(s,2000,island_bytes("A",39)), 0xE05),
    ("repro_A40_P2000", plant(s,2000,island_bytes("A",40)), 0xE05),
    ("repro_A31_P2000", plant(s,2000,island_bytes("A",31)), 0xE05),
    ("repro_purerand", s, 0xE05),
]
for name,data,algo in cells:
    r=run_cell(name,data,algo,"logs")
    print(fmt_cell(r), flush=True)
