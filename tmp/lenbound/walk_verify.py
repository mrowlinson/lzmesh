#!/usr/bin/env python3
"""lenbound walk_verify — own framing walk (S2.8) + footer parse.
Usage: python3 walk_verify.py enc_100.bin 100 [enc_1000.bin 1000 ...]
Verifies: walk consumes exactly, sum decoded_size == N, END on final byte, no trailing.
Parses compressed blocks: offsets, flags/modes, counts, byte_region consumption.
"""
import sys, struct

def u16le(b, o): return b[o] | (b[o+1] << 8)
def u32le(b, o): return b[o] | (b[o+1]<<8) | (b[o+2]<<16) | (b[o+3]<<24)

def parse_file(path, exp_n):
    b = open(path, 'rb').read()
    n = len(b)
    print(f"== {path} src_size={n} exp_n={exp_n}")
    print(f"hex: {' '.join(f'{x:02x}' for x in b)}")
    pos = 0
    idx = 0
    total_decoded = 0
    ok = True
    while True:
        if pos >= n:
            print(f"FAIL: walk ran past end pos={pos} n={n}")
            ok = False
            break
        tag = b[pos]
        if tag == 0xFF:
            print(f"block[{idx}] END at pos={pos}")
            if pos != n - 1:
                print(f"FAIL: END not on final byte pos={pos} n-1={n-1} trailing={n-1-pos}")
                ok = False
            else:
                print(f"END lands on final byte, trailing=0")
            pos += 1
            break
        elif tag == 0x00:
            if pos + 5 > n:
                print("FAIL: raw header truncated"); ok=False; break
            ds = u32le(b, pos+1)
            print(f"block[{idx}] RAW pos={pos} decoded_size={ds} total_len={5+ds}")
            total_decoded += ds
            pos += 5 + ds
            idx += 1
        elif tag == 0x01:
            if pos + 9 > n:
                print("FAIL: comp header truncated"); ok=False; break
            ds = u32le(b, pos+1)
            bso = u16le(b, pos+5)
            fso = u16le(b, pos+7)
            print(f"block[{idx}] COMP pos={pos} decoded_size={ds} bitstream_off={bso} footer_off={fso} total_len={fso+10}")
            # constraints C1..C7 (header part)
            rem = n - pos
            c1 = rem >= 9
            c4 = bso >= 9
            c5 = bso <= fso
            c6 = fso < ds
            c7 = fso + 10 < rem
            print(f"  C1={c1} C4={c4} C5={c5} C6 fso<ds {fso}<{ds}={c6} C7 fso+10<rem {fso+10}<{rem}={c7}")
            if pos + fso + 10 > n:
                print("FAIL: footer past end"); ok=False; break
            flags = u16le(b, pos+fso)
            tok_c = u16le(b, pos+fso+2)
            len_c = u16le(b, pos+fso+4)
            lit_c = u16le(b, pos+fso+6)
            dist_c = u16le(b, pos+fso+8)
            m_lit = flags & 7; m_tok = (flags>>3)&7; m_len = (flags>>6)&7; m_dist=(flags>>9)&7; res=(flags>>12)&15
            print(f"  footer flags=0x{flags:04x} modes lit={m_lit} tok={m_tok} len={m_len} dist={m_dist} res={res}")
            print(f"  counts tok={tok_c} len={len_c} lit={lit_c} dist={dist_c}")
            # C8..C12
            print(f"  C8 tok!=0 {tok_c!=0} C9 tok<=ds {tok_c<=ds} C10 len<=ds {len_c<=ds} C11 lit<=ds {lit_c<=ds} C12 dist<=tok {dist_c<=tok_c}")
            # byte_region consumption
            def consumed(mode, cnt):
                if mode == 0: return cnt  # RAW
                if mode == 1: return (1 if cnt>0 else 0)  # REPEAT
                return 0  # HUFFMAN
            lc = consumed(m_lit, lit_c); tc = consumed(m_tok, tok_c)
            nc = consumed(m_len, len_c); dc = consumed(m_dist, dist_c)
            br_size = bso - 9
            used = lc+tc+nc+dc
            print(f"  byte_region size={br_size} used lit{lc}+tok{tc}+len{nc}+dist{dc}={used} slack={br_size-used}")
            br = b[pos+9:pos+bso]
            print(f"  byte_region hex: {' '.join(f'{x:02x}' for x in br)}")
            # carve payloads
            o = 0
            lit_pay = br[o:o+lc]; o+=lc
            tok_pay = br[o:o+tc]; o+=tc
            len_pay = br[o:o+nc]; o+=nc
            dist_pay = br[o:o+dc]; o+=dc
            print(f"  lit_pay: {' '.join(f'{x:02x}' for x in lit_pay)}")
            print(f"  tok_pay: {' '.join(f'{x:02x}' for x in tok_pay)}")
            print(f"  len_pay: {' '.join(f'{x:02x}' for x in len_pay)}")
            print(f"  dist_pay: {' '.join(f'{x:02x}' for x in dist_pay)}")
            bs_size = fso - bso
            print(f"  bitstream size={bs_size}")
            if bs_size > 0:
                print(f"  bitstream hex: {' '.join(f'{x:02x}' for x in b[pos+bso:pos+fso][:32])}...")
            total_decoded += ds
            pos += fso + 10
            idx += 1
        else:
            print(f"FAIL: bad tag 0x{tag:02x} at pos={pos}")
            ok = False
            break
    print(f"total_decoded={total_decoded} exp_n={exp_n} match={total_decoded==exp_n} end_pos={pos} n={n} exact={pos==n}")
    if total_decoded != exp_n:
        print("FAIL: sum decoded_size != input len")
        ok = False
    if pos != n:
        print("FAIL: walk did not consume exactly")
        ok = False
    print(f"WALK_VERDICT={'PASS' if ok else 'FAIL'}")
    print()
    return ok

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) % 2 != 0:
        print("usage: walk_verify.py file1 N1 [file2 N2 ...]")
        sys.exit(2)
    allok = True
    for i in range(0, len(args), 2):
        ok = parse_file(args[i], int(args[i+1]))
        allok = allok and ok
    sys.exit(0 if allok else 1)
