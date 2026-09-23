#!/usr/bin/env python3
"""R18 take2: oracle-COMP1 x port-RAW1 analyzer (ARCH-FINDER verdict leg).
Decode oracle block0 first take; brute-force achieving set at P_o;
visibility verdict (h1/h2/h3-heads + maxD caps + rep0-d1). FINDER-blind
= port-blind-by-design (finder-driven RAW); VISIBLE-parse = port sees
the match yet emits RAW (keep/parse-driven). Also details the 5 o-later
both-COMP1 cells from r18take. Out: r18work/take2.log"""
import glob
import json
import subprocess
from collections import Counter

REPO = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = REPO + "/tmp/portrepo"
R15 = PORT + "/results/encbatt-r15"
WORK16 = REPO + "/tmp/encbatt/r16work"
WORK = REPO + "/tmp/encbatt/r18work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None


def first_take(buf):
    if buf is None or buf[0] != 0x01:
        return ("RAW",)
    bo = int.from_bytes(buf[5:7], "little")
    fo = int.from_bytes(buf[7:9], "little")
    f = buf[fo:fo + 10]
    modes = int.from_bytes(f[0:2], "little")
    tokc = int.from_bytes(f[2:4], "little")
    lenc = int.from_bytes(f[4:6], "little")
    litc = int.from_bytes(f[6:8], "little")
    distc = int.from_bytes(f[8:10], "little")
    m = [(modes >> s) & 7 for s in (0, 3, 6, 9)]
    if any(mm == 2 for mm in m):
        return ("HUF",)
    cnt = [litc, tokc, lenc, distc]
    nb = [1 if (c and mm == 1) else (0 if c == 0 else c)
          for c, mm in zip(cnt, m)]
    pay = buf[9:bo]
    if sum(nb) != len(pay) or nb[1] == 0:
        return ("UNPARSE",)
    t0 = pay[nb[0]]
    v1 = (t0 >> 6) & 3
    if v1 == 3:
        if nb[0] + nb[1] >= len(pay):
            return ("UNPARSE",)
        v1 = pay[nb[0] + nb[1]] + 4 - 1
    return (v1 + 1, t0)


def brute(data, pos):
    out = []
    n = len(data)
    if pos + 3 <= n and pos > 0:
        head = bytes(data[pos:pos + 3])
        start = 0
        while True:
            # end=pos+2: occurrence at q<=pos-1 may overlap pos (d<3)
            q = data.find(head, start, pos + 2)
            if q < 0 or q >= pos:
                break
            d = pos - q
            ml = 3
            while pos + ml < n and data[pos + ml] == data[q + ml]:
                ml += 1
            out.append((ml, d))
            start = q + 1
    rep2 = pos >= 1 and pos + 2 <= n and \
        data[pos] == data[pos - 1] and data[pos + 1] == data[pos]
    return out, rep2


def cap(ml):
    if ml <= 3:
        return 16
    if ml == 4:
        return 65536
    return 1048576


def visible(ml, d):
    if ml >= 7:
        return True
    if ml >= 5 and d < 1048576:
        return True
    if ml >= 3 and d < cap(ml):
        return True
    return False


def backext(data, pos, d):
    n = 0
    base = pos - d
    while n < base and data[pos - 1 - n] == data[base - 1 - n]:
        n += 1
    return n


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    rows = [json.loads(l) for l in open(WORK16 + "/struct.jsonl")]
    cxr = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP"
           and len(r["p"]) == 1 and r["p"][0]["tag"] == "RAW"]
    log = open(WORK + "/take2.log", "w")
    log.write("oracle-COMP1 x port-RAW1 N=%d\n" % len(cxr))
    sig = Counter()
    cls = Counter()
    blind_ex = []
    vis_ex = []
    lvl = Counter()
    for r in cxr:
        inp, size, sel = r["input"], r["size"], r["selector"]
        lv = int(sel, 16) - 0xE00
        lvl[lv] += 1
        v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R15, inp, sel))[0]
        data = open(v, "rb").read()
        ot = first_take(enc(ORACLE, lv, data))
        if not (isinstance(ot, tuple) and isinstance(ot[0], int)):
            cls["o-" + ot[0]] += 1
            continue
        cls["o-take"] += 1
        po = ot[0]
        ach, rep2 = brute(data, po)
        vis = [a for a in ach if visible(*a)]
        be = max([backext(data, po, d) for _, d in ach] + [0])
        is_rep = not (ot[1] & 0x20)
        if rep2 or (is_rep and (ot[1] >> 3) & 7 == 0):
            s = "rep0-d1"
        elif not ach:
            s = "NO-MATCH?!?"
        elif not vis:
            s = "FINDER-blind"
        else:
            s = "VISIBLE-parse"
        sig[(lv, s)] += 1
        if s == "FINDER-blind" and len(blind_ex) < 25:
            blind_ex.append((inp, sel, po, ot[1], ach[:8], be))
        if s == "VISIBLE-parse" and len(vis_ex) < 10:
            vis_ex.append((inp, sel, po, ot[1], ach[:8], be))
    log.write("levels: %s\n" % dict(sorted(lvl.items())))
    log.write("oracle decode: %s\n" % dict(cls))
    log.write("signatures: %s\n" % dict(sorted(sig.items())))
    for e in blind_ex:
        log.write("  BLIND inp=%s sel=%s Po=%s tok0=%02x ach=%s be=%d\n" % e)
    for e in vis_ex:
        log.write("  VIS inp=%s sel=%s Po=%s tok0=%02x ach=%s be=%d\n" % e)
    # o-later detail from both-COMP1
    both = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP"
            and len(r["p"]) == 1 and r["p"][0]["tag"] == "COMP"]
    log.write("--- o-later detail ---\n")
    for r in both:
        inp, size, sel = r["input"], r["size"], r["selector"]
        lv = int(sel, 16) - 0xE00
        v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R15, inp, sel))[0]
        data = open(v, "rb").read()
        ot = first_take(enc(ORACLE, lv, data))
        pt = first_take(enc(PCLI, lv, data))
        if isinstance(ot, tuple) and isinstance(ot[0], int) \
                and isinstance(pt, tuple) and isinstance(pt[0], int) \
                and ot[0] > pt[0]:
            ach, rep2 = brute(data, pt[0])
            log.write("  inp=%s sel=%s Po=%d Pp=%d otok=%02x ptok=%02x "
                      "ach@Pp=%s rep2=%s\n"
                      % (inp, sel, ot[0], pt[0], ot[1], pt[1],
                         ach[:8], rep2))
    log.close()
    print(open(WORK + "/take2.log").read())


if __name__ == "__main__":
    main()
