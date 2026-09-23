#!/usr/bin/env python3
"""econparse — S2 walk + footer + byteregion + lane-index + dist-reconstruct.
RAW/REPEAT bytes extracted; HUFFMAN counts only. Suffix values only when no HUF.
Usage: econparse.py <file.lz>  (prints blocks; exit 0)
"""
import struct, sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def parse_lane_index(region, tail=b""):
    """region = bitstream bytes; tail = following bytes (footer+rest) for S3.3.f 4B loads.
    Loads may overread region end into tail (whole-buffer lookahead, cf S3.4.a)."""
    if len(region) == 0:
        return None
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        return {"err": f"index_bits {ib} out of range", "ib": ib, "rsz": len(region)}
    isz = max(4, (7*ib+12)//8)
    if len(region) <= isz:
        return {"err": "region<=isz", "ib": ib, "isz": isz, "rsz": len(region)}
    psz = len(region) - isz
    full = bytes(region) + bytes(tail)
    ll = []
    for i in range(7):
        bit = i*ib
        byte = psz + bit//8
        if byte+4 > len(full):
            return {"err": f"lane{i} load OOB(full)", "ib": ib, "isz": isz, "psz": psz}
        w = struct.unpack_from('<I', full, byte)[0]
        v = (w >> (bit % 8)) & ((1 << ib)-1)
        ll.append(v)
    s = sum(ll)
    l7 = psz - s
    ll.append(l7)
    return {"ib": ib, "isz": isz, "psz": psz, "rsz": len(region), "ll": ll}

def read_lane_bits(lane_bytes, bit_off, nbits):
    """LSB-first read of nbits at bit_off from lane byte array. Returns int or None if OOB."""
    v = 0
    for i in range(nbits):
        b = bit_off + i
        by, bi = b//8, b%8
        if by >= len(lane_bytes):
            return None
        bit = (lane_bytes[by] >> bi) & 1
        v |= (bit << i)
    return v

def parse_one(path):
    b = open(path,'rb').read()
    n = len(b)
    pos = 0
    blocks = []
    bi = 0
    while True:
        if pos >= n:
            return blocks, "trunc: no END"
        tag = b[pos]
        if tag == 0xFF:
            if pos != n-1:
                return blocks, f"END at {pos} but len {n} trailing {n-1-pos}"
            blocks.append({"i": bi, "tag": 0xFF, "off": pos})
            break
        elif tag == 0x00:
            if pos+5 > n: return blocks, "trunc raw hdr"
            ds = u32(b, pos+1)
            blocks.append({"i": bi, "tag": 0, "off": pos, "ds": ds, "len": 5+ds})
            pos += 5+ds
        elif tag == 0x01:
            if pos+9 > n: return blocks, "trunc comp hdr"
            ds = u32(b, pos+1); bo = u16(b, pos+5); fo = u16(b, pos+7)
            rec = {"i": bi, "tag": 1, "off": pos, "ds": ds, "bo": bo, "fo": fo, "len": fo+10}
            fpos = pos+fo
            if fpos+10 > n:
                rec["err"] = "trunc footer"; blocks.append(rec); return blocks, "trunc footer"
            flags = u16(b, fpos); tc = u16(b, fpos+2); lc = u16(b, fpos+4)
            litc = u16(b, fpos+6); dc = u16(b, fpos+8)
            modes = [(flags>>(3*k))&7 for k in range(4)]
            rec.update({"flags": flags, "tc": tc, "lc": lc, "litc": litc, "dc": dc, "modes": modes})
            # byteregion
            br_start = pos+9; br_end = pos+bo
            br = b[br_start:br_end]
            rec["br_len"] = len(br)
            cur = 0
            order = [("lit", litc, modes[0]), ("tok", tc, modes[1]), ("len", lc, modes[2]), ("dist", dc, modes[3])]
            payloads = {}
            ok = True
            for name, cnt, mode in order:
                if cnt == 0:
                    payloads[name] = b""
                    continue
                if mode == 0:  # RAW
                    if cur+cnt > len(br): rec.setdefault("errs", []).append(f"{name} RAW OOB"); ok=False; break
                    payloads[name] = br[cur:cur+cnt]; cur += cnt
                elif mode == 1:  # REPEAT
                    if cur+1 > len(br): rec.setdefault("errs", []).append(f"{name} REP OOB"); ok=False; break
                    payloads[name] = br[cur:cur+1]; cur += 1
                elif mode == 2:  # HUF
                    payloads[name] = None
                else:
                    rec.setdefault("errs", []).append(f"{name} badmode {mode}"); ok=False; break
            rec["br_used"] = cur
            rec["payloads"] = {k: (v.hex() if v is not None else "HUF") for k,v in payloads.items()}
            # expand tok/lit for display
            if "tok" in payloads:
                v = payloads["tok"]
                if v is None: rec["tok_bytes"] = "HUF"
                elif modes[1]==1: rec["tok_bytes"] = f"REP {v.hex()}x{tc}"
                else: rec["tok_bytes"] = v.hex()
            # bitstream region
            bs_start = pos+bo; bs_end = pos+fo
            region = b[bs_start:bs_end]
            tail = b[bs_end:bs_end+16]
            rec["region_len"] = len(region)
            if len(region)==0:
                rec["lanes"] = "EMPTY"
            else:
                li = parse_lane_index(region, tail)
                rec["lanes"] = li
                if isinstance(li, dict) and "ll" in li:
                    # slice lane payloads
                    off=0; lane_bytes=[]
                    for L in li["ll"]:
                        lane_bytes.append(region[off:off+L] if L>=0 else b"")
                        off+=L
                    rec["lane_hex"] = [x.hex() for x in lane_bytes]
                    # suffix extract only when no HUF in any substream
                    if all(m != 2 for m in modes) and dc>0 and "dist" in payloads and payloads["dist"] is not None:
                        # dist symbols: RAW => dc bytes; REPEAT => 1 byte repeated
                        if modes[3]==0: dsyms = list(payloads["dist"])
                        elif modes[3]==1: dsyms = [payloads["dist"][0]]*dc
                        else: dsyms=[]
                        # per-lane bit offsets
                        lane_off=[0]*8
                        dists=[]
                        for idx, sym in enumerate(dsyms):
                            sb=(sym>>3)&31; low3=sym&7
                            lane=idx%8
                            lb=lane_bytes[lane]
                            suf=read_lane_bits(lb, lane_off[lane], sb) if sb>0 else 0
                            if suf is None:
                                dists.append(f"sym{sym:02x} sb{sb} OOB"); break
                            lane_off[lane]+=sb
                            d=(8<<sb)+low3+8*suf-7
                            dists.append(f"{sym:02x}:sb{sb}:low{low3}:suf{suf}:d{d}")
                        rec["dist_detail"]=dists
                        rec["lane_bitoff"]=lane_off
            blocks.append(rec)
            pos += fo+10
        else:
            return blocks, f"badtag 0x{tag:02x} at {pos}"
        bi+=1
        if bi>10000:
            return blocks, "too many blocks"
    return blocks, None

def main():
    for path in sys.argv[1:]:
        print(f"== {path} ({len(open(path,'rb').read())}B)")
        blocks, err = parse_one(path)
        for r in blocks:
            if r.get("tag")==0xFF:
                print(f"  END @ {r['off']}")
                continue
            if r.get("tag")==0:
                print(f"  blk{r['i']} RAW off={r['off']} ds={r['ds']} len={r['len']}")
                continue
            print(f"  blk{r['i']} COMP off={r['off']} ds={r['ds']} bo={r['bo']} fo={r['fo']} len={r['len']}")
            print(f"    flags=0x{r['flags']:04x} modes={r['modes']} tc={r['tc']} lc={r['lc']} litc={r['litc']} dc={r['dc']}")
            print(f"    br_len={r['br_len']} used={r['br_used']} payloads={r.get('payloads')}")
            print(f"    tok={r.get('tok_bytes')}")
            if r.get("region_len")==0:
                print(f"    lanes EMPTY")
            else:
                li=r.get("lanes")
                print(f"    region={r['region_len']} lanes={li}")
                if isinstance(li,dict) and "lane_hex" in r:
                    print(f"    lane_hex={r['lane_hex']}")
                if "dist_detail" in r:
                    print(f"    dist=[{'; '.join(r['dist_detail'])}] bitoff={r.get('lane_bitoff')}")
            if r.get("errs"): print(f"    ERRS {r['errs']}")
            if r.get("err"): print(f"    ERR {r['err']}")
        if err: print(f"  WALK-ERR {err}")

if __name__=="__main__":
    main()
