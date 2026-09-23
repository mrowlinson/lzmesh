"""run_e09 — verify e09==e05 at holes + determinism x3."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *
for sz in [39,41,47]:
    for algo in ["e05","e09"]:
        data = island_input(sz, 2000, "A")
        r = run_enc(data, algo, f"e09_S{sz}_{algo}")
        print(f"S{sz} {algo} enc={len(r['enc'])} sha={sha8(r['enc'])} {r['log']}")
# determinism: S41 P2000 e05 x3 (should be R same sha), S39 x3
for sz in [41,39]:
    shas=set()
    for i in range(3):
        data=island_input(sz,2000,"A")
        r=run_enc(data,"e05",f"det_S{sz}_{i}")
        shas.add(sha8(r["enc"]))
    print(f"det S{sz} x3 shas={shas} {'OK' if len(shas)==1 else 'FAIL'}")
print("DONE_E09")
