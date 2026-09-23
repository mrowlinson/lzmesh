#!/usr/bin/env python3
"""R16 tokdec: decode MISS-708 oracle vs port token streams (no-H COMP1).
Out: r16work/tokdec.log. All modes RAW/REPEAT only (bo==fo checked)."""
import json, subprocess
from collections import Counter

REPO = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = REPO + "/tmp/portrepo"
R15 = PORT + "/results/encbatt-r15"
WORK = REPO + "/tmp/encbatt/r16work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"

def enc(probe, level, data):
    import subprocess as sp
    p = sp.run([probe, "enc", "e%02x" % level], input=data,
               capture_output=True, timeout=60)
    return p.stdout

def dec_tok(b):
    lit, sel, ln = (b >> 6) & 3, (b >> 3) & 7, b & 7
    new = bool(b & 0x20)
    if new:
        return ("NEW", lit, b & 0x1F)
    return ("REP%d" % sel, lit, ln)

def streams(blk, foot):
    # payload [9,bo); lane order lit,tok,len,dist; REPEAT lanes 1B, RAW countB
    import struct as S
    modes = foot["modes"]
    m = [(modes >> s) & 7 for s in (0, 3, 6, 9)]  # lit,tok,len,dist
    cnt = [foot["lit"], foot["tok"], foot["len"], foot["dist"]]
    nb = [1 if (c and mm == 1) else (0 if c == 0 else c)
          for c, mm in zip(cnt, m)]
    pay = blk[9:foot["bo"]]
    assert sum(nb) == len(pay), (nb, len(pay), foot)
    o, out = 0, []
    for n in nb:
        out.append(pay[o:o + n])
        o += n
    return out  # lit,tok,len,dist

def main():
    import glob
    rows = [json.loads(l) for l in open(WORK + "/struct.jsonl")]
    both = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP"
            and len(r["p"]) == 1 and r["p"][0]["tag"] == "COMP"]
    miss = [r for r in both if r["o"][0]["dist"] > 0
            and r["p"][0]["dist"] == 0]
    log = open(WORK + "/tokdec.log", "w")
    log.write("MISS N=%d\n" % len(miss))
    noh = sum(1 for r in miss if r["o"][0]["bo"] == r["o"][0]["fo"]
              and r["p"][0]["bo"] == r["p"][0]["fo"])
    log.write("both-bo==fo: %d/%d\n" % (noh, len(miss)))
    ot = Counter(); pt = Counter(); od = Counter()
    oshape = Counter(); pshape = Counter()
    ndec = 0
    for r in miss:
        inp, size, sel = r["input"], r["size"], r["selector"]
        if r["o"][0]["bo"] != r["o"][0]["fo"]:
            continue
        level = int(sel, 16) - 0xE00
        v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R15, inp, sel))[0]
        data = open(v, "rb").read()
        ob, pb = enc(ORACLE, level, data), enc(PCLI, level, data)
        try:
            olit, otok, olen, odist = streams(ob, r["o"][0])
            plit, ptok, plen, pdist = streams(pb, r["p"][0])
        except AssertionError:
            continue
        ndec += 1
        oshape[tuple(dec_tok(b) for b in otok)] += 1
        pshape[tuple(dec_tok(b) for b in ptok)] += 1
        for b in otok:
            ot[dec_tok(b)] += 1
        for b in ptok:
            pt[dec_tok(b)] += 1
        for b in odist:
            od[b] += 1
    log.write("decoded=%d\n" % ndec)
    log.write("oracle tok-shape top:\n")
    for k, v in oshape.most_common(12):
        log.write("  %s: %d\n" % (k, v))
    log.write("port tok-shape top:\n")
    for k, v in pshape.most_common(12):
        log.write("port tok-shape top:\n")
    for k, v in pshape.most_common(12):
        log.write("  %s: %d\n" % (k, v))
    log.write("oracle tok-kind: %s\n" % dict(ot.most_common(15)))
    log.write("port tok-kind: %s\n" % dict(pt.most_common(15)))
    log.write("oracle dist-sym top: %s\n" % dict(od.most_common(15)))
    # dist values: sb0 sym s -> d=s+1
    log.write("oracle dist-d top: %s\n"
              % dict(Counter(d + 1 for d in od.elements()).most_common(15)))
    log.close()
    print(open(WORK + "/tokdec.log").read())

if __name__ == "__main__":
    main()
