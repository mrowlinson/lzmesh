#!/usr/bin/env python3
# split.py — split sim-spawn merged stream: first line = status, rest = payload.
# Usage: split.py <rawfile> <payloadout>; prints status line + WARN if trailing bytes.
import re, sys
raw = sys.argv[1]
out = sys.argv[2]
d = open(raw, 'rb').read()
i = d.find(b'\n')
if i < 0:
    print(f'STATUS: <none> WARN no-newline rawlen={len(d)}')
    open(out, 'wb').write(b'')
    sys.exit(0)
status = d[:i].decode('ascii', 'replace')
rest = d[i + 1:]
m = re.search(r'ret=(\d+)', status)
ret = int(m.group(1)) if m else None
if ret is not None:
    open(out, 'wb').write(rest[:ret])
    extra = len(rest) - ret
    warn = '' if extra == 0 else f' WARN extra={extra}'
else:
    open(out, 'wb').write(rest)
    warn = ' WARN no-ret-parse'
print(f'STATUS: {status}{warn}')
