#!/usr/bin/env python3
"""R17 term: terminator-shape census on failset COMP blocks (ARCH-TERM).
Terminator (S5.3a/u3_term_*): final rep0 ml2 token; tok=(m<<6)|0x00 with
m=min(run,3); class R==0:0x00 / R==1:lit+40 / R==2:0x80 / R>=3:0xC0+esc.
Heuristic census: last tok-byte == (m<<6) for m in 0..3 AND rep0 sel
AND len_short==0 AND dist-stream has no trailing-new for it.
Out: r17work/term.log"""
import json, subprocess, glob
from collections import Counter

REPO = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = REPO + "/tmp/portrepo"
R15 = PORT + "/results/encbatt-r15"
WORK16 = REPO + "/tmp/encbatt/r16work"
WORK = REPO + "/tmp/encbatt/r17work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"

def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout

def tok_stream(blk, foot):
    if foot["bo"] != foot["fo"]:
        return None
    modes = foot["modes"]
    m = [(modes >> s) & 7 for s in (0, 3, 6, 9)]
    cnt = [foot["lit"], foot["tok"], foot["len"], foot["dist"]]
    nb = [1 if (c and mm == 1) else (0 if c == 0 else c)
          for c, mm in zip(cnt, m)]
    pay = blk[9:foot["bo"]]
    if sum(nb) != len(pay):
        return None
    o = nb[0]
    return pay[o:o + nb[1]]

def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    rows = [json.loads(l) for l in open(WORK16 + "/struct.jsonl")]
    both = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP"
            and len(r["p"]) == 1 and r["p"][0]["tag"] == "COMP"]
    log = open(WORK + "/term.log", "w")
    log.write("both-COMP1 N=%d\n" % len(both))
    ot = Counter()
    pt = Counter()
    n = 0
    for r in both:
        inp, size, sel = r["input"], r["size"], r["selector"]
        level = int(sel, 16) - 0xE00
        v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R15, inp, sel))[0]
        data = open(v, "rb").read()
        ob, pb = enc(ORACLE, level, data), enc(PCLI, level, data)
        to, tp = tok_stream(ob, r["o"][0]), tok_stream(pb, r["p"][0])
        if to is None or tp is None:
            continue
        n += 1
        ot[to[-1]] += 1
        pt[tp[-1]] += 1
    log.write("decoded=%d\n" % n)
    log.write("oracle last-tok top: %s\n"
              % dict(sorted(ot.items(), key=lambda kv: -kv[1])[:15]))
    log.write("port last-tok top: %s\n"
              % dict(sorted(pt.items(), key=lambda kv: -kv[1])[:15]))
    # terminator candidates: rep0 sel + len_short 0 (tok&0x3F==0x00)
    oto = sum(v for k, v in ot.items() if k & 0x3F == 0x00)
    pto = sum(v for k, v in pt.items() if k & 0x3F == 0x00)
    log.write("term-shaped last-tok (rep0/ml0): oracle %d / port %d\n"
              % (oto, pto))
    log.close()
    print(open(WORK + "/term.log").read())

if __name__ == "__main__":
    main()
