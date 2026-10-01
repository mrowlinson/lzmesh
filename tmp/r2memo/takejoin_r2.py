#!/usr/bin/env python3
# takejoin_r2.py -- oracle transfer for QUESTION-r2enc9-1(a)(c).
# Port takes via stock T4TAKE traces; byte takes via takedec3 (mb_takes
# TRUE walk + carried recents, HINT-TAKEDEC-R1). Join on take start m.
import struct, sys, re
sys.path.insert(0, "tmp/r2memo")
from takedec3 import decode_takes2

def split(b):
    out = []; off = 0
    while off < len(b):
        t = b[off]
        if t == 0xFF:
            out.append(("END", off, 1, 0)); off += 1; break
        elif t == 0x00:
            ds = struct.unpack_from("<I", b, off + 1)[0]
            out.append(("RAW", off, 5 + ds, ds)); off += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, off + 1)
            out.append(("COMP", off, fo + 10, ds)); off += fo + 10
        else:
            out.append(("BAD", off, len(b) - off, 0)); break
    return out

def mb_takes(st):
    rawt = []; base = 0; decerr = 0
    for bi, (typ, off, ln, ds) in enumerate(split(st)):
        if typ == "END":
            break
        if typ != "COMP":
            base += ds; continue
        try:
            r = decode_takes2(st[off:off + ln] + b"\xff", 1 if bi == 0 else 0)
        except Exception:
            decerr += 1; base += ds; continue
        c = 1 if bi == 0 else 0
        for (run, ml, d, isn, slot) in r["takes"]:
            m = base + c
            rawt.append([m, run, ml, d, isn, slot, bi])
            c += run + ml
        base += ds
    recent = [1, 1, 1, 1]
    for t in rawt:
        m, run, ml, d, isn, slot, bi = t
        if isn:
            recent = [d, recent[0], recent[1], recent[2]]
        else:
            rd = recent[slot]
            t[3] = rd
            if 0 < slot <= 3:
                tmp = recent[slot]
                for k in range(slot, 0, -1):
                    recent[k] = recent[k - 1]
                recent[0] = tmp
    return [tuple(t) for t in rawt], decerr

TAKE_RE = re.compile(r"T4TAKE m=(\d+) run=(\d+) len=(\d+) dist=(\d+) isn=(\d+) chw=(\d+)")

def parse_t4(path):
    out = []
    for line in open(path):
        m = TAKE_RE.search(line)
        if m:
            out.append(tuple(int(x) for x in m.groups()))
    return out

def main():
    cells = [("text-256k", 5), ("text-256k", 9),
              ("mixed-128k", 5), ("mixed-128k", 9)]
    for c, L in cells:
        t4 = parse_t4("tmp/r2memo/t4-%s-L%d.txt" % (c, L))
        pbytes = open("tmp/r2memo/bytes/port-%s-L%d.bin" % (c, L), "rb").read()
        obytes = open("tmp/r2memo/bytes/orc-%s-L%d.bin" % (c, L), "rb").read()
        pt, perr = mb_takes(pbytes)
        ot, oerr = mb_takes(obytes)
        # T4TAKE m := Q = take-start + run (proven: MB(m)+run == T4(m)).
        # validate: mb(port) vs T4TAKE on (m,run,len,dist,isn)
        pmap = {(m, r, l, d, i): 1 for (m, r, l, d, i, s, b) in pt}
        t4m = [(m - r, r, l, d, i) for (m, r, l, d, i, w) in t4]
        hit = sum(1 for t in t4m if t in pmap)
        # oracle vs port byte-takes
        omap = {(m, r, l, d, i): 1 for (m, r, l, d, i, s, b) in ot}
        po = [(m, r, l, d, i) for (m, r, l, d, i, s, b) in pt]
        oohit = sum(1 for t in po if t in omap)
        # challenger-won takes transfer: T4 chw takes present in oracle takes
        chw = [(m - r, r, l, d, i) for (m, r, l, d, i, w) in t4 if w]
        chwhit = sum(1 for t in chw if t in omap)
        # strict-h duel positions: T4PEEK h-win join would need peek trace;
        # report chw-transfer + byte-take identity instead (see answer)
        print("%s-L%d t4=%d mb_port=%d(err%d) mb_orc=%d(err%d) t4_in_mbport=%d/%d orc_eq_port=%d/%d chw=%d chw_in_orc=%d" % (
            c, L, len(t4), len(pt), perr, len(ot), oerr, hit, len(t4m), oohit, len(po), len(chw), chwhit))

if __name__ == "__main__":
    main()
