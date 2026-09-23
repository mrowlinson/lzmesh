#!/usr/bin/env python3
"""gaph34 follow-ups F1/F2/F3. Appends logs/run.log + logs/results.tsv rows."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run import run_dec, LOG

R = []
# F1: ceiling bisect (0->0 model: 62912 A, rest R)
R.append(run_dec("F1-t62912", "t_62912", 0xE05, 125825, pred="ACCEPT", expect_bytes="A"))
R.append(run_dec("F1-t62913", "t_62913", 0xE05, 125827, pred=0))
R.append(run_dec("F1-t62944", "t_62944", 0xE05, 125889, pred=0))
R.append(run_dec("F1-t64000", "t_64000", 0xE05, 128001, pred=0))
R.append(run_dec("F1-t65000", "t_65000", 0xE05, 130001, pred=0))
# F2: true misaligned src (same bytes, odd address)
R.append(run_dec("F2-MIS-07", "t_100", 0xE05, 201, scratch="aligned",
                 srcoff=1, pred="ACCEPT", expect_bytes="A"))
# F3: C6-fixed DR0 escapes
R.append(run_dec("F3-DR0-07b", "dr0_07b", 0xE05, 13, pred="ACCEPT", expect_bytes="A"))
R.append(run_dec("F3-DR0-08b", "dr0_08b", 0xE05, 17, pred="ACCEPT", expect_bytes="A"))
npass = sum(1 for r in R if r[4] == "PASS")
open(os.path.join(LOG, "run.log"), "a").write(f"FOLLOWUP pass={npass}/{len(R)}\n")
print(f"FOLLOWUP pass={npass}/{len(R)}")
for r in R: print("  ", r[0], "pred=" + r[1], "ret=" + r[2], "body=" + r[3], r[4])
