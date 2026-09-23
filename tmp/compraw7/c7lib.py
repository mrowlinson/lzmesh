"""c7lib.py — compraw7 helpers, own code. Terse."""
import hashlib
import os
import random
import struct
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "compraw7_enc")
WORK = os.path.join(HERE, "work")

TOTAL = 8192
P = 2000

def gen_sea(seed, n=TOTAL):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))

def gen_input(seed, S, p=P, total=TOTAL, island_byte=0x41):
    sea = bytearray(gen_sea(seed, total))
    for i in range(p, p + S):
        sea[i] = island_byte
    return bytes(sea)

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()

def run_enc(algo_hex, in_path, out_path):
    """Run harness. Returns dict parsed from stdout."""
    p = subprocess.run([ENC, algo_hex, in_path, out_path],
                       capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        raise RuntimeError(f"harness rc={p.returncode} err={p.stderr[:500]}")
    out = p.stdout.strip()
    d = {}
    for tok in out.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            d[k] = v
    d["enc"] = int(d["enc"]); d["dec"] = int(d["dec"])
    d["match"] = int(d["match"]); d["in"] = int(d["in"])
    d["dec_scratch"] = int(d["dec_scratch"]); d["enc_scratch"] = int(d["enc_scratch"])
    d["raw_stdout"] = out
    d["algo"] = algo_hex
    return d

def block_walk(buf):
    """Returns (blocks, raw_sum, walk_ok, tags). tags list of block tags."""
    pos = 0
    n = len(buf)
    blocks = 0
    raw_sum = 0
    tags = []
    while True:
        if pos >= n:
            return (blocks, raw_sum, False, tags)
        tag = buf[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return (blocks, raw_sum, False, tags)
            return (blocks, raw_sum, True, tags)
        elif tag == 0x00:
            if pos + 5 > n:
                return (blocks, raw_sum, False, tags)
            rs = struct.unpack_from("<I", buf, pos + 1)[0]
            tags.append(0x00)
            blocks += 1
            raw_sum += rs
            pos += 5 + rs
        elif tag == 0x01:
            if pos + 9 > n:
                return (blocks, raw_sum, False, tags)
            ds = struct.unpack_from("<I", buf, pos + 1)[0]
            fo = struct.unpack_from("<H", buf, pos + 7)[0]
            tags.append(0x01)
            blocks += 1
            raw_sum += ds
            pos += fo + 10
        else:
            return (blocks, raw_sum, False, tags)

def parse_comp_footer(buf):
    """Single-block COMP assumed at pos0. Returns dict or None."""
    if len(buf) < 9 or buf[0] != 0x01:
        return None
    ds = struct.unpack_from("<I", buf, 1)[0]
    bo = struct.unpack_from("<H", buf, 5)[0]
    fo = struct.unpack_from("<H", buf, 7)[0]
    if fo + 10 > len(buf):
        return None
    flags, tc, lc, litc, dc = struct.unpack_from("<HHHHH", buf, fo)
    modes = [(flags >> 0) & 7, (flags >> 3) & 7, (flags >> 6) & 7, (flags >> 9) & 7]
    return {
        "decoded_size": ds, "bitstream_offset": bo, "footer_offset": fo,
        "flags": flags, "modes": modes,
        "token_count": tc, "length_count": lc,
        "literal_count": litc, "distance_count": dc,
        "byte_region_len": bo - 9, "bitstream_len": fo - bo,
    }

def scan_3mers(buf, island_end=None):
    """All 3-mers cnt==2 with ml/backext/4th bytes. Returns list of dicts.
    ml = forward match length (>=3). backext = backward extension length.
    """
    n = len(buf)
    posmap = {}
    for i in range(n - 2):
        k = bytes(buf[i:i+3])
        if k in posmap:
            posmap[k].append(i)
        else:
            posmap[k] = [i]
    out = []
    for k, lst in posmap.items():
        if len(lst) != 2:
            continue
        src, dst = lst[0], lst[1]
        # forward match length
        ml = 3
        while src + ml < n and dst + ml < n and buf[src+ml] == buf[dst+ml]:
            ml += 1
        # 4th bytes (None if at end)
        b4s = buf[src+3] if src + 3 < n else None
        b4d = buf[dst+3] if dst + 3 < n else None
        # backext
        be = 0
        while src - 1 - be >= 0 and dst - 1 - be >= 0 and buf[src-1-be] == buf[dst-1-be]:
            be += 1
        bb_s = buf[src-1] if src - 1 >= 0 else None
        bb_d = buf[dst-1] if dst - 1 >= 0 else None
        dist = dst - src
        out.append({
            "mer": k.hex(), "src": src, "dst": dst, "dist": dist,
            "ml": ml, "b4s": b4s, "b4d": b4d,
            "backext": be, "bbs": bb_s, "bbd": bb_d,
        })
    out.sort(key=lambda d: d["dst"])
    return out

def classify_pair(pr, p, island_end):
    """Positional classes. Returns set of labels."""
    s, d = pr["src"], pr["dst"]
    labels = set()
    # dst downstream of island_end?
    if d >= island_end:
        labels.add("dst_down")
    else:
        labels.add("dst_notdown")
    if s >= island_end and d >= island_end:
        labels.add("both_down")
    if d < p:
        labels.add("dst_up")
    if s < p and d >= island_end:
        labels.add("straddle")
    if s < p and d < p:
        labels.add("both_up")
    return labels

def lit1_of(pr, island_end):
    return pr["dst"] - island_end
