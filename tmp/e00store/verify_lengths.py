#!/usr/bin/env python3
"""verify_lengths: prove E00 tokens are pure terminators by decoding length_bytes.
for each COMP block in each outputs/*.e00.bin: extract length_bytes from byte_region,
decode literal_run for the single 0xC0 token, check replay total == decoded_size.
replay model (stream-first block: 1 + lit_run + 2; else lit_run + 2).
"""
import struct, glob, os

ROOT = os.path.dirname(os.path.abspath(__file__))

def decode_len(short, escape, cur, lb):
    if short != escape:
        return short, cur
    extra = lb[cur]; cur += 1
    if extra == 255:
        extra = struct.unpack_from("<I", lb, cur)[0]; cur += 4
    return escape + extra, cur

def check(path):
    b = open(path, "rb").read()
    n = len(b)
    pos, bi, gfirst = 0, 0, True
    fails = 0
    while True:
        tag = b[pos]
        if tag == 0xFF:
            break
        if tag == 0x00:
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            pos += 5 + ds; bi += 1; gfirst = False
            continue
        ds = struct.unpack_from("<I", b, pos + 1)[0]
        bo = struct.unpack_from("<H", b, pos + 5)[0]
        fo = struct.unpack_from("<H", b, pos + 7)[0]
        flags, tc, lc, litc, dc = struct.unpack_from("<HHHHH", b, pos + fo)
        m = [(flags >> (3 * i)) & 7 for i in range(4)]
        br = b[pos + 9: pos + bo]
        # cursor walk to length_bytes
        cur = 0
        subs = {}
        for si, cnt in enumerate([litc, tc, lc, dc]):
            if m[si] == 0: need = cnt
            elif m[si] == 1: need = 1 if cnt > 0 else 0
            else: need = 0
            subs[si] = br[cur:cur + need]
            cur += need
        lb = subs[2]
        if m[2] == 1 and lc > 0:
            lb = bytes([subs[2][0]]) * lc
        toks = subs[1]
        if m[1] == 1 and tc > 0:
            toks = bytes([subs[1][0]]) * tc
        line = f"blk{bi} ds={ds} tc={tc} dc={dc} litc={litc} lc={lc} modes={m}"
        if tc == 1 and dc == 0 and len(toks) == 1 and toks[0] == 0xC0:
            lit_run, c2 = decode_len(3, 3, 0, lb)
            # literals fill block exactly; trailing len-2 match truncated to 0
            # (accepted by Apple decoder per round-trip EXACT). stream-first
            # block pre-emits literals[0] via first-byte rule.
            expect = ds - 1 if gfirst else ds
            litinfo = ""
            if m[0] == 1:
                litinfo = f" litval=0x{subs[0][0]:02x}" if subs[0] else " litval=?"
            elif m[0] == 2:
                litinfo = " lit=HUFFMAN(bitstream)"
            # + first-byte rule: first block of stream emits literals[0] first
            ok = (lit_run == expect) and (c2 == len(lb)) and (litc == ds)
            print(f"  {line} tok=c0 lit_run={lit_run} expect={expect} lb_used={c2}/{len(lb)} lbhex={lb[:8].hex()}{litinfo} {'OK' if ok else 'FAIL'}")
            if not ok:
                fails += 1
        else:
            print(f"  {line} NON-C0-SHAPE toks={toks[:8].hex() if toks else '-'} modes-lit={m[0]} FAIL-shape")
            fails += 1
        pos += fo + 10; bi += 1; gfirst = False
    return fails

tot = 0
for p in sorted(glob.glob(os.path.join(ROOT, "outputs", "*.e00.bin"))):
    print(f"FILE {os.path.basename(p)}")
    tot += check(p)
print("TOTAL-FAILS", tot)
