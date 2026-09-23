#!/usr/bin/env python3
"""own framing + lane-index walk + suffix accounting (from scratch, S2/S3.3/S3.11 allowed)."""
import struct, sys, os

def u16(b): return b[0] | (b[1] << 8)
def u32(b): return b[0] | (b[1] << 8) | (b[2] << 16) | (b[3] << 24)

def walk(src):
    """S2.8 walk. Returns (blocks, end_pos, ok, reason). blocks: list of dicts."""
    pos, blocks = 0, []
    n = len(src)
    while True:
        if pos >= n:
            return blocks, pos, False, "ran-out-no-END"
        tag = src[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, pos, False, f"END-not-final pos={pos} n={n}"
            return blocks, pos, True, "ok"
        elif tag == 0x00:
            if pos + 5 > n: return blocks, pos, False, "trunc-raw-hdr"
            ds = u32(src[pos+1:pos+5])
            blocks.append({"tag": 0, "pos": pos, "len": 5 + ds, "ds": ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return blocks, pos, False, "trunc-comp-hdr"
            ds = u32(src[pos+1:pos+5])
            bso = u16(src[pos+5:pos+7])
            fso = u16(src[pos+7:pos+9])
            blocks.append({"tag": 1, "pos": pos, "len": fso + 10, "ds": ds, "bso": bso, "fso": fso})
            pos += fso + 10
        else:
            return blocks, pos, False, f"bad-tag {tag:#x} at {pos}"

def parse_comp(src, blk):
    """Parse compressed block interior. Returns dict with footer, modes, regions, lanes."""
    pos = blk["pos"]; ds = blk["ds"]; bso = blk["bso"]; fso = blk["fso"]
    n = len(src)
    out = {"pos": pos, "ds": ds, "bso": bso, "fso": fso, "errors": []}
    # C1-C7 (S2.4) — remaining from block start to end of input buffer
    remaining = n - pos
    if remaining < 9: out["errors"].append("C1")
    if ds == 0: out["errors"].append("C2")
    if ds > 0x7FFFFFFF: out["errors"].append("C3")
    if bso < 9: out["errors"].append("C4")
    if bso > fso: out["errors"].append("C5")
    if not (fso < ds): out["errors"].append("C6")
    if not (fso + 10 < remaining): out["errors"].append("C7")
    if pos + fso + 10 > n:
        out["errors"].append("trunc-block")
        return out
    # footer at pos+fso
    f = pos + fso
    flags = u16(src[f:f+2]); tokc = u16(src[f+2:f+4]); lenc = u16(src[f+4:f+6])
    litc = u16(src[f+6:f+8]); disc = u16(src[f+8:f+10])
    out.update({"flags": flags, "tokc": tokc, "lenc": lenc, "litc": litc, "disc": disc,
                "mode_lit": flags & 7, "mode_tok": (flags >> 3) & 7,
                "mode_len": (flags >> 6) & 7, "mode_dis": (flags >> 9) & 7,
                "resv": (flags >> 12) & 15})
    # C8-C12
    if tokc == 0: out["errors"].append("C8")
    if tokc > ds: out["errors"].append("C9")
    if lenc > ds: out["errors"].append("C10")
    if litc > ds: out["errors"].append("C11")
    if disc > tokc: out["errors"].append("C12")
    # byte region + bitstream region
    br = bytes(src[pos+9:pos+bso])
    bs = bytes(src[pos+bso:pos+fso])
    out["br_len"] = len(br); out["bs_len"] = len(bs)
    # byte-region cursor prediction (S3.2.a): order lit,tok,len,dist; RAW=count, REPEAT=1 if count>0 else 0, HUFF=0
    def cons(mode, count):
        if mode == 0: return count
        if mode == 1: return 1 if count > 0 else 0
        if mode == 2: return 0
        return None
    cl = cons(out["mode_lit"], litc); ct = cons(out["mode_tok"], tokc)
    cn = cons(out["mode_len"], lenc); cd = cons(out["mode_dis"], disc)
    out["pred_br"] = None if None in (cl, ct, cn, cd) else cl + ct + cn + cd
    # extract byte-region payloads in order (for RAW/REPEAT symbols)
    cur = 0
    pays = {}
    for name, mode, cnt in (("lit", out["mode_lit"], litc), ("tok", out["mode_tok"], tokc),
                            ("len", out["mode_len"], lenc), ("dis", out["mode_dis"], disc)):
        if mode == 0:
            pays[name] = br[cur:cur+cnt] if cur + cnt <= len(br) else None
            cur += cnt
        elif mode == 1:
            if cnt == 0:
                pays[name] = b""
            else:
                pays[name] = br[cur:cur+1] if cur + 1 <= len(br) else None
                cur += 1
        else:
            pays[name] = None  # HUFFMAN, in lanes
    out["pays"] = pays; out["br_cons"] = cur
    # lane index (S3.3)
    if len(bs) == 0:
        out["lanes"] = None; out["index_bits"] = None; out["index_size"] = 0; out["payload_size"] = 0
    else:
        ib = bs[-1] >> 3
        out["index_bits"] = ib
        isize = max(4, (7 * ib + 12) // 8)
        out["index_size"] = isize
        out["payload_size"] = len(bs) - isize
        if not (1 <= ib <= 23):
            out["errors"].append(f"index_bits-range {ib}")
        if not (len(bs) > isize):
            out["errors"].append("region>index")
        else:
            # read 7 fields LSB-first contiguous at bit i*ib
            # S3.3.f u32le loads may extend into footer; read from ext (bs+footer)
            ext = bytes(src[pos+bso:pos+fso+10])
            lens = []
            for i in range(7):
                bit = i * ib
                byte = out["payload_size"] + bit // 8
                sh = bit % 8
                # need u32le at byte (S3.3.f)
                if byte + 4 > len(ext):
                    out["errors"].append(f"idx-load-oob lane{i}")
                    lens.append(None)
                else:
                    w = u32(ext[byte:byte+4])
                    v = (w >> sh) & ((1 << ib) - 1) if ib else 0
                    lens.append(v)
            if all(v is not None for v in lens):
                s = sum(lens)
                lane7 = out["payload_size"] - s
                lens.append(lane7)
                out["lane_lens"] = lens
                # checks S3.3.d: every lane start <= payload
                st = 0
                for i in range(8):
                    if st > out["payload_size"]:
                        out["errors"].append(f"lane{i}-start-oob")
                    st += lens[i]
                if lane7 < 0:
                    out["errors"].append("lane7-neg")
                # split payloads
                pay = bs[:out["payload_size"]]
                off = 0
                lps = []
                for i in range(8):
                    lps.append(bytes(pay[off:off+lens[i]]))
                    off += lens[i]
                out["lane_payloads"] = lps
                out["lane_starts"] = [sum(lens[:i]) for i in range(8)]
    return out

def sb_low(sym):
    return sym >> 3, sym & 7

def dist_from_sym_suffix(sym, suffix):
    sb, low = sb_low(sym)
    return (8 << sb) + low + 8 * suffix - 7

def suffix_of_d(d):
    v = d + 7
    sb = v.bit_length() - 1 - 3
    low = v & 7
    suffix = (v >> 3) & ((1 << sb) - 1) if sb else 0
    sym = (sb << 3) | low
    return sb, low, suffix, sym

def lane_bits_le(payload):
    """Return bit list LSB-first across bytes (bit0 = byte0 bit0)."""
    bits = []
    for b in payload:
        for k in range(8):
            bits.append((b >> k) & 1)
    return bits

if __name__ == "__main__":
    import glob
    for p in sorted(glob.glob("enc_*.bin")):
        src = open(p, "rb").read()
        blocks, epos, ok, reason = walk(src)
        print(f"{p}: walk_ok={ok} reason={reason} nblk={len(blocks)} end={epos} n={len(src)}")
        for b in blocks:
            if b["tag"] == 1:
                c = parse_comp(src, b)
                print(f"  blk@{b['pos']} ds={c['ds']} bso={c['bso']} fso={c['fso']} flags={c['flags']:#06x} modes={c['mode_lit']},{c['mode_tok']},{c['mode_len']},{c['mode_dis']} tok={c['tokc']} len={c['lenc']} lit={c['litc']} dis={c['disc']} br={c['br_len']} pred={c['pred_br']} cons={c['br_cons']} bs={c['bs_len']} ib={c.get('index_bits')} isz={c.get('index_size')} pay={c.get('payload_size')} lanes={c.get('lane_lens')} err={c['errors']}")
