import subprocess
import sys
import time

# usage: timeout_run.py <logpath> <timeout_secs> <cmd...>
# macOS lacks timeout(1); this wrapper enforces per-call deadlines.
logpath, timeout = sys.argv[1], int(sys.argv[2])
cmd = sys.argv[3:]
t0 = time.time()
try:
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, timeout=timeout)
    out, rc, note = p.stdout, p.returncode, "completed"
except subprocess.TimeoutExpired as e:
    out = (e.stdout or "") + f"\n[TIMEOUT after {timeout}s]\n"
    rc, note = 99, "timeout"
dt = time.time() - t0
with open(logpath, "w") as f:
    f.write(f"# cmd: {' '.join(cmd)}\n# rc={rc} {note} elapsed={dt:.1f}s\n")
    f.write(out)
print(f"rc={rc} {note} elapsed={dt:.1f}s log={logpath} bytes={len(out)}")
tail = out[-1500:] if out else ""
print("--- tail ---")
print(tail)
