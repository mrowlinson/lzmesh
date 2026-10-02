#!/usr/bin/env python3
# sample_tip.py — sample a tip-looper cell: spawn, sleep 2, sample 10s, kill.
import subprocess, sys, time, os
P = "/Volumes/NVME/r13pmu"
tag, level, raw, reps = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
env = dict(os.environ, ENC_LOOP_QUIET="1")
log = open(f"{P}/{tag}.log", "w")
lo = subprocess.Popen(["taskpolicy", "-t", "0", "-l", "0",
                       f"{P}/enc_loop13tip-g", "-n", reps, "-l", level, raw],
                      stdout=log, stderr=subprocess.STDOUT, env=env)
time.sleep(2)
r = subprocess.run(["sample", str(lo.pid), "10", "-file", f"{P}/{tag}.sample"],
                   capture_output=True, text=True)
lo.kill()
lo.wait()
log.close()
print(tag, "sample-rc=", r.returncode, flush=True)
body = open(f"{P}/{tag}.log").read().strip()
print(tag, "logtail=", body.splitlines()[-1] if body else "(killed-mid-run)", flush=True)
import re
m = re.search(r"Call graph:\n\s+(\d+)", open(f"{P}/{tag}.sample").read())
print(tag, "samples=", m.group(1) if m else "?", flush=True)
