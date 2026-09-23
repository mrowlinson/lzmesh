#!/usr/bin/env python3
"""compraw4 driver: 18 cells predict-then-verify. terse fragments."""
import hashlib
import os
import random
import struct
import subprocess
import sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw4"
ENC = os.path.join(ROOT, "compraw4_enc")
LOGS = os.path.join(ROOT, "logs")
DUMPS = os.path.join(ROOT, "dumps")
SEED = 0xC0FFEE
TOTAL = 8192
HEAD = bytes.fromhex("f5 95 9e 2c 04 1f a9 6d 30 4c c4")

CELLS = [
    # (id, pos, selhex, size, pred_v, pred_enc)
    ("A01", 2000, 0xE05, 44, "C", 8188),
    ("A02", 2000, 0xE05, 45, "C", 8187),
    ("A03", 2000, 0xE05, 49, "C", 8183),
    ("A04", 2000, 0xE05, 50, "C", 8182),
    ("A05", 2000, 0xE05, 51, "C", 8181),
    ("A06", 2000, 0xE05, 52, "C", 8180),
    ("A07", 2000, 0xE05, 55, "C", 8177),
    ("A08", 2000, 0xE05, 58, "C", 8174),
    ("A09", 2000, 0xE05, 61, "C", 8171),
    ("A10", 2000, 0xE05, 64, "C", 8168),
    ("A11", 2000, 0xE05, 70, "C", 8162),
    ("A12", 2000, 0xE05, 80, "C", 8152),
    ("B01", 3000, 0xE05, 39, "C", 8193),
    ("B02", 3000, 0xE05, 41, "C", 8191),
    ("B03", 3000, 0xE05, 47, "C", 8185),
    ("C01", 2000, 0xE00, 39, "R", 8198),
    ("C02", 2000, 0xE00, 41, "R", 8198),
    ("C03", 2000, 0xE00, 47, "R", 8198),
]

def sea_bytes():
    r = random.Random(SEED)
    return bytes(r.getrandbits(8) for _ in range(TOTAL))

def walk(buf):
    """single-block walk. returns (nblocks, ok, info)."""
    pos = 0
    n = 0
    nbytes = len(buf)
    while True:
        if pos >= nbytes:
            return (n, False, "oob")
        tag = buf[pos]
        if tag == 0xFF:
            ok = (pos == nbytes - 1)
            return (n, ok, f"end@{pos}")
        elif tag == 0x00:
            if pos + 5 > nbytes:
                return (n, False, "raw-trunc")
            ds = struct.unpack_from("<I", buf, pos + 1)[0]
            pos += 5 + ds
            n += 1
        elif tag == 0x01:
            if pos + 9 > nbytes:
                return (n, False, "comp-trunc")
            fo = struct.unpack_from("<H", buf, pos + 7)[0]
            pos += fo + 10
            n += 1
        else:
            return (n, False, f"badtag {tag:#x}@{pos}")
        if n > 8:
            return (n, False, "multi>8")

def parse_comp(buf):
    tag = buf[0]
    ds = struct.unpack_from("<I", buf, 1)[0]
    bo = struct.unpack_from("<H", buf, 5)[0]
    fo = struct.unpack_from("<H", buf, 7)[0]
    flags = struct.unpack_from("<H", buf, fo)[0]
    t = struct.unpack_from("<H", buf, fo + 2)[0]
    l = struct.unpack_from("<H", buf, fo + 4)[0]
    L = struct.unpack_from("<H", buf, fo + 6)[0]
    d = struct.unpack_from("<H", buf, fo + 8)[0]
    return {"ds": ds, "bo": bo, "fo": fo, "flags": flags, "t": t, "l": l, "L": L, "d": d}

def main():
    os.makedirs(LOGS, exist_ok=True)
    os.makedirs(DUMPS, exist_ok=True)
    sea = sea_bytes()
    assert sea[:11] == HEAD, f"sea head mismatch: {sea[:11].hex()}"
    print(f"sea ok head={sea[:11].hex()} len={len(sea)}", flush=True)
    n_exact = 0
    n_verd = 0
    rows = []
    for (cid, pos, sel, size, pv, penc) in CELLS:
        buf = bytearray(sea)
        for i in range(size):
            buf[pos + i] = 0x41
        stem = f"{cid}_P{pos}_S{size}_{sel:#x}"
        binp = os.path.join(LOGS, stem + ".bin")
        lzp = os.path.join(LOGS, stem + ".lz")
        with open(binp, "wb") as f:
            f.write(buf)
        r = subprocess.run([ENC, binp, lzp, hex(sel)], capture_output=True, text=True)
        if r.returncode != 0:
            print(f"{cid} HARNESS-FAIL rc={r.returncode} err={r.stderr}", flush=True)
            rows.append((cid, pos, sel, size, pv, penc, "ERR", -1, "", 0, "", ""))
            continue
        line = r.stdout.strip()
        # parse enc= dec= match= enc_scratch= dec_scratch=
        kv = {}
        for tok in line.split():
            if "=" in tok:
                k, v = tok.split("=", 1)
                kv[k] = v
        enc = int(kv.get("enc", -1))
        dec = int(kv.get("dec", -1))
        match = int(kv.get("match", 0))
        es = kv.get("enc_scratch", "?")
        ds_ = kv.get("dec_scratch", "?")
        with open(lzp, "rb") as f:
            lz = f.read()
        sha = hashlib.sha256(lz).hexdigest()[:16]
        tag = lz[0] if len(lz) else -1
        mv = "C" if tag == 0x01 else ("R" if tag == 0x00 else "?")
        (nblk, wok, winfo) = walk(lz)
        extra = ""
        if mv == "C":
            try:
                p = parse_comp(lz)
                extra = f"fo={p['fo']} bo={p['bo']} flags={p['flags']:#x} t={p['t']} l={p['l']} L={p['L']} d={p['d']}"
                # dump byte region head for forensics
                byr = lz[9:p['bo']][:24].hex(" ")
                extra += f" byr0={byr}"
            except Exception as e:
                extra = f"parse-err {e}"
        # block dump for forensics
        with open(os.path.join(DUMPS, stem + ".txt"), "w") as f:
            f.write(f"{stem} pred={pv}{penc} meas={mv}{enc} sha={sha} match={match} nblk={nblk} wok={wok} {winfo} {line}\n")
            f.write(f"head={lz[:32].hex(' ')}\n")
            if mv == "C":
                f.write(extra + "\n")
                try:
                    p = parse_comp(lz)
                    f.write(f"footer={lz[p['fo']:p['fo']+10].hex(' ')}\n")
                except Exception:
                    pass
        hit_exact = (mv == pv and enc == penc)
        hit_v = (mv == pv)
        n_exact += 1 if hit_exact else 0
        n_verd += 1 if hit_v else 0
        flag = "HIT" if hit_exact else ("V-ONLY" if hit_v else "MISS")
        print(f"{cid} P{pos} S{size} {sel:#x}: pred={pv}{penc} meas={mv}{enc} sha={sha} match={match} nblk={nblk} wok={wok} es={es} ds={ds_} {extra} => {flag}", flush=True)
        rows.append((cid, pos, sel, size, pv, penc, mv, enc, sha, match, extra, flag))
    print(f"SCORE exact={n_exact}/18 verdict={n_verd}/18", flush=True)
    with open(os.path.join(ROOT, "RESULTS.tsv"), "w") as f:
        f.write("cid\tpos\tsel\tsize\tpred_v\tpred_enc\tmeas_v\tmeas_enc\tsha\tmatch\textra\tflag\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")
    return 0 if n_exact == 18 else 1

if __name__ == "__main__":
    sys.exit(main())
