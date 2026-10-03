#!/usr/bin/env python3
# flood_range_bisect.py — binary-search matter-call regions per div cell.
import os, subprocess, sys
B = '/Volumes/NVME/lzmesh-cleanroom/waves/r17-memo/bin/flood_bisect'
R = '/Volumes/NVME/lzmesh-cleanroom/waves/r17-memo'
env0 = dict(os.environ, ENC_LOOP_QUIET='1', SKIP_FLOOD_CALL='999999')
def ncalls(path):
    e = dict(env0)
    p = subprocess.run([B, '-n', '1', '-l', '9', path], capture_output=True, text=True, env=e)
    n = sum(1 for ln in p.stderr.splitlines() if 'FLOODCALL' in ln)
    return n // 2
def matters(path, per, lo, hi):
    e = dict(env0, SKIP_FLOOD_FROM=str(per + lo), SKIP_FLOOD_TO=str(per + hi))
    p = subprocess.run([B, '-n', '1', '-l', '9', path], capture_output=True, text=True, env=e)
    return p.returncode != 0
def bisect(path, per, lo, hi, out, depth=0):
    if lo >= hi or not matters(path, per, lo, hi):
        return
    if hi - lo == 1:
        out.append(lo)
        return
    mid = (lo + hi) // 2
    bisect(path, per, lo, mid, out, depth + 1)
    bisect(path, per, mid, hi, out, depth + 1)
cells = ['s04-n100000', 's07-n65535', 's09-n16384', 's12-n65536', 's13-n65535', 's16-n9999']
for c in cells:
    path = '%s/alph/%s-alphabet.bin' % (R, c)
    per = ncalls(path)
    out = []
    bisect(path, per, 0, per, out)
    print('%s calls=%d matters=%s' % (c, per, out), flush=True)
