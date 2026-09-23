"""c3lib — compraw3 shared helpers. Sea + encode + block walk/parse."""
import hashlib
import os
import random
import subprocess
import struct

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3"
ENC = os.path.join(ROOT, "compraw3_enc")
TOTAL = 8192
SEA_SEED = 0xC0FFEE

def sea_bytes(seed=SEA_SEED, n=TOTAL):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))

_SEA_CACHE = {}
def sea(seed=SEA_SEED):
    if seed not in _SEA_CACHE:
        _SEA_CACHE[seed] = sea_bytes(seed)
    return _SEA_CACHE[seed]

def island_input(size, pos, kind="A", seed=SEA_SEED, total=TOTAL):
    s = bytearray(sea(seed)[:total])
    if kind == "A":
        isl = b"A" * size
    elif kind == "ZERO":
        isl = b"\x00" * size
    elif kind == "FF":
        isl = b"\xff" * size
    else:
        raise ValueError(kind)
    s[pos:pos+size] = isl
    return bytes(s)

def run_enc(data: bytes, algo="e05", tag="cell"):
    inp = os.path.join(ROOT, "logs", f"{tag}.bin")
    outp = os.path.join(ROOT, "logs", f"{tag}.lz")
    os.makedirs(os.path.join(ROOT, "logs"), exist_ok=True)
    with open(inp, "wb") as f:
        f.write(data)
    p = subprocess.run([ENC, algo, inp, outp], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"enc fail {tag}: {p.stderr}")
    # parse stdout: enc=.. dec=.. match=.. dec_scratch=.. enc_scratch=.. algo=.. in=..
    kv = {}
    for tok in p.stdout.strip().split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            kv[k] = v
    enc = b""
    if os.path.exists(outp):
        with open(outp, "rb") as f:
            enc = f.read()
    return {"kv": kv, "enc": enc, "log": p.stdout.strip(), "inp": inp, "outp": outp}

def sha8(b: bytes):
    return hashlib.sha256(b).hexdigest()[:16]

def walk(enc: bytes):
    """Return list of blocks + end pos. Each block dict."""
    pos = 0
    blocks = []
    n = len(enc)
    while True:
        if pos >= n:
            return {"blocks": blocks, "ok": False, "err": "oob", "end": pos}
        tag = enc[pos]
        if tag == 0xFF:
            return {"blocks": blocks, "ok": (pos == n - 1), "end": pos, "trailing": n - 1 - pos}
        elif tag == 0x00:
            if pos + 5 > n:
                return {"blocks": blocks, "ok": False, "err": "raw-hdr-trunc", "end": pos}
            ds = struct.unpack_from("<I", enc, pos + 1)[0]
            blocks.append({"tag": 0x00, "pos": pos, "ds": ds, "len": 5 + ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                return {"blocks": blocks, "ok": False, "err": "comp-hdr-trunc", "end": pos}
            ds = struct.unpack_from("<I", enc, pos + 1)[0]
            bo = struct.unpack_from("<H", enc, pos + 5)[0]
            fo = struct.unpack_from("<H", enc, pos + 7)[0]
            blocks.append({"tag": 0x01, "pos": pos, "ds": ds, "bo": bo, "fo": fo, "len": fo + 10})
            pos += fo + 10
        else:
            return {"blocks": blocks, "ok": False, "err": f"badtag {tag:#x}", "end": pos}

def parse_comp(enc: bytes, blk):
    pos = blk["pos"]
    bo = blk["bo"]; fo = blk["fo"]; ds = blk["ds"]
    hdr = enc[pos:pos+9]
    byr = enc[pos+9:pos+bo]
    bs = enc[pos+bo:pos+fo]
    footer = enc[pos+fo:pos+fo+10]
    flags, tc, lc, litc, dc = struct.unpack("<HHHHH", footer)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    # byte-region split in substream order (lits, toks, lens, dists)
    # RAW consumes count bytes, REPEAT consumes 1 byte if count>0 else 0
    cursor = 0
    parts = {}
    counts = [litc, tc, lc, dc]
    names = ["lits", "toks", "lens", "dists"]
    for i, nm in enumerate(names):
        c = counts[i]; m = modes[i]
        if c == 0:
            parts[nm] = b""
        elif m == 0:
            parts[nm] = byr[cursor:cursor+c]
            cursor += c
        elif m == 1:
            parts[nm] = byr[cursor:cursor+1]
            cursor += 1
        else:
            parts[nm] = b"<HUFFMAN>"
    return {
        "hdr": hdr, "byr": byr, "bs": bs, "footer": footer,
        "flags": flags, "tc": tc, "lc": lc, "litc": litc, "dc": dc,
        "modes": modes, "parts": parts, "byr_used": cursor, "byr_len": len(byr),
    }

def decode_lens(toks: bytes, lens: bytes):
    """Replay S3.9/S3.10 length decoding. Returns list per token + cursor end."""
    cur = 0
    out = []
    for t in toks:
        lit_short = (t >> 6) & 3
        new_dist = (t >> 5) & 1
        if new_dist:
            len_short = t & 0x1F
            len_limit = 31
            rep = None
        else:
            rep = (t >> 3) & 3
            len_short = t & 7
            len_limit = 7
        # lit
        if lit_short != 3:
            lit_run = lit_short
            lit_extra = None
        else:
            if cur >= len(lens):
                out.append({"tok": t, "err": "lens-oob-lit"})
                break
            e = lens[cur]; cur += 1
            if e == 255:
                if cur + 4 > len(lens):
                    out.append({"tok": t, "err": "lens-oob-lit32"})
                    break
                e = struct.unpack_from("<I", lens, cur)[0]; cur += 4
            lit_run = 3 + e
            lit_extra = e
        # len
        if len_short != len_limit:
            mcode = len_short
            mextra = None
        else:
            if cur >= len(lens):
                out.append({"tok": t, "err": "lens-oob-len"})
                break
            e = lens[cur]; cur += 1
            if e == 255:
                if cur + 4 > len(lens):
                    out.append({"tok": t, "err": "lens-oob-len32"})
                    break
                e = struct.unpack_from("<I", lens, cur)[0]; cur += 4
            mcode = len_limit + e
            mextra = e
        out.append({"tok": t, "lit_short": lit_short, "new_dist": new_dist, "rep": rep,
                    "len_short": len_short, "lit_run": lit_run, "lit_extra": lit_extra,
                    "mcode": mcode, "mlen": mcode + 2, "mextra": mextra})
    return out, cur

def hexs(b: bytes, n=32):
    return " ".join(f"{x:02x}" for x in b[:n])
