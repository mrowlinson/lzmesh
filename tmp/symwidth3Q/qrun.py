#!/usr/bin/env python3
"""Q-series runner: crafts cells, decodes via ctypes + C harness (MOK), logs all."""
import ctypes
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qcraft import CELLS, BONUS, craft

LIBPATH = "/usr/lib/libcompression.dylib"
ALG = 0xE05


def load_lib():
    lib = ctypes.CDLL(LIBPATH)
    lib.compression_decode_buffer.argtypes = [
        ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p,
        ctypes.c_size_t, ctypes.c_char_p, ctypes.c_int]
    lib.compression_decode_buffer.restype = ctypes.c_size_t
    return lib


def fnv(b):
    h = 0x811C9DC5
    for x in b:
        h ^= x
        h = (h * 0x01000193) & 0xFFFFFFFF
    return "%08x" % h


def pydec(lib, blob, cap):
    dst = ctypes.create_string_buffer(cap if cap else 1)
    n = lib.compression_decode_buffer(dst, cap, blob, len(blob), None, ALG)
    if n == 0:
        return 0, "--------", b""
    raw = dst.raw[:n]
    return n, fnv(raw), raw


def cdec(qdec, path, cap):
    r = subprocess.run([qdec, path, str(cap)], capture_output=True,
                       text=True, timeout=120)
    parts = dict(p.split("=", 1) for p in r.stdout.strip().split())
    return int(parts["dec"]), parts["fnv"]


def main():
    log = open(os.path.join(HERE, "RUN.log"), "w")
    def emit(s):
        print(s, flush=True)
        log.write(s + "\n")
    cdir = os.path.join(HERE, "cells")
    os.makedirs(cdir, exist_ok=True)
    lib = load_lib()
    emit("lib=%s alg=0xE05" % LIBPATH)
    qdec = os.path.join(HERE, "qdec")
    rows = []
    for cid in sorted(CELLS):
        dsym, lb0, run, tok, lens, ds, capA, capB, pA, pB, note = CELLS[cid]
        blob = craft(dsym, bytes([lb0, 0, 0, 0]), run, tok, lens, ds)
        p = os.path.join(cdir, "Q-%s.bin" % cid)
        with open(p, "wb") as f:
            f.write(blob)
        outs = []
        for cap, pred in ((capA, pA), (capB, pB)):
            n1, f1, _ = pydec(lib, blob, cap)
            n2, f2 = cdec(qdec, p, cap)
            mok = "MOK" if (n1 == n2 and f1 == f2) else "MOK-FAIL"
            hit = "HIT" if (n1 == pred and n2 == pred) else "MISS"
            outs.append((cap, pred, n1, f1, n2, f2, mok, hit))
        rows.append((cid, dsym, lb0, run, tok, lens, ds, outs, note, blob))
        for cap, pred, n1, f1, n2, f2, mok, hit in outs:
            emit("Q-%s cap=%d pred=%d py=(%d,%s) c=(%d,%s) %s %s elen=%d hex=%s"
                 % (cid, cap, pred, n1, f1, n2, f2, mok, hit, len(blob),
                    blob.hex()))
    for xid, src, cap, pred in BONUS:
        dsym, lb0, run, tok, lens, ds = CELLS[src][:6]
        blob = craft(dsym, bytes([lb0, 0, 0, 0]), run, tok, lens, ds)
        p = os.path.join(cdir, "Q-%s.bin" % xid)
        with open(p, "wb") as f:
            f.write(blob)
        n1, f1, _ = pydec(lib, blob, cap)
        n2, f2 = cdec(qdec, p, cap)
        mok = "MOK" if (n1 == n2 and f1 == f2) else "MOK-FAIL"
        hit = "HIT" if (n1 == pred and n2 == pred) else "MISS"
        emit("Q-%s cap=%d pred=%d py=(%d,%s) c=(%d,%s) %s %s elen=%d hex=%s"
             % (xid, cap, pred, n1, f1, n2, f2, mok, hit, len(blob), blob.hex()))
        rows.append((xid, dsym, lb0, run, tok, lens, ds,
                     [(cap, pred, n1, f1, n2, f2, mok, hit)], "bonus", blob))
    nhit = sum(1 for r in rows if all(o[7] == "HIT" for o in r[7]) and not r[0].startswith("X"))
    nmok = sum(1 for r in rows for o in r[7] if o[6] == "MOK")
    ntot = sum(len(r[7]) for r in rows)
    emit("SCORE cells=%d/42 bonus=%s mok=%d/%d" % (
        nhit, ",".join(o[7] for r in rows if r[0].startswith("X") for o in r[7]),
        nmok, ntot))
    with open(os.path.join(HERE, "SYMWIDTH3_Q.md"), "w") as f:
        f.write("# SYMWIDTH3_Q — Q-series (42 scored + 2 bonus)\n\n")
        f.write("H1: C13 post-literal strict d<=w, w=1+run. lib=%s alg=0xE05.\n\n" % LIBPATH)
        for cid, dsym, lb0, run, tok, lens, ds, outs, note, blob in rows:
            for cap, pred, n1, f1, n2, f2, mok, hit in outs:
                f.write("- Q-%s dsym=0x%02x lane0=%02x run=%d tok=0x%02x lens=%s DS=%d "
                        "cap=%d pred=%d py=%d/%s c=%d/%s %s %s elen=%d\n"
                        % (cid, dsym, lb0, run, tok, lens, ds, cap, pred,
                           n1, f1, n2, f2, mok, hit, len(blob)))
                f.write("  hex=%s\n" % blob.hex())
        f.write("\nScore %d/42 scored. MOK %d/%d decodes.\n" % (nhit, nmok, ntot))
    log.close()
    print("wrote SYMWIDTH3_Q.md", flush=True)


if __name__ == "__main__":
    main()
