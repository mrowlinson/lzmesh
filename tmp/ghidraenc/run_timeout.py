#!/usr/bin/env python3
"""run_with_timeout.py — macOS lacks timeout(1); enforce deadline via subprocess."""
import subprocess, sys

def main():
    secs = int(sys.argv[1])
    log = sys.argv[2]
    cmd = sys.argv[3:]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=secs)
        rc, note = p.returncode, "completed"
    except subprocess.TimeoutExpired as e:
        rc, note = 124, f"TIMEOUT after {secs}s"
        out, err = (e.stdout or ""), (e.stderr or "")
        with open(log, "w") as f:
            f.write(f"# {note}\n# cmd: {' '.join(cmd)}\n## stdout\n{out}\n## stderr\n{err}\n")
        print(f"{note} RC={rc} log={log}")
        return rc
    with open(log, "w") as f:
        f.write(f"# {note} RC={rc}\n# cmd: {' '.join(cmd)}\n## stdout\n{p.stdout}\n## stderr\n{p.stderr}\n")
    print(f"{note} RC={rc} log={log}")
    return rc

if __name__ == "__main__":
    sys.exit(main())
