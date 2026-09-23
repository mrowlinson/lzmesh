#!/usr/bin/env python3
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/copystepsA")
import sweep
for (L,d) in [(4,2),(9,1),(32,16),(64,32),(2,1),(2,16),(8,8),(33,4)]:
    r = sweep.run_cell(L,d)
    print(r)
