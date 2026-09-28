#!/usr/bin/env python3
"""P8-T2: 4 more base + 4 more post e01 sample runs (5-run medians with run 1)."""
import subprocess, os
PROF = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p8-t2/tmp/p8-t2/prof"
P1 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p8-t2/tmp/p1-profile"
CMD = PROF + "/onerun.py"
JOBS = [
    (PROF + "/dbg/prof_harness_g2", "base-e01-r%d" % i,
     ["enc", "0xe01", "corpus/s22-n100000-alphabet-0xe01.bin", "2100"])
    for i in (2, 3, 4, 5)
] + [
    (PROF + "/dbg2/prof_harness_t2", "post-e01-r%d" % i,
     ["enc", "0xe01", "corpus/s22-n100000-alphabet-0xe01.bin", "2100"])
    for i in (2, 3, 4, 5)
]
for h, tag, argv in JOBS:
    print(f"=== {tag} ===", flush=True)
    r = subprocess.run(["python3", CMD, h, tag, "20"] + argv, cwd=PROF,
                       capture_output=True, text=True, timeout=900)
    print(r.stdout[-300:] if r.returncode == 0 else ("FAIL " + r.stderr[-500:]),
          flush=True)
print("ALL DONE", flush=True)
