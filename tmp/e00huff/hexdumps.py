#!/usr/bin/env python3
"""Labeled hexdumps of chosen E00 COMP blocks. Usage: hexdumps.py (fixed plan)."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/e00huff')
from blockparse import u16, u32

def hx(b): return ' '.join(f'{x:02x}' for x in b)

def dump(enc, blk_idx, lane_head=64):
    data = open(enc, 'rb').read()
    pos = 0; bi = 0
    while bi < blk_idx:
        t = data[pos]
        if t == 0xFF: raise ValueError('blk idx past end')
        if t == 0x00: pos += 5 + u32(data, pos+1)
        else: pos += u16(data, pos+7) + 10
        bi += 1
    base = pos
    D = u32(data, pos+1); bo = u16(data, pos+5); fo = u16(data, pos+7)
    fpos = pos+fo
    flags = u16(data, fpos); tok = u16(data, fpos+2)
    lenc = u16(data, fpos+4); litc = u16(data, fpos+6); distc = u16(data, fpos+8)
    print(f'== {enc} blk{blk_idx} @file{base} D={D} bo={bo} fo={fo} total={fo+10}')
    print(f'  hdr[0:9]: {hx(data[base:base+9])}')
    print(f'  byteregion[{base+9}:{base+bo}] ({bo-9}B): {hx(data[base+9:base+bo])}')
    print(f'  footer[{fpos}:{fpos+10}]: {hx(data[fpos:fpos+10])} flags=0x{flags:04x} tok={tok} len={lenc} lit={litc} dist={distc}')
    rsz = fo - bo
    if rsz:
        region = data[base+bo:base+fo]
        ib = region[-1] >> 3; isz = max(4, (7*ib+12)//8); psz = rsz-isz
        print(f'  bitstream {rsz}B: payload {psz}B + index {isz}B (index_bits={ib})')
        print(f'  lane0 head[{base+bo}:{base+bo+lane_head}] ({lane_head}B): {hx(region[:lane_head])}')
        print(f'  index[{base+bo+psz}:{base+fo}]: {hx(region[psz:])}')
    else:
        print('  bitstream EMPTY')
    print()

dump('outputs/zeros64k.e00', 0)
dump('outputs/zeros64k.e00', 1)
dump('outputs/period8_1m.e00', 2)
dump('outputs/mixed1m.e00', 0)
dump('outputs/mixed1m.e00', 18, lane_head=64)
dump('outputs/trig_ab100.e00', 0, lane_head=32)
