#!/usr/bin/env python3
"""R18 take: first-take-pos mismatch census on battery both-COMP1, with
brute-force match analysis at oracle's take (ARCH-FINDER/BACKEXT/COST
analyzer on real failset data, not synthetic twins).
Per cell: decode oracle+port block0 first takes (tok0+len lane; true-HUF
or port-RAW recorded as such); brute-force ALL ml>=3 matches at P_o via
head3 bytes.find + extension; d1-ml2 rep check.
Mismatch P_o<P_p (or port no-take): visibility verdict over achieving set:
 VISIBLE = any (ml>=7) [h1, no maxD] | (ml>=5, d<2^20) [h2] |
           (ml>=3, d<cap(ml)) [h3: ml3->16, ml4->65536] | (d==1, ml>=2) [rep0]
 else FINDER-blind-by-design. Backext + +1-best recorded for duel context.
Out: r18work/take.log"""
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
    # (pos, tok0) / ("RAW",) / ("HUF",) / ("UNPARSE",)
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
    # all (ml, d) with ml>=3 at pos + rep-d1 ml>=2 flag; + backext per d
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
    both = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP"
            and len(r["p"]) == 1 and r["p"][0]["tag"] == "COMP"]
    log = open(WORK + "/take.log", "w")
    log.write("both-COMP1 N=%d\n" % len(both))
    cls = Counter()
    sig = Counter()
    ex = []
    lvl = Counter()
    for r in both:
        inp, size, sel = r["input"], r["size"], r["selector"]
        lv = int(sel, 16) - 0xE00
        lvl[lv] += 1
        v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R15, inp, sel))[0]
        data = open(v, "rb").read()
        ot = first_take(enc(ORACLE, lv, data))
        pt = first_take(enc(PCLI, lv, data))
        oh = isinstance(ot, tuple) and isinstance(ot[0], int)
        ph = isinstance(pt, tuple) and isinstance(pt[0], int)
        if not oh:
            cls["o-" + ot[0]] += 1
            continue
        po = ot[0]
        if not ph:
            cls["p-" + pt[0] + "-vs-o-take"] += 1
            pp = None
        else:
            pp = pt[0]
            if po == pp:
                cls["agree"] += 1
                continue
            cls["o-earlier" if po < pp else "o-later"] += 1
        if pp is not None and po > pp:
            continue  # o-later: no oracle-match-skipped analysis
        # port skipped oracle's take at po (or port no-take): analyze
        ach, rep2 = brute(data, po)
        vis = [a for a in ach if visible(*a)]
        be = max([backext(data, po, d) for _, d in ach] + [0])
        n1, _ = brute(data, po + 1) if po + 1 < len(data) else ([], False)
        n1best = max([m for m, _ in n1] + [0])
        pbest = max([m for m, _ in ach] + [0])
        is_rep = not (ot[1] & 0x20)
        if rep2 or (is_rep and (ot[1] >> 3) & 7 == 0):
            s = "rep0-d1"
        elif not ach:
            s = "NO-MATCH?!?"
        elif not vis:
            s = "FINDER-blind"
        else:
            s = "VISIBLE-parse"
        sig[s] += 1
        if len(ex) < 40 and s in ("FINDER-blind", "NO-MATCH?!?"):
            ex.append((inp, sel, po, pp, ot[1], ach[:6], rep2, be,
                       pbest, n1best))
    log.write("levels: %s\n" % dict(sorted(lvl.items())))
    log.write("classes: %s\n" % dict(cls))
    log.write("signatures (port-skipped-or-notake): %s\n" % dict(sig))
    for e in ex:
        log.write("  ex inp=%s sel=%s Po=%s Pp=%s tok0=%02x ach=%s rep2=%s "
                  "be=%d best=%d n1best=%d\n" % e)
    log.close()
    print(open(WORK + "/take.log").read())


if __name__ == "__main__":
    main()
