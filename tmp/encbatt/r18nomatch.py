#!/usr/bin/env python3
"""R18 nomatch: hunt the 16 NO-MATCH?!? cells (oracle first take with no
brute-force ml>=3/d1-ml2 match). Prints tokc/tok0/len-lane/input-window
per cell to distinguish terminator-first vs esc-chain vs real anomaly.
Out: r18work/nomatch.log"""
import glob
import json
import subprocess

REPO = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = REPO + "/tmp/portrepo"
R15 = PORT + "/results/encbatt-r15"
WORK16 = REPO + "/tmp/encbatt/r16work"
WORK = REPO + "/tmp/encbatt/r18work"
ORACLE = PORT + "/oracle_probe"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None


def split0(buf):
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
        return None
    cnt = [litc, tokc, lenc, distc]
    nb = [1 if (c and mm == 1) else (0 if c == 0 else c)
          for c, mm in zip(cnt, m)]
    pay = buf[9:bo]
    if sum(nb) != len(pay):
        return None
    o = 0
    lanes = []
    for n in nb:
        lanes.append(pay[o:o + n])
        o += n
    return {"tokc": tokc, "lenc": lenc, "litc": litc, "distc": distc,
            "lanes": lanes, "ds": int.from_bytes(buf[1:5], "little")}


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    rows = [json.loads(l) for l in open(WORK16 + "/struct.jsonl")]
    cxr = [r for r in rows if len(r["o"]) == 1 and r["o"][0]["tag"] == "COMP"
           and len(r["p"]) == 1 and r["p"][0]["tag"] == "RAW"]
    log = open(WORK + "/nomatch.log", "w")
    found = 0
    for r in cxr:
        inp, size, sel = r["input"], r["size"], r["selector"]
        lv = int(sel, 16) - 0xE00
        if lv not in (5, 9):
            continue
        v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R15, inp, sel))[0]
        data = open(v, "rb").read()
        ob = enc(ORACLE, lv, data)
        if ob is None or ob[0] != 0x01:
            continue
        s = split0(ob)
        if s is None:
            continue
        lit, tok, ln, ds = s["lanes"]
        t0 = tok[0]
        v1 = (t0 >> 6) & 3
        po = v1 + 1 if v1 < 3 else ln[0] + 4
        # brute ml>=3?
        n = len(data)
        any3 = False
        if 0 < po + 3 <= n + 1 and po > 0:
            head = bytes(data[po:po + 3])
            any3 = data.find(head, 0, po) >= 0
        rep2 = po >= 1 and po + 2 <= n and \
            data[po] == data[po - 1] and data[po + 1] == data[po]
        if any3 or rep2:
            continue
        found += 1
        lo, hi = max(0, po - 6), min(n, po + 10)
        log.write("inp=%s sel=%s n=%d Po=%d tok0=%02x tokc=%d lenc=%d "
                  "litc=%d distc=%d ds=%d\n" % (
                      inp, sel, n, po, t0, s["tokc"], s["lenc"],
                      s["litc"], s["distc"], s["ds"]))
        log.write("  tok=%s len=%s dist=%s\n" % (
            tok.hex(), ln.hex(), ds.hex()))
        log.write("  win[%d:%d]=%s\n" % (
            lo, hi, bytes(data[lo:hi]).hex()))
        if found >= 16:
            break
    log.write("found=%d\n" % found)
    log.close()
    print(open(WORK + "/nomatch.log").read())


if __name__ == "__main__":
    main()
