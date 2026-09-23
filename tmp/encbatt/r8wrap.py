#!/usr/bin/env python3
"""Transparent battery CLI wrapper: logs argv, tees stdin/stdout, saves
per-invocation (input, output) for post-battery failset forensics.
Env: ENCBATT_WRAP_REAL=real binary, ENCBATT_WRAP_TAG=o|p,
     ENCBATT_WRAP_DIR=save dir. Fully transparent: same stdout/exit code.
"""
import hashlib
import json
import os
import subprocess
import sys

def main():
    real = os.environ['ENCBATT_WRAP_REAL']
    tag = os.environ['ENCBATT_WRAP_TAG']
    d = os.environ['ENCBATT_WRAP_DIR']
    os.makedirs(d, exist_ok=True)
    argv = sys.argv[1:]
    # read stdin fully iff piped (battery may pass input via stdin or file)
    inp = b''
    if not sys.stdin.isatty():
        try:
            inp = sys.stdin.buffer.read()
        except Exception:
            inp = b''
    p = subprocess.run([real] + argv, input=inp if inp else None,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    # locate input bytes: stdin else first existing file arg
    ibytes = inp
    if not ibytes:
        for a in argv:
            if os.path.isfile(a):
                try:
                    with open(a, 'rb') as f:
                        ibytes = f.read()
                    break
                except Exception:
                    pass
    key = hashlib.sha256(ibytes).hexdigest()[:16] if ibytes else 'noinput'
    ah = hashlib.sha256(json.dumps(argv).encode()).hexdigest()[:8]
    base = f'{key}_{ah}_{tag}'
    try:
        with open(os.path.join(d, base + '.out'), 'wb') as f:
            f.write(p.stdout)
        with open(os.path.join(d, base + '.arg'), 'w') as f:
            json.dump({'argv': argv, 'rc': p.returncode,
                       'stderr': p.stderr[:400].decode('utf-8', 'replace'),
                       'outlen': len(p.stdout), 'inlen': len(ibytes)}, f)
    except Exception:
        pass
    sys.stdout.buffer.write(p.stdout)
    sys.stdout.buffer.flush()
    sys.stderr.buffer.write(p.stderr)
    return p.returncode

if __name__ == '__main__':
    sys.exit(main())
