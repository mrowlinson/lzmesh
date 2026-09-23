#!/usr/bin/env python3
# cells.py — hand crafters + naive replay. Spec Part A only (S2/S3/S4).
# usage: python3 cells.py selftest | <u1|u2|u3|u5|u4gen> ...
import hashlib, struct, subprocess, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DYLIB = "/usr/lib/libcompression.dylib"
DEC = os.path.join(HERE, "copydec")

def sha(b): return hashlib.sha256(b).hexdigest()

# --- S3.11 distance ---
def dist_encode(d):
    v = d + 7
    sb = v.bit_length() - 1 - 3
    assert sb >= 0, d
    low3 = v & 7
    sfx = ((v >> 3) & ((1 << sb) - 1)) if sb else 0
    return (sb << 3) | low3, sb, sfx

def dist_decode(sym, sfx):
    sb, low3 = sym >> 3, sym & 7
    return (8 << sb) + low3 + 8 * sfx - 7

# --- S3.10 escape: value>=escape -> short=escape + cursor bytes ---
def esc(value, escape):
    if value < escape: return value, b""
    e = value - escape
    if e < 255: return escape, bytes([e])
    return escape, bytes([0xFF]) + struct.pack("<I", e)

# --- S3.9 token ---
def tok(lit_run, match_len, new_dist, rep=0):
    code = match_len - 2
    assert code >= 0
    ls, b1 = esc(lit_run, 3)
    if new_dist:
        ms, b2 = esc(code, 31)
        return (ls << 6) | (1 << 5) | ms, b1 + b2
    ms, b2 = esc(code, 7)
    return (ls << 6) | (rep << 3) | ms, b1 + b2

# --- S3.12 MTF + S4.1/S4.4 replay. raises on violation. ---
def replay(literals, tokbytes, lenbytes, dsyms, sfxs, start_len, recent, prefix=b""):
    lit = bytes(literals); lb = bytes(lenbytes)
    assert len(prefix) == start_len, (len(prefix), start_len)
    buf = bytearray(prefix)  # full window; block output appended
    out = buf  # alias; block-local length = len(buf)-start_len
    li = bi = di = 0
    base = start_len
    if base == 0:
        assert len(lit) >= 1, "S4.1.b"
        buf.append(lit[0]); li = 1
    r = list(recent)
    for t in tokbytes:
        ls, new = (t >> 6) & 3, (t >> 5) & 1
        if new: ms, lim = t & 0x1F, 31
        else: rep, ms, lim = (t >> 3) & 3, t & 7, 7
        if ls != 3: lrun = ls
        else:
            assert bi < len(lb), "C16 lit"
            e = lb[bi]; bi += 1
            if e == 255:
                assert bi + 4 <= len(lb), "S3.10.a"
                e = struct.unpack_from("<I", lb, bi)[0]; bi += 4
            lrun = 3 + e
        assert li + lrun <= len(lit), "C15"
        out += lit[li:li + lrun]; li += lrun
        if ms != lim: code = ms
        else:
            assert bi < len(lb), "C16 len"
            e = lb[bi]; bi += 1
            if e == 255:
                assert bi + 4 <= len(lb), "S3.10.a"
                e = struct.unpack_from("<I", lb, bi)[0]; bi += 4
            code = lim + e
        mlen = code + 2
        if new:
            assert di < len(dsyms), "C14"
            d = dist_decode(dsyms[di], sfxs[di]); di += 1; sel = 4
        else:
            d = r[rep]; sel = rep
        assert 1 <= d <= len(buf), f"C13 d={d} w={len(buf)}"
        for _ in range(mlen): buf.append(buf[len(buf) - d])  # S4.4.a fwd byte-by-byte
        for j in range(min(sel, 3), 0, -1): r[j] = r[j - 1]
        r[0] = d
    return bytes(buf[start_len:]), li, bi, di, r

# --- S2.3 block, empty bitstream (bo==fo), all-RAW flags=0 ---
def block_plain(literals, toks, dsyms, ds):
    lit = bytes(literals); tb = bytes(t for t, _ in toks)
    lb = b"".join(x[1] for x in toks); db = bytes(dsyms)
    br = lit + tb + lb + db
    bo = fo = 9 + len(br)
    assert fo < ds, f"C6 fo={fo} ds={ds}"
    hdr = b"\x01" + struct.pack("<IHH", ds, bo, fo)
    ftr = struct.pack("<HHHHH", 0, len(tb), len(lb), len(lit), len(db))
    return hdr + br + ftr

# --- block with suffix-lane bitstream (U2). dc>=1, lane i%8. ---
def block_sfx(literals, toks, dsyms, sfxlist, ds):
    lit = bytes(literals); tb = bytes(t for t, _ in toks)
    lb = b"".join(x[1] for x in toks); db = bytes(dsyms)
    assert len(dsyms) == len(sfxlist)
    # pack suffix bits per lane, LSB-first, via per-lane int
    acc = [0] * 8; nb = [0] * 8
    for i, (sb, sv) in enumerate(sfxlist):
        acc[i % 8] |= (sv << nb[i % 8]); nb[i % 8] += sb
    lanes = [acc[i].to_bytes((nb[i] + 7) // 8, "little") if nb[i] else b"" for i in range(8)]
    maxlane = max(len(l) for l in lanes)
    assert maxlane >= 1
    ib = maxlane.bit_length()
    assert 1 <= ib <= 23
    isz = max(4, (7 * ib + 12) // 8)
    v = 0
    for i in range(7): v |= len(lanes[i]) << (i * ib)
    idx = bytearray(v.to_bytes(isz, "little"))
    idx[-1] |= ib << 3
    region = b"".join(lanes) + bytes(idx)
    assert len(region) > isz  # S3.3.b
    br = lit + tb + lb + db
    bo = 9 + len(br); fo = bo + len(region)
    assert fo < ds, f"C6 fo={fo} ds={ds}"
    hdr = b"\x01" + struct.pack("<IHH", ds, bo, fo)
    ftr = struct.pack("<HHHHH", 0, len(tb), len(lb), len(lit), len(db))
    return hdr + br + region + ftr, {"ib": ib, "isz": isz, "lanes": [len(l) for l in lanes]}

def raw_block(data):
    data = bytes(data)
    assert 1 <= len(data)
    return b"\x00" + struct.pack("<I", len(data)) + data

# --- harness runners ---
def run_dec(stream, cap, tag):
    os.makedirs(os.path.join(HERE, "vec"), exist_ok=True)
    si = os.path.join(HERE, "vec", f"{tag}.in"); so = os.path.join(HERE, "vec", f"{tag}.out")
    open(si, "wb").write(bytes(stream))
    p = subprocess.run([DEC, DYLIB, "dec", si, str(cap), so],
                       capture_output=True, text=True, timeout=120)
    assert p.returncode == 0, f"harness fail {tag}: {p.stderr}"
    ret = int([l for l in p.stdout.split() if l.startswith("ret=")][0].split("=")[1])
    out = open(so, "rb").read() if ret > 0 and cap > 0 else b""
    return ret, out

def run_enc(data, sel, tag):
    os.makedirs(os.path.join(HERE, "vec"), exist_ok=True)
    si = os.path.join(HERE, "vec", f"{tag}.raw"); so = os.path.join(HERE, "vec", f"{tag}.enc")
    open(si, "wb").write(bytes(data))
    p = subprocess.run([DEC, DYLIB, "enc", si, f"{sel:x}", so],
                       capture_output=True, text=True, timeout=300)
    assert p.returncode == 0, f"harness fail {tag}: {p.stderr}"
    ret = int([l for l in p.stdout.split() if l.startswith("ret=")][0].split("=")[1])
    return ret, (open(so, "rb").read() if ret > 0 else b"")

# --- S2.8 walk + S2.5 footer parse (for U4 mode census) ---
def walk(stream):
    s = bytes(stream); pos = 0; blocks = []
    while True:
        assert pos < len(s), "no END"
        tag = s[pos]
        if tag == 0xFF:
            assert pos == len(s) - 1, "trailing bytes"
            return blocks
        if tag == 0x00:
            ds = struct.unpack_from("<I", s, pos + 1)[0]
            blocks.append(("raw", ds, None)); pos += 5 + ds
        elif tag == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", s, pos + 1)
            f = struct.unpack_from("<HHHHH", s, pos + fo)
            blocks.append(("comp", ds, {"bo": bo, "fo": fo, "flags": f[0],
                                        "tc": f[1], "lc": f[2], "lic": f[3], "dc": f[4]}))
            pos += fo + 10
        else: raise AssertionError(f"bad tag {tag:#x} @{pos}")

def modes_of(flags):
    return [(flags >> (3 * i)) & 7 for i in range(4)]  # lit,tok,len,dist
