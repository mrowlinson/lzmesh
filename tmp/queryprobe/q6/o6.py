#!/usr/bin/env python3
"""o6.py — Q6 fresh oracle harness (written fresh, no prior-rig reads).

Wall: own ctypes dlopen of /usr/lib/libcompression.dylib.
API shape from SPECFINAL S1.1/S1.2/S1.5/S1.6 (READ-ALLOW):
  selectors {0xE00,0xE01,0xE05,0xE09} as algorithm ids, NULL scratch.
Parse from S2.3/S2.5 + HUF-CENSUS-R1 method note.
"""
import ctypes
import sys

LIB = ctypes.CDLL("/usr/lib/libcompression.dylib")
for _fn in ("compression_encode_buffer", "compression_decode_buffer"):
    _f = getattr(LIB, _fn)
    _f.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p,
                   ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
    _f.restype = ctypes.c_size_t

SEL = {"e00": 0xE00, "e01": 0xE01, "e05": 0xE05, "e09": 0xE09}
NDEC = [0]  # oracle decode counter (budget <=6000)
NENC = [0]
CRASH = [0]

DEC_CAP = 128 * 1024


def enc(src: bytes, sel: str) -> bytes:
    """Oracle encode. Returns blob (may be b'' on reject/err)."""
    NENC[0] += 1
    n = len(src)
    cap = max(1024, n + 64)
    dst = ctypes.create_string_buffer(cap)
    sbuf = ctypes.create_string_buffer(bytes(src), n) if n else None
    r = LIB.compression_encode_buffer(dst, cap, sbuf, n, None, SEL[sel])
    if r == 0:
        return b""
    if r > cap:  # should never happen; treat as crash-note
        CRASH[0] += 1
        return b""
    return bytes(dst.raw[:r])


def dec(blob: bytes, cap: int = DEC_CAP):
    """Oracle decode. Returns (out_bytes, partial_flag) or (None, False)."""
    NDEC[0] += 1
    m = len(blob)
    dst = ctypes.create_string_buffer(cap)
    sbuf = ctypes.create_string_buffer(bytes(blob), m) if m else None
    r = LIB.compression_decode_buffer(dst, cap, sbuf, m, None, SEL["e05"])
    if r == 0:
        return None, False
    partial = (r == cap)
    return bytes(dst.raw[:r]), partial


def parse(blob: bytes):
    """Container walk -> dict(blocks=[...], total, end_ok, walk_err).

    Block: {tag, ds, bo, fo, modes, m1..m4, tokc, lenc, litc, distc,
            blen, off}. Multi-block aware. Footer order per S2.5:
    modes,tokc,lenc,litc,distc (5x u16 @fo)."""
    blocks = []
    off = 0
    m = len(blob)
    err = ""
    while True:
        if off >= m:
            return {"blocks": blocks, "total": m, "end_ok": False,
                    "walk_err": "trunc-no-end"}
        tag = blob[off]
        if tag == 0xFF:
            if off + 1 != m:
                err = "trailing-past-end"
            return {"blocks": blocks, "total": m,
                    "end_ok": err == "", "walk_err": err}
        if tag == 0x00:
            if off + 5 > m:
                return {"blocks": blocks, "total": m, "end_ok": False,
                        "walk_err": "trunc-raw-hdr"}
            ds = int.from_bytes(blob[off + 1:off + 5], "little")
            blen = 1 + 4 + ds
            blocks.append({"tag": 0x00, "ds": ds, "bo": None, "fo": None,
                           "modes": None, "m1": 0, "m2": 0, "m3": 0,
                           "m4": 0, "tokc": None, "lenc": None,
                           "litc": None, "distc": None, "blen": blen,
                           "off": off})
            off += blen
        elif tag == 0x01:
            if off + 9 > m:
                return {"blocks": blocks, "total": m, "end_ok": False,
                        "walk_err": "trunc-comp-hdr"}
            ds = int.from_bytes(blob[off + 1:off + 5], "little")
            bo = int.from_bytes(blob[off + 5:off + 7], "little")
            fo = int.from_bytes(blob[off + 7:off + 9], "little")
            blen = fo + 10
            if off + blen > m:
                return {"blocks": blocks, "total": m, "end_ok": False,
                        "walk_err": "trunc-comp-body"}
            f = off + fo
            modes = int.from_bytes(blob[f:f + 2], "little")
            tokc = int.from_bytes(blob[f + 2:f + 4], "little")
            lenc = int.from_bytes(blob[f + 4:f + 6], "little")
            litc = int.from_bytes(blob[f + 6:f + 8], "little")
            distc = int.from_bytes(blob[f + 8:f + 10], "little")
            blocks.append({"tag": 0x01, "ds": ds, "bo": bo, "fo": fo,
                           "modes": modes, "m1": modes & 7,
                           "m2": (modes >> 3) & 7, "m3": (modes >> 6) & 7,
                           "m4": (modes >> 9) & 7, "tokc": tokc,
                           "lenc": lenc, "litc": litc, "distc": distc,
                           "blen": blen, "off": off})
            off += blen
        else:
            return {"blocks": blocks, "total": m, "end_ok": False,
                    "walk_err": "bad-tag-%02x" % tag}


def huf_combo(p):
    """Union of HUF substreams over COMP blocks, e.g. 'lit+tok' or ''."""
    names = []
    for b in p["blocks"]:
        if b["tag"] != 0x01:
            continue
        for k, nm in (("m1", "lit"), ("m2", "tok"), ("m3", "len"),
                      ("m4", "dist")):
            if b[k] == 2 and nm not in names:
                names.append(nm)
    return "+".join(names)


def shape1(p):
    """One-line shape: RAW n+6 / COMP modes-hex + counts (1st block)."""
    if not p["blocks"] and p["end_ok"]:
        return "END-only"
    b = p["blocks"][0]
    nb = len(p["blocks"])
    if b["tag"] == 0x00:
        return "RAW ds=%d len=%d%s" % (b["ds"], p["total"],
                                       " x%d" % nb if nb > 1 else "")
    return "COMP m=%04x tc=%d lc=%d lic=%d dc=%d bo=%d fo=%d len=%d%s" % (
        b["modes"], b["tokc"], b["lenc"], b["litc"], b["distc"], b["bo"],
        b["fo"], p["total"], " x%d" % nb if nb > 1 else "")


def rt(src: bytes, sel: str):
    """Encode + parse + decode-verify. Returns (blob, p, ok, note)."""
    blob = enc(src, sel)
    if not blob:
        return b"", None, False, "ENC-0"
    p = parse(blob)
    if p["walk_err"]:
        return blob, p, False, "WALK-" + p["walk_err"]
    out, partial = dec(blob)
    if out is None:
        if src == b"" and blob == b"\xff":
            return blob, p, True, "RT-OK-dec0"  # S1.7: dec0 = 0
        return blob, p, False, "DEC-REFUSE"
    if partial:
        return blob, p, False, "DEC-PARTIAL"
    if out != src:
        return blob, p, False, "RT-DIFF ret=%d" % len(out)
    return blob, p, True, "RT-OK"


# ---- mint helpers (all shapes minted in-q6) ----
def ucycle(u, n, base=0):
    return bytes(base + (i % u) for i in range(n))


def stats():
    return "enc=%d dec=%d crashnotes=%d" % (NENC[0], NDEC[0], CRASH[0])


if __name__ == "__main__":
    # smoke: S1.7 pins + Q4e seq pin (allowed values)
    fails = 0

    def chk(name, cond, extra=""):
        global fails
        print(("PASS " if cond else "FAIL ") + name + " " + extra)
        if not cond:
            fails += 1

    b, p, ok, note = rt(b"", "e05")
    chk("enc0", b == b"\xff" and ok, repr(b))
    b, p, ok, note = rt(b"A", "e05")
    chk("enc1", b == bytes([0, 1, 0, 0, 0, 0x41, 0xFF]) and ok, repr(b))
    seq = bytes(range(256))
    for s in ("e00", "e01", "e05", "e09"):
        b, p, ok, note = rt(seq, s)
        chk("seq256-" + s, len(b) == 262 and ok and p["blocks"][0]["tag"] == 0,
            "len=%d %s %s" % (len(b), shape1(p), note))
    # Q4a pins: e00 u2 n41 RAW47 / n42 HUF43 bo11 fo32
    for n, want in ((41, "RAW"), (42, "HUF")):
        src = ucycle(2, n)
        b, p, ok, note = rt(src, "e00")
        is_huf = huf_combo(p) != ""
        good = ok and ((want == "HUF") == is_huf)
        if want == "RAW":
            good = good and len(b) == 47 and p["blocks"][0]["tag"] == 0
        else:
            good = good and len(b) == 43
        chk("q4a-u2-n%d" % n, good,
            "len=%d %s huf=%s %s" % (len(b), shape1(p), huf_combo(p), note))
    # Q4a: u1 n22 REPEAT 23B m1=1
    b, p, ok, note = rt(ucycle(1, 22), "e00")
    b0 = p["blocks"][0]
    chk("q4a-u1-n22", ok and len(b) == 23 and b0["tag"] == 1 and
        b0["m1"] == 1, "len=%d %s %s" % (len(b), shape1(p), note))
    # Q4e texture: L5==L9 class+len on text-ish input (own minted text)
    txt = (b"the quick brown fox jumps over the lazy dog. " * 6)[:240]
    outs = {}
    for s in ("e00", "e01", "e05", "e09"):
        b, p, ok, note = rt(txt, s)
        outs[s] = (len(b), huf_combo(p), ok)
    chk("text240-l5eq9", outs["e05"][:2] == outs["e09"][:2] and
        all(v[2] for v in outs.values()), repr(outs))
    print(stats())
    sys.exit(1 if fails else 0)
