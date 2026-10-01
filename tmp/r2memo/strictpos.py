#!/usr/bin/env python3
# strictpos.py -- QUESTION-r2enc9-2 (a)(b): strict-h positions + hash-win joint.
# Joins stock T4PEEK (duel probes) + T4TAKE (outcomes) on the 4 bands.
# Margins recomputed in native units (bitlen/sb/cost mirrors of enc.c).
import re, sys

def bitlen(v):
    return 0 if v == 0 else v.bit_length()

def sb_of(d):
    if d <= 8:
        return 0
    sb = (d + 7).bit_length() - 4
    return sb if sb <= 28 else 28

def cost(d):
    return bitlen(d + 7) + 4

PR = re.compile(r"T4PEEK pos=(\d+) cur=(\d+)@(\d+) r0=(\d):(\d+)@(\d+) h=(\d):(\d+)@(\d+)")
TAKE_RE = re.compile(r"T4TAKE m=(\d+) run=(\d+) len=(\d+) dist=(\d+) isn=(\d+) chw=(\d+)")

def load(c, L):
    peeks = {}
    for line in open("tmp/r2memo/t4-%s-L%d.txt" % (c, L)):
        m = PR.search(line)
        if m:
            peeks[int(m.group(1))] = tuple(int(x) for x in m.groups()[1:])
    takes = {}
    for line in open("tmp/r2memo/t4-%s-L%d.txt" % (c, L)):
        m = TAKE_RE.search(line)
        if m:
            t = tuple(int(x) for x in m.groups())
            takes[t[0]] = t[1:]
    return peeks, takes

def main():
    fa = open("tmp/r2memo/strictpos.tsv", "w")
    fa.write("cell\tm\tpos\tclen\tcdist\tr0len\tr0dist\thlen\thdist\tmargin\n")
    fb = open("tmp/r2memo/hashjoint.tsv", "w")
    fb.write("cell\tm\tpos\tdlen\tcdist\thdist\tmargin\tblowout\n")
    expect = {("text-256k", 5): (5009, 39), ("text-256k", 9): (5263, 44),
              ("mixed-128k", 5): (737, 5), ("mixed-128k", 9): (896, 6)}
    for (c, L) in expect:
        peeks, takes = load(c, L)
        nhw = nst = 0
        for pos, (cl, cd, r0h, r0l, r0d, hh, hl, hd) in sorted(peeks.items()):
            if hh != 1 or (pos + 1) not in takes:
                continue
            (r, l, d, i, w) = takes[pos + 1]
            if not (i == 1 and l == hl and d == hd and w == 1):
                continue
            # hash@+1 win at duel pos
            if L == 5:
                mg = cost(cd) - (cost(hd) + 4 * (cl - hl) + 4)
            else:
                mg = 4 * (hl - cl) - (sb_of(hd) - sb_of(cd)) - 4
            nhw += 1
            fb.write("%s-L%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n" % (
                c, L, pos + 1 - r, pos, cl - hl, cd, hd, mg, 1 if mg > 4 else 0))
            # strict-h: rep evaluated + lost
            if L == 5:
                replost = r0h == 1 and not (4 * (cl - r0l) + 4 < cost(cd))
            else:
                force = (r0l >= 3 and (r0l >= cl or r0d == 1 and L != 9))
                # L9: J6 run-leg off => r0d==1 never forces (level!=9 false)
                if r0h == 1 and not force:
                    # m4_on default 1
                    replost = not (4 * (cl - r0l) + 4 < cost(cd))
                else:
                    replost = r0h == 1 and not force
            if r0h == 1 and replost:
                nst += 1
                fa.write("%s-L%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n" % (
                    c, L, pos + 1 - r, pos, cl, cd, r0l, r0d, hl, hd, mg))
        ehw, est = expect[(c, L)]
        print("%s-L%d hashwins=%d (expect %d) strict=%d (expect %d) %s" % (
            c, L, nhw, ehw, nst, est, "OK" if (nhw, nst) == (ehw, est) else "MISMATCH"))
    fa.close(); fb.close()

if __name__ == "__main__":
    main()
