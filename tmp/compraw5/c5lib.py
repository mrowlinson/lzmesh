"""c5lib — compraw5 helpers: sea/island, encode wrapper, block/token parse."""
import hashlib
import os
import random
import struct
import subprocess

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5"
ENC = os.path.join(ROOT, "compraw5_enc")
WORK = os.path.join(ROOT, "work")
os.makedirs(WORK, exist_ok=True)

TOTAL = 8192
ORIG = 0xC0FFEE
ALT = 0x1

_sea_cache = {}

def gen_sea(seed, n=TOTAL):
    if (seed, n) in _sea_cache:
        return _sea_cache[(seed, n)]
    r = random.Random(seed)
    b = bytes(r.getrandbits(8) for _ in range(n))
    _sea_cache[(seed, n)] = b
    return b

def head_hex(seed=ORIG, n=11):
    return gen_sea(seed)[:n].hex(" ")

def base_input(P, S, pre_seed=ORIG, suf_seed=ORIG):
    pre = gen_sea(pre_seed)
    suf = gen_sea(suf_seed)
    buf = bytearray(TOTAL)
    buf[0:P] = pre[0:P]
    buf[P:P+S] = b"\x41" * S
    buf[P+S:] = suf[P+S:]
    return bytes(buf)

def window_alt_input(P, S, wstart, wlen, pre_seed=ORIG, suf_seed=ORIG, alt_seed=ALT):
    buf = bytearray(base_input(P, S, pre_seed, suf_seed))
    alt = gen_sea(alt_seed)
    buf[wstart:wstart+wlen] = alt[wstart:wstart+wlen]
    return bytes(buf)

def single_alt_input(P, S, pos, alt_seed=ALT):
    return window_alt_input(P, S, pos, 1, alt_seed=alt_seed)

_cell_ctr = [0]

def encode(buf, algo=0xE05, tag="c"):
    _cell_ctr[0] += 1
    n = _cell_ctr[0]
    in_p = os.path.join(WORK, f"{tag}_{n:05d}.bin")
    out_p = os.path.join(WORK, f"{tag}_{n:05d}.lz")
    with open(in_p, "wb") as f:
        f.write(buf)
    algo_s = f"0x{algo:X}"
    p = subprocess.run([ENC, in_p, out_p, algo_s], capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        raise RuntimeError(f"enc fail rc={p.returncode} out={p.stdout} err={p.stderr}")
    # parse "enc=%zu dec=%zu match=%d enc_scratch=%zu dec_scratch=%zu algo=0x%x"
    d = {}
    for tok in p.stdout.strip().split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            if k == "algo":
                d[k] = int(v, 0)
            else:
                d[k] = int(v)
    with open(out_p, "rb") as f:
        lz = f.read()
    assert d["enc"] == len(lz), (d, len(lz))
    d["sha"] = hashlib.sha256(lz).hexdigest()
    d["sha8"] = d["sha"][:16]
    d["lz"] = lz
    d["in_p"] = in_p
    d["out_p"] = out_p
    return d

def walk(lz):
    """S2.8 walk. Returns (blocks, ok, err). blocks: list of dicts."""
    blocks = []
    pos = 0
    n = len(lz)
    while True:
        if pos >= n:
            return blocks, False, "ran-out"
        tag = lz[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, False, f"trailing {n-1-pos}"
            return blocks, True, ""
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, False, "raw-hdr-trunc"
            ds = struct.unpack_from("<I", lz, pos+1)[0]
            blocks.append({"tag": 0, "off": pos, "ds": ds, "len": 5+ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, False, "comp-hdr-trunc"
            ds = struct.unpack_from("<I", lz, pos+1)[0]
            bo = struct.unpack_from("<H", lz, pos+5)[0]
            fo = struct.unpack_from("<H", lz, pos+7)[0]
            blocks.append({"tag": 1, "off": pos, "ds": ds, "bo": bo, "fo": fo, "len": fo+10})
            pos += fo + 10
        else:
            return blocks, False, f"badtag {tag:#x} at {pos}"

def parse_comp(lz, blk):
    """Parse single COMP block at blk['off']. Returns dict with footer, modes, substreams."""
    o = blk["off"]
    ds = blk["ds"]; bo = blk["bo"]; fo = blk["fo"]
    r = {"ds": ds, "bo": bo, "fo": fo}
    byte_region = lz[o+9:o+bo]
    bitstream = lz[o+bo:o+fo]
    footer = lz[o+fo:o+fo+10]
    if len(footer) != 10:
        r["err"] = "footer-trunc"
        return r
    flags, tc, lc, lic, dc = struct.unpack("<HHHHH", footer)
    r.update({"flags": flags, "t": tc, "l": lc, "L": lic, "d": dc,
              "bitstream": bitstream, "byte_region": byte_region})
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    r["modes"] = modes  # 0 lit,1 tok,2 len,3 dist
    # byte-region cursor for RAW/REPEAT in substream order
    counts = [lic, tc, lc, dc]
    cur = 0
    subs = {}
    names = ["lit", "tok", "len", "dist"]
    for i in range(4):
        m = modes[i]; c = counts[i]; nm = names[i]
        if m == 0:  # RAW
            subs[nm] = byte_region[cur:cur+c]
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                subs[nm] = b""
            else:
                if cur >= len(byte_region):
                    subs[nm+"_err"] = "repeat-oob"
                    subs[nm] = b""
                else:
                    subs[nm] = bytes([byte_region[cur]]) * c
                    cur += 1
        elif m == 2:  # HUFFMAN in bitstream
            subs[nm] = None
        else:
            subs[nm+"_err"] = f"reserved-mode-{m}"
            subs[nm] = None
    r["subs"] = subs
    r["br_used"] = cur
    r["br_size"] = len(byte_region)
    return r

def decode_len_stream(toks, len_bytes):
    """Replay length cursor per S3.10. Returns list of (tok_idx, kind, short, escape, extra, value, consumed).
    kind: 'lit' or 'len'. Consumes len_bytes sequentially."""
    cur = 0
    out = []
    for ti, tb in enumerate(toks):
        lit_short = (tb >> 6) & 3
        new_dist = (tb >> 5) & 1
        if new_dist == 1:
            len_short = tb & 0x1F
            len_limit = 31
        else:
            len_short = tb & 7
            len_limit = 7
        # lit
        if lit_short != 3:
            out.append((ti, "lit", lit_short, 3, None, lit_short, 0))
        else:
            if cur >= len(len_bytes):
                out.append((ti, "lit", lit_short, 3, None, None, 0))
                continue
            e1 = len_bytes[cur]; cur += 1
            if e1 == 255:
                if cur + 4 > len(len_bytes):
                    out.append((ti, "lit", lit_short, 3, e1, None, 1))
                    continue
                u = struct.unpack_from("<I", len_bytes, cur)[0]; cur += 4
                out.append((ti, "lit", lit_short, 3, u, 3+u, 5))
            else:
                out.append((ti, "lit", lit_short, 3, e1, 3+e1, 1))
        # len
        if len_short != len_limit:
            out.append((ti, "len", len_short, len_limit, None, len_short, 0))
        else:
            if cur >= len(len_bytes):
                out.append((ti, "len", len_short, len_limit, None, None, 0))
                continue
            e1 = len_bytes[cur]; cur += 1
            if e1 == 255:
                if cur + 4 > len(len_bytes):
                    out.append((ti, "len", len_short, len_limit, e1, None, 1))
                    continue
                u = struct.unpack_from("<I", len_bytes, cur)[0]; cur += 4
                out.append((ti, "len", len_short, len_limit, u, len_limit+u, 5))
            else:
                out.append((ti, "len", len_short, len_limit, e1, len_limit+e1, 1))
    return out, cur

def replay_tokens(toks, len_bytes):
    """Returns per-token (lit_run, match_code, match_len, new_dist, rep) and length entries."""
    entries, used = decode_len_stream(toks, len_bytes)
    per = []
    for ti, tb in enumerate(toks):
        new_dist = (tb >> 5) & 1
        rep = ((tb >> 3) & 3) if new_dist == 0 else None
        lit_v = None; len_v = None
        for (ei, kind, short, esc, extra, val, cons) in entries:
            if ei == ti and kind == "lit":
                lit_v = val
            if ei == ti and kind == "len":
                len_v = val
        match_len = (len_v + 2) if len_v is not None else None
        per.append({"tok": tb, "lit": lit_v, "mcode": len_v, "mlen": match_len,
                    "new_dist": new_dist, "rep": rep})
    return per, entries, used

def summarize_comp(lz):
    """Walk + parse single COMP block, replay tokens. Returns dict or err."""
    blocks, ok, err = walk(lz)
    if not ok:
        return {"walk_ok": False, "walk_err": err}
    if len(blocks) != 1 or blocks[0]["tag"] != 1:
        return {"walk_ok": True, "single_comp": False, "nblocks": len(blocks),
                "tags": [b["tag"] for b in blocks]}
    pc = parse_comp(lz, blocks[0])
    pc["walk_ok"] = True
    pc["single_comp"] = True
    toks = pc["subs"].get("tok")
    lens = pc["subs"].get("len")
    if toks is not None and lens is not None:
        per, entries, used = replay_tokens(toks, lens)
        pc["replay"] = per
        pc["len_entries"] = entries
        pc["len_used"] = used
        # l0/m0 for token0
        if per:
            pc["l0"] = per[0]["lit"]
            pc["m0"] = per[0]["mlen"]
    return pc

def verdict(enc_len, n=TOTAL):
    # RAW single-block = n+6, COMP < n+6 (observed 8178..8193 for n=8192)
    if enc_len == n + 6:
        return "R"
    return "C"

def fmt_hex(b, maxn=32):
    if b is None:
        return "HUFF"
    h = b[:maxn].hex(" ")
    if len(b) > maxn:
        h += f" …({len(b)}B)"
    return h
