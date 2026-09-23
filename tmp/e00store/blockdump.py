#!/usr/bin/env python3
"""blockdump: own parser for own E00 outputs. container walk + footer + token parse.
usage: python3 blockdump.py <enc.bin> [expected_input_len]
prints blocks, footer modes, token verdict. exit 0 if walk exact, 2 otherwise.
container per own derivation: tag 00 raw(5+u32), 01 compressed(foot_off+10), FF end.
"""
import struct, sys, os

MODE = {0: "RAW", 1: "REPEAT", 2: "HUFFMAN"}

def parse_token(tok):
    lit_short = (tok >> 6) & 3
    new_dist = (tok >> 5) & 1
    if new_dist:
        len_short = tok & 0x1F
        return {"tok": tok, "lit": lit_short, "new_dist": 1, "len_short": len_short,
                "len_limit": 31, "esc": len_short == 31, "lit_esc": lit_short == 3}
    else:
        rep = (tok >> 3) & 3
        ls = tok & 7
        return {"tok": tok, "lit": lit_short, "new_dist": 0, "rep": rep, "len_short": ls,
                "len_limit": 7, "esc": ls == 7, "lit_esc": lit_short == 3}

def dump(path, exp_len=None):
    b = open(path, "rb").read()
    n = len(b)
    print(f"FILE {os.path.basename(path)} bytes={n}")
    pos = 0
    bi = 0
    total_dec = 0
    any_match_token = False  # any token with match_length>2 OR new_dist==1 OR rep use beyond terminator
    any_compressed = False
    blocks = []
    while True:
        if pos >= n:
            print("WALK-FAIL: ran off end, no FF")
            return False
        tag = b[pos]
        if tag == 0xFF:
            if pos != n - 1:
                print(f"WALK-FAIL: FF at {pos} but file len {n} (trailing {n-1-pos})")
                return False
            print(f"  END at {pos}")
            break
        if tag == 0x00:
            if pos + 5 > n:
                print("WALK-FAIL: raw header truncated"); return False
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            total = 5 + ds
            if pos + total > n:
                print(f"WALK-FAIL: raw block {bi} ds={ds} overruns"); return False
            print(f"  blk{bi} RAW off={pos} decoded_size={ds} total={total}")
            total_dec += ds
            blocks.append(("raw", ds))
            pos += total
            bi += 1
        elif tag == 0x01:
            any_compressed = True
            if pos + 9 > n:
                print("WALK-FAIL: comp header truncated"); return False
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            bo = struct.unpack_from("<H", b, pos + 5)[0]
            fo = struct.unpack_from("<H", b, pos + 7)[0]
            total = fo + 10
            if pos + total > n:
                print(f"WALK-FAIL: comp block {bi} fo={fo} total={total} overruns (pos={pos} n={n})")
                return False
            fpos = pos + fo
            flags, tc, lc, litc, dc = struct.unpack_from("<HHHHH", b, fpos)
            m = [(flags >> (3 * i)) & 7 for i in range(4)]
            mnames = [MODE.get(x, f"RSV{x}") for x in m]
            br_size = bo - 9
            bs_size = fo - bo
            idxbits = (b[pos + fo - 1] >> 3) if bs_size > 0 else None
            print(f"  blk{bi} COMP off={pos} decoded_size={ds} bit_off={bo} foot_off={fo} total={total}")
            print(f"    footer flags=0x{flags:04x} modes=[lit:{mnames[0]},tok:{mnames[1]},len:{mnames[2]},dist:{mnames[3]}] "
                  f"tok={tc} len={lc} lit={litc} dist={dc}")
            print(f"    byte_region={br_size} bitstream={bs_size}" + (f" index_bits={idxbits}" if idxbits is not None else " (empty)"))
            # byte-region cursor sim for RAW/REPEAT substreams
            br = b[pos + 9: pos + bo]
            cur = 0
            counts = [litc, tc, lc, dc]
            toks_bytes = None
            ok_cur = True
            for si in range(4):
                need = 0
                if m[si] == 0:
                    need = counts[si]
                elif m[si] == 1:
                    need = 1 if counts[si] > 0 else 0
                else:
                    need = 0
                if cur + need > len(br):
                    print(f"    CURSOR-OVERFLOW sub{si} need={need} cur={cur} brlen={len(br)}")
                    ok_cur = False
                    break
                if si == 1 and m[si] in (0, 1):
                    toks_bytes = br[cur:cur + need]
                    if m[si] == 1 and counts[si] > 0:
                        toks_bytes = bytes([br[cur]]) * counts[si]
                cur += need
            if toks_bytes is not None and ok_cur:
                print(f"    tokens: mode={mnames[1]} count={tc} bytes=" + " ".join(f"{x:02x}" for x in toks_bytes[:32]) + ("..." if len(toks_bytes) > 32 else ""))
                # classify each token
                n_new = sum(1 for t in toks_bytes if (t >> 5) & 1)
                # match_length>2 test needs escapes; without length_bytes decode, use short-field lower bound:
                # len_short>0 (new_dist) or >0 (rep) => match>=3 regardless of escapes. len_short==0 => len 2 (terminator shape).
                GT2 = 0
                for t in toks_bytes:
                    p = parse_token(t)
                    if p["len_short"] > 0:
                        GT2 += 1
                # terminator shape: rep0 len_short==0 (tok 0x00..0x03 w/ lit<=3)? last token check
                last = parse_token(toks_bytes[-1]) if toks_bytes else None
                print(f"    token-stats: new_dist={n_new}/{len(toks_bytes)} len_short>0(match>=3)={GT2}/{len(toks_bytes)} last={last}")
                if GT2 > 0 or n_new > 0:
                    any_match_token = True
                    print("    MATCH-VERDICT: MATCH TOKENS PRESENT")
                else:
                    print("    MATCH-VERDICT: no match>2, no new_dist (literals-only + len2 terminators)")
            elif m[1] == 2:
                print("    tokens: HUFFMAN mode -> full bitstream decode needed (OPEN if reached)")
            else:
                print("    tokens: unavailable (cursor fail or empty)")
            total_dec += ds
            blocks.append(("comp", ds))
            pos += total
            bi += 1
        else:
            print(f"WALK-FAIL: bad tag 0x{tag:02x} at {pos}")
            return False
    exact = (pos == n - 1)
    sumok = (exp_len is None) or (total_dec == exp_len)
    print(f"SUM decoded={total_dec}" + (f" expected={exp_len} {'OK' if sumok else 'MISMATCH'}") + f" blocks={bi} compressed_any={any_compressed} match_any={any_match_token} walk_exact={exact}")
    return exact and sumok

if __name__ == "__main__":
    exp = int(sys.argv[2]) if len(sys.argv) > 2 else None
    ok = dump(sys.argv[1], exp)
    sys.exit(0 if ok else 2)
