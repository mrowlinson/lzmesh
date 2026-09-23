"""hysteresis: predecessor-independence + order-independence + repeatability."""
import sys, subprocess, os; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import ROOT
HY=os.path.join(ROOT,"hyst")
L=os.path.join(ROOT,"logs")
def hyst_seq(names, algo=0xE05):
    paths=[os.path.join(L,n+".bin") for n in names]
    p=subprocess.run([HY,hex(algo)]+paths,capture_output=True,text=True,timeout=60)
    return p.stdout.strip()
# need .bin names: b_fine_P1539_S38 etc. exist from earlier runs
print("# H1: P1540(R) alone vs after C(1539) vs after R(1547)", flush=True)
print(hyst_seq(["b_fine_P1540_S38"]), flush=True)
print(hyst_seq(["b_fine_P1539_S38","b_fine_P1540_S38"]), flush=True)
print(hyst_seq(["b_fine_P1547_S38","b_fine_P1540_S38"]), flush=True)
print("# H2: P1539(C) alone vs after R(1540) vs after C(1541)", flush=True)
print(hyst_seq(["b_fine_P1539_S38"]), flush=True)
print(hyst_seq(["b_fine_P1540_S38","b_fine_P1539_S38"]), flush=True)
print(hyst_seq(["b_fine_P1541_S38","b_fine_P1539_S38"]), flush=True)
print("# H3: ascending vs descending 1539..1546 in one process", flush=True)
asc=[f"b_fine_P{p}_S38" for p in range(1539,1547)]
desc=list(reversed(asc))
print("ASC:", flush=True); print(hyst_seq(asc), flush=True)
print("DESC:", flush=True); print(hyst_seq(desc), flush=True)
print("# H4: repeat P1540 x3 + P1539 x3 same process", flush=True)
print(hyst_seq(["b_fine_P1540_S38"]*3), flush=True)
print(hyst_seq(["b_fine_P1539_S38"]*3), flush=True)
print("# H5: size-flip P2000 sz40(C) vs sz41(R) predecessor swap", flush=True)
print(hyst_seq(["a_full_sz40_P2000","a_full_sz41_P2000"]), flush=True)
print(hyst_seq(["a_full_sz41_P2000","a_full_sz40_P2000"]), flush=True)
print(hyst_seq(["a_full_sz41_P2000"]), flush=True)
print(hyst_seq(["a_full_sz40_P2000"]), flush=True)
