#!/usr/bin/env python3
"""gapgroups.py — own followup: gap before array, nonzero index span, 8-group set.
Usage: python3 gapgroups.py post_<corpus>.bin <array_off> <label>
"""
import sys

POISON = 0xA5
path, off, label = sys.argv[1], int(sys.argv[2]), sys.argv[3]
post = open(path, 'rb').read()
arr = list(post[off:off + 256])
nz = [i for i, v in enumerate(arr) if v]
groups = sorted(set(i // 8 for i in nz))
# gap: last changed byte strictly before off
prev = off - 1
while prev >= 0 and post[prev] == POISON:
    prev -= 1
gap = off - 1 - prev
# head bytes + first-changed
first = next(i for i, x in enumerate(post) if x != POISON)
import struct
u32 = struct.unpack_from('<8I', post, first)
print(f'== {label}: array_off={off}')
print(f'   first_changed={first} u32head={list(u32)}')
print(f'   gap_before_array={gap}B (last changed @{prev})')
print(f'   nzspan=[{min(nz)}..{max(nz)}] ngroups={len(groups)} groups={groups}')
print(f'   nzeros_inside_span={sum(1 for i in range(min(nz), max(nz) + 1) if arr[i] == 0)}')
# per-group nonzero counts for groups with any
import collections
gc = collections.Counter(i // 8 for i in nz)
print(f'   group_nz={dict(sorted(gc.items()))}')
# tail: extent end + terminal ramp check
last = max(i for i, x in enumerate(post) if x != POISON)
print(f'   extent_end={last} tail16={(bytes(post[last - 15:last + 1])).hex(" ")}')
