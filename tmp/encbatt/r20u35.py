#!/usr/bin/env python3
"""R20 U35: coverage/emit probe (ARCH-U35 leg). O35-only miss gate
breakdown (ncap/period/triple/reptake/emit) + s63 both-u35 byte-diff
anatomy + alphabet-family fire/agree sweep. Out: r20work/u35.log"""
import glob
import json
import random
import subprocess

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r20work"
EB = ROOT + "/tmp/encbatt"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"
R19 = PORT + "/results/encbatt-r19"
SJ = EB + "/r16work/struct.jsonl"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=120)
    return p.stdout if p.returncode == 0 else None


def want(path, level):
    p = subprocess.run([EB + "/r20want", path, str(level)],
                       capture_output=True, timeout=120, text=True)
    return p.stdout.replace("\n", " ")


def u12_period(s, n):
    for p in range(2, 65):
        if n < p + 2:
            continue
        ok = True
        for i in range(p, n):
            if s[i] != s[i - p]:
                ok = False
                break
        if ok:
            return p
    return 0


def no_triple(s, n):
    if n < 3:
        return True
    seen = set()
    for i in range(n - 2):
        t = bytes(s[i:i + 3])
        if t in seen:
            return False
        seen.add(t)
    return True


def no_rep_take(s, n):
    if n < 3:
        return True
    for p in range(1, n - 1):
        if s[p - 1] == s[p] == s[p + 1] and p <= 257:
            return False
    return True


def parse1(buf):
    # single-block parse: (tag, ds, bo, fo, modes, tok, len, lit, dist, total)
    if buf is None:
        return ("ENC-FAIL",)
    t = buf[0]
    if t == 0xFF:
        return ("EMPTY",)
    if t == 0x00:
        ds = int.from_bytes(buf[1:5], "little")
        return ("RAW", ds, len(buf))
    if t != 0x01:
        return ("BADTAG",)
    ds = int.from_bytes(buf[1:5], "little")
    bo = int.from_bytes(buf[5:7], "little")
    fo = int.from_bytes(buf[7:9], "little")
    f = buf[fo:fo + 10]
    modes = int.from_bytes(f[0:2], "little")
    tok = int.from_bytes(f[2:4], "little")
    lenc = int.from_bytes(f[4:6], "little")
    lit = int.from_bytes(f[6:8], "little")
    dist = int.from_bytes(f[8:10], "little")
    return ("COMP", ds, bo, fo, modes, tok, lenc, lit, dist, len(buf))


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/u35.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    rows = [json.loads(l) for l in open(SJ)]
    e01 = [r for r in rows if r["selector"] == "0xe01"]

    def u35shape(b, n):
        return (b.get("tag") == "COMP" and b.get("tok") == 1
                and b.get("dist") == 0 and b.get("lit") == n)

    o35 = [r for r in e01 if len(r["o"]) == 1 and u35shape(r["o"][0], r["size"])]
    pkeys = set((r["input"], r["selector"]) for r in e01
                if len(r["p"]) == 1 and u35shape(r["p"][0], r["size"]))
    miss = [r for r in o35 if (r["input"], r["selector"]) not in pkeys]
    w("O35=%d MISS=%d" % (len(o35), len(miss)))
    for r in sorted(miss, key=lambda r: r["size"]):
        vs = glob.glob("%s/shard*/vectors/%s-%s.bin"
                       % (R19, r["input"], r["selector"]))
        if not vs:
            vs = glob.glob("%s/shard*/vectors/%s-%s.bin"
                           % (PORT + "/results/encbatt-r18",
                              r["input"], r["selector"]))
        if not vs:
            w("%s MISSING-vector" % r["input"])
            continue
        v = vs[0]
        s = open(v, "rb").read()
        n = len(s)
        assert n == r["size"], (v, n, r["size"])
        per = u12_period(s, n)
        tr = no_triple(s, n)
        rt = no_rep_take(s, n)
        nc = n <= 4096
        wo = want(v, 1)
        emit = wo.split("u35_emit=")[1].split()[0]
        ob = r["o"][0]
        w("%s n=%d ncap=%d per=%d triple=%d reptake=%d emit=%s "
          "o(bo=%s,fo=%s,modes=%s,tok=%s,len=%s,lit=%s)" % (
              r["input"], n, nc, per, tr, rt, emit, ob["bo"], ob["fo"],
              ob["modes"], ob["tok"], ob["len"], ob["lit"]))
    # --- s63 both-u35 byte-diff anatomy ---
    v = glob.glob("%s/shard*/vectors/s63-n1024-alphabet-0xe01.bin" % R19)[0]
    s = open(v, "rb").read()
    ob = enc(ORACLE, 1, s)
    pb = enc(PCLI, 1, s)
    w("s63 o=%s" % (parse1(ob),))
    w("s63 p=%s" % (parse1(pb),))
    w("s63 lens o=%d p=%d" % (len(ob), len(pb)))
    nd = sum(1 for a, b in zip(ob, pb) if a != b) + abs(len(ob) - len(pb))
    w("s63 ndiff-bytes=%d" % nd)
    diffs = [i for i, (a, b) in enumerate(zip(ob, pb)) if a != b]
    w("s63 first-diffs=%s" % diffs[:12])
    # region map: header[0:9] payload[9:bo] lanes[bo:fo] footer[fo:fo+10]
    po = parse1(ob)
    pp = parse1(pb)
    w("s63 regions o=%s p=%s" % (po, pp))
    for i in diffs[:12]:
        w("  off=%d o=%02x p=%02x" % (i, ob[i], pb[i]))
    log.close()


if __name__ == "__main__":
    main()
