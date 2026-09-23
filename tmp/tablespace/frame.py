#!/usr/bin/env python3
"""Own framing + footer parser, re-derived from 02 S2. No sibling import."""
import struct, sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

MODE = {0:'RAW',1:'REPEAT',2:'HUFFMAN'}

def walk(enc):
    """Returns (blocks, end_pos). Each block dict has kind, pos, len, decoded_size, etc."""
    pos = 0
    blocks = []
    n = len(enc)
    while True:
        if pos >= n:
            return blocks, None
        tag = enc[pos]
        if tag == 0xFF:
            return blocks, pos
        elif tag == 0x00:
            if pos+5 > n: return blocks, None
            ds = u32(enc, pos+1)
            blen = 5+ds
            blocks.append(dict(kind='raw', pos=pos, len=blen, decoded_size=ds))
            pos += blen
        elif tag == 0x01:
            if pos+9 > n: return blocks, None
            ds = u32(enc, pos+1)
            bit_off = u16(enc, pos+5)
            foot_off = u16(enc, pos+7)
            blen = foot_off+10
            b = dict(kind='comp', pos=pos, len=blen, decoded_size=ds,
                     bit_off=bit_off, foot_off=foot_off)
            # footer
            fo = pos+foot_off
            if fo+10 <= n:
                flags = u16(enc, fo)
                tc = u16(enc, fo+2); lc = u16(enc, fo+4)
                litc = u16(enc, fo+6); dc = u16(enc, fo+8)
                b['flags']=flags; b['tc']=tc; b['lc']=lc; b['litc']=litc; b['dc']=dc
                b['modes']=[(flags>>(3*i))&7 for i in range(4)]
                b['mode_names']=[MODE.get(m,f'R{m}') for m in b['modes']]
            blocks.append(b)
            pos += blen
        else:
            return blocks, None

def check(enc, orig_len):
    blocks, end = walk(enc)
    ok_end = (end is not None and end == len(enc)-1 and enc[end]==0xFF)
    s = sum(b['decoded_size'] for b in blocks)
    return blocks, end, ok_end, s, (s==orig_len)

def r32(n):
    return 0 if n==0 else ((n+31)//32)*32

def layout_S(b):
    """S = end of padded tokens per S4.2.e order. Returns (S, parts)."""
    dc=b['dc']; lc=b['lc']; litc=b['litc']; tc=b['tc']
    p0=r32(4*dc); p1=r32(dc); p2=r32(lc); p3=r32(litc); p4=r32(tc)
    S=p0+p1+p2+p3+p4
    return S, (p0,p1,p2,p3,p4)

if __name__ == '__main__':
    enc = open(sys.argv[1],'rb').read()
    orig = None
    if len(sys.argv)>2:
        try: orig = len(open(sys.argv[2],'rb').read())
        except: orig = int(sys.argv[2])
    blocks, end, ok_end, s, ok_sum = check(enc, orig if orig is not None else -1)
    print(f"len={len(enc)} blocks={len(blocks)} end={end} ok_end={ok_end} sum_dec={s} orig={orig} ok_sum={ok_sum}")
    for i,b in enumerate(blocks):
        if b['kind']=='raw':
            print(f" b{i} raw pos={b['pos']} len={b['len']} dec={b['decoded_size']}")
        else:
            fl=b.get('flags','?')
            print(f" b{i} comp pos={b['pos']} len={b['len']} dec={b['decoded_size']} bit_off={b['bit_off']} foot_off={b['foot_off']} bit_region={b['foot_off']-b['bit_off']} flags=0x{fl:04x}" if isinstance(fl,int) else f" b{i} comp {b}")
            if 'tc' in b:
                print(f"     tc={b['tc']} lc={b['lc']} litc={b['litc']} dc={b['dc']} modes={b['mode_names']} raw_modes={b['modes']}")
                S,parts=layout_S(b)
                print(f"     layout r32 parts={parts} S={S} S+2576={S+2576} total={S+2576} {'OVER' if S+2576>65536 else 'ok'}")
