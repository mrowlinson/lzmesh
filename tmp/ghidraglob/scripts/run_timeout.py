#!/usr/bin/env python3
"""run_timeout.py (own) — macOS lacks timeout(1); wrap slow calls. usage: run_timeout.py SECS cmd..."""
import subprocess, sys
timeout = int(sys.argv[1])
cmd = sys.argv[2:]
try:
    p = subprocess.run(cmd, timeout=timeout)
    sys.exit(p.returncode)
except subprocess.TimeoutExpired:
    print(f"TIMEOUT after {timeout}s: {' '.join(cmd)}", flush=True)
    sys.exit(124)
