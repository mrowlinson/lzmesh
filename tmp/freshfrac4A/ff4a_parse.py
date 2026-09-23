#!/usr/bin/env python3
"""ff4a_parse.py — minimal LZMESH parser from 02 S2/S3 window (RAW/REPEAT + lane suffix).
No Huffman symbol decode (flags HUFFMAN as unresolved)."""
import struct, sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def walk(enc):
    """Return (blocks, ok, err). blocks: list of dicts. Walk per S2.8."""
    blocks = []
    pos = 0
    n = len(enc)
    while True:
        if pos >= n: return blocks, False, f"pos {pos} >= len {n} no END"
        tag = enc[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, False, f"END at {pos} but len {n} trailing {n-1-pos}"
            return blocks, True, ""
        elif tag == 0x00:
            if pos + 5 > n: return blocks, False, "raw header trunc"
            ds = u32(enc, pos+1)
            if ds == 0: return blocks, False, "raw ds==0"
            tot = 5 + ds
            if pos + tot > n: return blocks, False, "raw body trunc"
            blocks.append({"tag":0,"pos":pos,"ds":ds,"tot":tot})
            pos += tot
        elif tag == 0x01:
            if pos + 9 > n: return blocks, False, "comp header trunc"
            ds = u32(enc, pos+1); bo = u16(enc, pos+5); fo = u16(enc, pos+7)
            tot = fo + 10
            if pos + tot > n: return blocks, False, f"comp body trunc pos{pos} tot{tot} n{n}"
            blocks.append({"tag":1,"pos":pos,"ds":ds,"bo":bo,"fo":fo,"tot":tot})
            pos += tot
        else:
            return blocks, False, f"bad tag 0x{tag:02x} at {pos}"

def parse_comp_footer(enc, blk):
    pos = blk["pos"]; fo = blk["fo"]
    fpos = pos + fo
    flags = u16(enc, fpos); tc = u16(enc, fpos+2); lc = u16(enc, fpos+4)
    litc = u16(enc, fpos+6); dc = u16(enc, fpos+8)
    ml = flags & 7; mt = (flags >> 3) & 7; mlen = (flags >> 6) & 7; md = (flags >> 9) & 7
    return {"flags":flags,"tc":tc,"lc":lc,"litc":litc,"dc":dc,
            "ml":ml,"mt":mt,"mlen":mlen,"md":md}

def decode_lane_lens(region):
    """region: bitstream bytes. Returns (index_bits, index_size, payload, lane_lens[7], lane_starts[8]) or raises."""
    if len(region) == 0:
        raise ValueError("empty region no index")
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        raise ValueError(f"index_bits {ib} OOR")
    isize = max(4, (7*ib + 12)//8)
    if len(region) <= isize:
        raise ValueError(f"region {len(region)} <= isize {isize}")
    psz = len(region) - isize
    payload = region[:psz]
    index = region[psz:]
    # pad index to allow u32 loads (spec: load must have 4 bytes; region may end exactly)
    # we emulate by padding with zeros beyond region (safe: fields within isize bits)
    ext = bytes(index) + b"\x00\x00\x00\x00"
    lens = []
    for i in range(7):
        boff = i*ib; byte_off = boff//8; bit_in = boff % 8
        v = ext[byte_off] | (ext[byte_off+1]<<8) | (ext[byte_off+2]<<16) | (ext[byte_off+3]<<24)
        lens.append((v >> bit_in) & ((1<<ib)-1))
    starts = [0]*8
    s = 0
    for i in range(7):
        starts[i] = s; s += lens[i]
    starts[7] = s
    l7 = psz - s
    if l7 < 0:
        raise ValueError(f"lane sum {s} > payload {psz}")
    lens.append(l7)
    return ib, isize, payload, lens, starts

def read_suffixes(payload, lens, starts, sbs):
    """sbs: list sb per distance. Returns suffix list. Lanes start at bit0 (no prior Huffman)."""
    bitpos = [0]*8
    out = []
    for i, sb in enumerate(sbs):
        if sb == 0:
            out.append(0); continue
        lane = i % 8
        st = starts[lane]; ln = lens[lane]
        bp = bitpos[lane]
        # bounds check
        if (bp + sb + 7)//8 > ln and ln is not None:
            # allow over-read into later lanes? spec says lanes share region; but our payload
            # is whole payload, lane reads from st forward (not bounded to ln).
            # Only fail if past payload end.
            pass
        val = 0
        for j in range(sb):
            abit = bp + j
            byte_idx = st + abit//8
            if byte_idx >= len(payload):
                raise ValueError(f"lane {lane} suffix overrun payload {len(payload)}")
            bit = (payload[byte_idx] >> (abit % 8)) & 1
            val |= (bit << j)
        bitpos[lane] += sb
        out.append(val)
    return out

def dist_from_sym_suf(sym, suf):
    sb = (sym >> 3) & 0x1F; low3 = sym & 7
    return (8 << sb) + low3 + 8*suf - 7, sb, low3

def parse_block(enc, blk):
    """Parse one compressed block RAW/REPEAT only. Returns dict or raises."""
    pos = blk["pos"]; bo = blk["bo"]; fo = blk["fo"]
    f = parse_comp_footer(enc, blk)
    bref = enc[pos+9:pos+bo]
    region = enc[pos+bo:pos+fo]
    # byte cursor
    idx = 0
    def take_raw(count):
        nonlocal idx
        if idx + count > len(bref):
            raise ValueError(f"byteregion overrun need {count} have {len(bref)-idx}")
        v = list(bref[idx:idx+count]); idx += count; return v
    def take_repeat(count):
        nonlocal idx
        if count == 0: return []
        if idx + 1 > len(bref):
            raise ValueError("byteregion overrun repeat")
        v = bref[idx]; idx += 1; return [v]*count
    lits = toks = lensb = dsyms = None
    huff = []
    for name, mode, cnt in (("lit",f["ml"],f["litc"]),("tok",f["mt"],f["tc"]),
                            ("len",f["mlen"],f["lc"]),("dist",f["md"],f["dc"])):
        if mode == 0: v = take_raw(cnt)
        elif mode == 1: v = take_repeat(cnt)
        elif mode == 2: v = None; huff.append(name)
        else: raise ValueError(f"reserved mode {mode} for {name}")
        if name=="lit": lits=v
        elif name=="tok": toks=v
        elif name=="len": lensb=v
        else: dsyms=v
    res = {"blk":blk,"foot":f,"bref_len":len(bref),"bref_used":idx,
           "region_len":len(region),"lits":lits,"toks":toks,"lensb":lensb,
           "dsyms":dsyms,"huff":huff}
    if huff:
        return res
    # suffixes
    if f["dc"] == 0:
        res["suffixes"] = []; res["dists"] = []
        return res
    sbs = [(s>>3)&0x1F for s in dsyms]
    if all(sb==0 for sb in sbs):
        res["suffixes"] = [0]*len(dsyms)
        res["dists"] = [dist_from_sym_suf(s,0)[0] for s in dsyms]
        res["lane_info"] = None
        return res
    # need lanes
    ib, isize, payload, lens, starts = decode_lane_lens(bytes(region))
    sufs = read_suffixes(payload, lens, starts, sbs)
    dists = [dist_from_sym_suf(s,su)[0] for s,su in zip(dsyms,sufs)]
    res["suffixes"]=sufs; res["dists"]=dists
    res["lane_info"]={"ib":ib,"isize":isize,"psz":len(payload),"lens":lens,"starts":starts}
    return res

def decode_len(short, esc, lensb, cur):
    """Returns (value, new_cur)."""
    if short != esc: return short, cur
    if cur >= len(lensb): raise ValueError("length cursor overrun")
    e = lensb[cur]; cur += 1
    if e == 255:
        if cur + 4 > len(lensb): raise ValueError("u32 length overrun")
        e = lensb[cur] | (lensb[cur+1]<<8) | (lensb[cur+2]<<16) | (lensb[cur+3]<<24)
        cur += 4
    return esc + e, cur

def replay_stream(enc, blocks, parsed):
    """Full replay for RAW/REPEAT blocks. Returns (output_bytes, token_records, ok, err)."""
    out = bytearray()
    recent = [1,1,1,1]
    recs = []  # per token across stream
    for bi, blk in enumerate(blocks):
        if blk["tag"] == 0:
            data = enc[blk["pos"]+5:blk["pos"]+blk["tot"]]
            out.extend(data)
            continue
        p = parsed[bi]
        if p is None: return out, recs, False, f"block {bi} unparsed (raw?)"
        if p["huff"]:
            return out, recs, False, f"block {bi} HUFFMAN {p['huff']} unsupported"
        f = p["foot"]; lits=p["lits"]; toks=p["toks"]; lensb=p["lensb"]
        dsyms=p["dsyms"]; dists=p["dists"]; sufs=p["suffixes"]
        block_start = len(out)
        lit_cur = 0; len_cur = 0; dist_idx = 0
        # first-byte rule
        if len(out) == 0:
            if f["litc"] == 0:
                return out, recs, False, "first block litc==0"
            out.append(lits[0]); lit_cur = 1
        for ti, tok in enumerate(toks):
            lit_short = (tok>>6)&3; new = (tok>>5)&1
            if new:
                len_short = tok & 0x1F; lim = 31; rep = -1
            else:
                rep = (tok>>3)&3; len_short = tok & 7; lim = 7
            try:
                lit_run, len_cur = decode_len(lit_short, 3, lensb, len_cur)
                mcode, len_cur = decode_len(len_short, lim, lensb, len_cur)
            except ValueError as e:
                return out, recs, False, f"b{bi}t{ti} len err {e}"
            mlen = mcode + 2
            if new:
                if dist_idx >= len(dists):
                    return out, recs, False, f"b{bi}t{ti} dist exhausted"
                d = dists[dist_idx]
                dsym = dsyms[dist_idx]; suf = sufs[dist_idx]; sb=(dsym>>3)&0x1F
                sel = 4
            else:
                d = recent[rep]; dsym=None; suf=None; sb=None; sel=rep
            # checks
            if not (d != 0 and d <= len(out)):
                return out, recs, False, f"b{bi}t{ti} C13 d={d} outlen={len(out)}"
            if lit_cur + lit_run > len(lits):
                return out, recs, False, f"b{bi}t{ti} C15 lit {lit_cur}+{lit_run}>{len(lits)}"
            # emit lits
            for k in range(lit_run):
                out.append(lits[lit_cur]); lit_cur += 1
            # emit match
            for k in range(mlen):
                out.append(out[len(out)-d])
            # recent update
            for j in range(min(sel,3),0,-1):
                recent[j]=recent[j-1]
            recent[0]=d
            if new: dist_idx += 1
            recs.append({"bi":bi,"ti":ti,"tok":tok,"lit_run":lit_run,"new":new,
                         "rep":rep,"mlen":mlen,"d":d,"dsym":dsym,"sb":sb,"suf":suf,
                         "out_off":block_start})
        # end-of-block checks
        if len(out)-block_start != blk["ds"]:
            return out, recs, False, f"b{bi} C17 {len(out)-block_start}!={blk['ds']}"
        if lit_cur != f["litc"]:
            return out, recs, False, f"b{bi} C18 {lit_cur}!={f['litc']}"
        if dist_idx != f["dc"]:
            return out, recs, False, f"b{bi} C19 {dist_idx}!={f['dc']}"
        if len_cur != len(lensb):
            return out, recs, False, f"b{bi} C20 {len_cur}!={len(lensb)}"
    return bytes(out), recs, True, ""

if __name__ == "__main__":
    p = sys.argv[1]
    enc = open(p,"rb").read()
    blocks, ok, err = walk(enc)
    print(f"walk ok={ok} nblk={len(blocks)} err={err}")
    for b in blocks: print(b)
