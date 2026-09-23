#!/usr/bin/env python3
"""lanesuf.py — lane+suffix decode for all-RAW/REPEAT blocks (lanes at bit 0).
importable + CLI test on T2.
"""
import struct, sys

def parse_lanes(bitstream: bytes):
    """return (payload, lane_lens[8], lane_starts[8], index_bits) or None if empty/invalid"""
    n=len(bitstream)
    if n==0:
        return (b"",[0]*8,[0]*8,None)
    ib=bitstream[-1]>>3
    if not (1<=ib<=23):
        return None
    isize=max(4,(7*ib+12)//8)
    if n<=isize:
        return None
    psize=n-isize
    payload=bitstream[:psize]
    # index fields
    lens=[]
    for i in range(7):
        bit=i*ib
        byte_off=psize+(bit//8)
        # need 4 bytes available from byte_off within bitstream? spec S3.3.f says load u32le must have 4 bytes.
        # for parsing, clamp: if beyond, fail
        if byte_off+4>len(bitstream):
            # try partial load (last field may be near end, but spec requires 4 bytes; use available + zero?)
            # for our small cases, index is at end, byte_off+4 may exceed by reading into footer — but we only have region.
            # emulate by padding with zeros (footer bytes unknown here). Better: caller passes larger buffer.
            # for now, pad.
            buf=bitstream[byte_off:]+b"\x00"*4
            v=struct.unpack_from('<I',buf,0)[0]
        else:
            v=struct.unpack_from('<I',bitstream,byte_off)[0]
        v=(v>>(bit%8)) & ((1<<ib)-1)
        lens.append(v)
    s=sum(lens)
    lane7=psize-s
    lens.append(lane7)
    starts=[]
    acc=0
    for i in range(8):
        starts.append(acc)
        acc+=lens[i]
    return (payload,lens,starts,ib)

def read_suffixes(payload: bytes, lens, starts, dist_syms):
    """dist_syms: list of symbol bytes. returns list of (suffix_val, D) or None on fail"""
    # per-lane bit offsets (bits consumed within lane)
    lane_bitpos=[0]*8
    out=[]
    for i,sym in enumerate(dist_syms):
        sb=(sym>>3)&0x1F
        low3=sym&7
        if sb==0:
            D=(8<<0)+low3-7
            out.append((0,D))
            continue
        lane=i%8
        L=lens[lane]; S=starts[lane]
        # lane bytes
        lane_bytes=payload[S:S+L] if L>0 else b""
        # read sb bits LSB-first from lane_bitpos[lane]
        val=0
        for k in range(sb):
            absbit=lane_bitpos[lane]+k
            byte_i=absbit//8; bit_i=absbit%8
            if byte_i>=len(lane_bytes):
                return None
            b=(lane_bytes[byte_i]>>bit_i)&1
            val|=(b<<k)
        lane_bitpos[lane]+=sb
        D=(8<<sb)+low3+8*val-7
        out.append((val,D))
    return out

if __name__=="__main__":
    # test on T2 bitstream from raw_T2.log: 03 02 03 0b 00 00 08
    bs=bytes.fromhex("03 02 03 0b 00 00 08")
    r=parse_lanes(bs)
    print(r)
    payload,lens,starts,ib=r
    print("payload",payload.hex(),"lens",lens,"starts",starts,"ib",ib)
    syms=bytes.fromhex("0b 0f 07 0f")
    print(read_suffixes(payload,lens,starts,list(syms)))
