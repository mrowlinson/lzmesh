import subprocess, sys
# usage: run_timeout.py <timeout_sec> <logpath> <cmd...>
to = int(sys.argv[1]); log = sys.argv[2]; cmd = sys.argv[3:]
try:
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=to)
    open(log, 'wb').write(p.stdout)
    print(f"RC={p.returncode} bytes={len(p.stdout)}")
    sys.exit(p.returncode)
except subprocess.TimeoutExpired as e:
    out = e.stdout or b''
    open(log, 'wb').write(out + b'\n[TIMEOUT after %d s]\n' % to)
    print(f"TIMEOUT bytes={len(out)}")
    sys.exit(99)
