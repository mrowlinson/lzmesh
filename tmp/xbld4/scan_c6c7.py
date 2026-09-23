#!/usr/bin/env python3
# scan_c6c7.py — verify S2.4 C6 (fo<ds) + C7 (fo+10<remaining) on every work/*/L?.enc
import struct, glob, sys
bad = 0
ncomp = nraw = nfile = 0
for f in sorted(glob.glob('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/xbld4/work/*/L?.enc')):
    b = open(f, 'rb').read()
    n = len(b)
    nfile += 1
    pos = 0
    while pos < n:
        tag = b[pos]
        if tag == 0xFF:
            pos += 1
            break
        if tag == 0x00:
            ds = struct.unpack_from('<I', b, pos + 1)[0]
            nraw += 1
            # raw: no C6/C7; check ds<=MAX + ds!=0
            if ds == 0 or ds > 0x7FFFFFFF:
                print(f'{f}: raw ds={ds:#x} VIOLATION'); bad += 1
            pos += 5 + ds
        elif tag == 0x01:
            ds = struct.unpack_from('<I', b, pos + 1)[0]
            bo = struct.unpack_from('<H', b, pos + 5)[0]
            fo = struct.unpack_from('<H', b, pos + 7)[0]
            ncomp += 1
            rem = n - pos
            c1 = rem >= 9
            c3 = ds <= 0x7FFFFFFF and ds != 0
            c4 = bo >= 9
            c5 = bo <= fo
            c6 = fo < ds
            c7 = fo + 10 < rem
            if not (c1 and c3 and c4 and c5 and c6 and c7):
                print(f'{f}: comp ds={ds} bo={bo} fo={fo} rem={rem} C1={c1} C3={c3} C4={c4} C5={c5} C6={c6} C7={c7} VIOLATION')
                bad += 1
            pos += fo + 10
        else:
            print(f'{f}: badtag {tag:#x}'); bad += 1
            break
print(f'scanned files={nfile} raw={nraw} comp={ncomp} violations={bad}')
sys.exit(1 if bad else 0)
