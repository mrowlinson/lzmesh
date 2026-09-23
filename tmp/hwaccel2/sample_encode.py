#!/usr/bin/env python3
# sample_encode.py — run encspin + sample it (no shell backgrounding).
import subprocess, time, sys
RE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel2"
spin = subprocess.Popen([RE + "/encspin", "12"],
                        stdout=open(RE + "/logs/encspin-run.txt", "w"),
                        stderr=subprocess.STDOUT)
print(f"spin pid={spin.pid}", flush=True)
time.sleep(3)
r = subprocess.run(["sample", str(spin.pid), "5", "-file", RE + "/logs/sample-encode.txt"],
                   capture_output=True, text=True, timeout=60)
print("sample rc=", r.returncode)
print(r.stdout[-500:] if r.stdout else "")
print(r.stderr[-500:] if r.stderr else "")
spin.wait(timeout=30)
print("spin done rc=", spin.returncode)
